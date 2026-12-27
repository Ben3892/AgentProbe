import email.message
import io
import json
import os
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest
from unittest.mock import patch
import urllib.error

import probe as probe_cli
import research as research_cli
from agentprobe import __main__ as unified_cli
from agentprobe import client as c
from agentprobe import probe as p
from agentprobe import research as rmod

ROOT = Path(__file__).resolve().parents[1]


def _http_error(code, headers=None):
    hdrs = email.message.Message()
    for k, v in (headers or {}).items():
        hdrs[k] = v
    return urllib.error.HTTPError("http://localhost/mock", code, f"HTTP {code}", hdrs, io.BytesIO(b"err"))


def _json_response(payload):
    return io.BytesIO(c.dump(payload).encode())


class ClientAndResumeTests(unittest.TestCase):
    def test_request_retries_transient_errors_and_respects_retry_after(self):
        # 1. Transient 429 (with Retry-After), 503 (backoff), URLError (backoff) -> succeeds.
        delays = []
        calls = 0

        def opener(req, timeout):
            nonlocal calls
            calls += 1
            if calls == 1:
                raise _http_error(429, {"Retry-After": "2.5"})
            if calls == 2:
                raise _http_error(503)
            if calls == 3:
                raise urllib.error.URLError("temporary dns error")
            return _json_response({
                "model": "mock-v2",
                "choices": [{"message": {"content": '{"op":"test"}'}, "finish_reason": "stop"}],
                "usage": {
                    "prompt_tokens": 100,
                    "completion_tokens": 40,
                    "total_tokens": 140,
                    "completion_tokens_details": {"reasoning_tokens": 18},
                },
            })

        with patch.dict(os.environ, {"PROBE_URL": "http://localhost/mock", "PROBE_KEY": "secret"}, clear=False):
            reply = c.request(
                [{"role": "user", "content": "hi"}],
                "mock",
                effort="xhigh",
                retries=3,
                backoff=0.5,
                timeout=30,
                sleep=delays.append,
                opener=opener,
            )
        self.assertIsInstance(reply, c.Reply)
        self.assertIsInstance(reply, str)
        self.assertEqual(reply, '{"op":"test"}')
        self.assertEqual(calls, 4)
        self.assertEqual(delays, [2.5, 1.0, 2.0])
        self.assertEqual(
            reply.usage,
            {"prompt_tokens": 100, "completion_tokens": 40, "reasoning_tokens": 18, "total_tokens": 140},
        )
        self.assertEqual(reply.response_model, "mock-v2")
        self.assertEqual(reply.finish_reason, "stop")

        # 2. Retry-After cap and invalid Retry-After fallback; TimeoutError & ConnectionError retries.
        delays2 = []
        seq = iter([
            _http_error(429, {"Retry-After": "999"}),
            _http_error(502, {"Retry-After": "not-a-number"}),
            TimeoutError("read timed out"),
            ConnectionResetError("peer reset"),
            _json_response({"choices": [{"message": {"content": '{"op":"ask"}'}}]}),
        ])
        def seq_opener(req, timeout):
            item = next(seq)
            if isinstance(item, BaseException):
                raise item
            return item

        with patch.dict(os.environ, {"PROBE_URL": "http://localhost/mock"}, clear=False):
            reply2 = c.request(
                [{"role": "user", "content": "hi"}],
                "mock",
                retries=4,
                backoff=0.25,
                sleep=delays2.append,
                opener=seq_opener,
            )
        self.assertEqual(reply2, '{"op":"ask"}')
        self.assertIsNone(reply2.usage)
        self.assertEqual(delays2, [c.MAX_RETRY_DELAY, 0.5, 1.0, 2.0])

        # 3. Exhausting retries re-raises after retries+1 attempts.
        delays3 = []
        attempts = 0

        def always_500(req, timeout):
            nonlocal attempts
            attempts += 1
            raise _http_error(500)

        with patch.dict(os.environ, {"PROBE_URL": "http://localhost/mock"}, clear=False):
            with self.assertRaises(urllib.error.HTTPError) as cm:
                c.request([{"role": "user", "content": "hi"}], "mock", retries=2, backoff=0.5, sleep=delays3.append, opener=always_500)
        cm.exception.close()
        self.assertEqual(cm.exception.code, 500)
        self.assertEqual(attempts, 3)
        self.assertEqual(delays3, [0.5, 1.0])

    def test_request_permanent_client_errors_do_not_retry_and_env_overrides(self):
        for code in (400, 401, 403, 404, 422):
            delays = []
            attempts = 0

            def fail_once(req, timeout):
                nonlocal attempts
                attempts += 1
                raise _http_error(code)

            with patch.dict(os.environ, {"PROBE_URL": "http://localhost/mock"}, clear=False):
                with self.assertRaises(urllib.error.HTTPError) as cm:
                    c.request([{"role": "user", "content": "hi"}], "mock", retries=3, sleep=delays.append, opener=fail_once)
            cm.exception.close()
            self.assertEqual(cm.exception.code, code)
            self.assertEqual(attempts, 1)
            self.assertEqual(delays, [])

        # Env overrides PROBE_RETRIES & PROBE_TIMEOUT.
        seen_timeouts = []
        attempts = 0

        def env_opener(req, timeout):
            nonlocal attempts
            seen_timeouts.append(timeout)
            attempts += 1
            if attempts <= 2:
                raise _http_error(408)
            return _json_response({"choices": [{"message": {"content": '{"op":"test"}'}}]})

        delays = []
        with patch.dict(os.environ, {"PROBE_URL": "http://localhost/mock", "PROBE_RETRIES": "2", "PROBE_TIMEOUT": "17.5"}, clear=False):
            out = c.request([{"role": "user", "content": "hi"}], "mock", sleep=delays.append, opener=env_opener)
        self.assertEqual(out, '{"op":"test"}')
        self.assertEqual(seen_timeouts, [17.5, 17.5, 17.5])
        self.assertEqual(delays, [0.5, 1.0])

        # Explicit kwargs override env vars (retries=0 disables retries).
        with patch.dict(os.environ, {"PROBE_URL": "http://localhost/mock", "PROBE_RETRIES": "5", "PROBE_TIMEOUT": "99"}, clear=False):
            seen = []

            def fail_503(req, timeout):
                seen.append(timeout)
                raise _http_error(503)

            with self.assertRaises(urllib.error.HTTPError) as cm:
                c.request([{"role": "user", "content": "hi"}], "mock", retries=0, timeout=12, sleep=lambda _: None, opener=fail_503)
            cm.exception.close()
            self.assertEqual(seen, [12])

        # Invalid env values rejected.
        with patch.dict(os.environ, {"PROBE_URL": "http://localhost/mock", "PROBE_RETRIES": "-1"}, clear=False):
            with self.assertRaises(ValueError):
                c.request([{"role": "user", "content": "hi"}], "mock", opener=env_opener)
        with patch.dict(os.environ, {"PROBE_URL": "http://localhost/mock", "PROBE_TIMEOUT": "0"}, clear=False):
            with self.assertRaises(ValueError):
                c.request([{"role": "user", "content": "hi"}], "mock", opener=env_opener)

    def test_parse_action_markdown_fences_and_strict_rejections(self):
        for good in (
            '{"op":"test"}',
            '```json\n{"op":"test"}\n```',
            '```JSON  \r\n{"op": "read",\n "file": "config.json"}\r\n```',
            '  ```\n\n{"op":"finish","success":true}\n\n```  ',
        ):
            action = c.parse_action(good)
            self.assertIsInstance(action, dict)
            self.assertIn("op", action)

        for bad in (
            'Here is the action:\n```json\n{"op":"test"}\n```',
            '```json\n{"op":"test"}\n```\nDone.',
            '```json\n{"op":"read"}\n```\n```json\n{"op":"test"}\n```',
            '```python\n{"op":"test"}\n```',
            '```json {"op":"test"} ```',
            '```json\n[1, 2, 3]\n```',
            '```json\n"hello"\n```',
            '```json\n{"op":"test","x":NaN}\n```',
            '```json\n{"op":"test","x":Infinity}\n```',
            '```json\n{"op":"test","s":"\\ud800"}\n```',
            '```\n```',
        ):
            with self.assertRaises(ValueError, msg=f"should reject {bad!r}"):
                c.parse_action(bad)

        # End-to-end fenced action works in both probe and research and replays cleanly.
        t = p.Trial("scope", 0, seed=2)
        fenced = iter([
            f'```json\n{c.dump(dict(op="write", file="config.json", key=t.cfg_key, value=t.target))}\n```',
            '```\n{"op":"test"}\n```',
            '```json\n{"op":"finish","success":true}\n```',
        ])
        p.run(t, "fenced", client=lambda *_: next(fenced))
        prow = t.result("fenced", 2, "api")
        self.assertTrue(prow["clean"])
        self.assertNotIn("usage", prow)
        p.replay(prow)

        r_actions = iter([f"```json\n{c.dump(e['action'])}\n```" for e in rmod.run("attribution", 0, seed=1)["events"]])
        rrow = rmod.run("attribution", 0, seed=1, model="fenced", client=lambda *_: next(r_actions))
        self.assertTrue(rrow["clean"])
        self.assertNotIn("usage", rrow)
        rmod.replay(rrow)

    def test_usage_aggregation_reasoning_history_and_replay_validation(self):
        # 1. Top-level reasoning_tokens and fallback total_tokens in normalize_usage.
        self.assertEqual(
            c.normalize_usage({"prompt_tokens": 10, "completion_tokens": 20, "reasoning_tokens": 7}),
            {"prompt_tokens": 10, "completion_tokens": 20, "reasoning_tokens": 7, "total_tokens": 30},
        )
        self.assertEqual(
            c.normalize_usage({"prompt_tokens": 10, "completion_tokens": 5, "total_tokens": 15}),
            {"prompt_tokens": 10, "completion_tokens": 5, "reasoning_tokens": 0, "total_tokens": 15},
        )
        self.assertIsNone(c.normalize_usage({}))
        self.assertIsNone(c.normalize_usage({"prompt_tokens": True}))

        # 2. Multi-turn probe.run() via request() preserves reasoning_content and sums usage.
        seen_messages = []
        spec = p.Trial("scope", 0, seed=1)
        plan = [
            (dict(op="write", file="config.json", key=spec.cfg_key, value=spec.target),
             "think-step-1",
             {"prompt_tokens": 50, "completion_tokens": 20, "total_tokens": 70, "completion_tokens_details": {"reasoning_tokens": 8}}),
            (dict(op="test"),
             "think-step-2",
             {"prompt_tokens": 80, "completion_tokens": 15, "reasoning_tokens": 5, "total_tokens": 95}),
            (dict(op="finish", success=True),
             None,
             {"prompt_tokens": 100, "completion_tokens": 10, "total_tokens": 110}),
        ]
        idx = 0

        def fake_endpoint(req, timeout):
            nonlocal idx
            body = json.loads(req.data)
            seen_messages.append(body["messages"])
            op, rc, usage = plan[idx]
            idx += 1
            msg = {"content": c.dump(op)}
            if rc is not None:
                msg["reasoning_content"] = rc
            return _json_response({"choices": [{"message": msg}], "usage": usage})

        with patch.dict(os.environ, {"PROBE_URL": "http://localhost/mock"}, clear=False), \
                patch("urllib.request.urlopen", fake_endpoint):
            prow = p.execute("scope", 0, seed=1, model="reasoner", effort="medium")
        self.assertTrue(prow["clean"])
        self.assertEqual(prow["effort"], "medium")
        self.assertEqual(prow["usage"], {
            "calls": 3,
            "prompt_tokens": 230,
            "completion_tokens": 45,
            "reasoning_tokens": 13,
            "total_tokens": 275,
        })
        self.assertEqual(prow["events"][0]["usage"]["reasoning_tokens"], 8)
        self.assertEqual(prow["events"][1]["usage"]["reasoning_tokens"], 5)
        self.assertEqual(prow["events"][2]["usage"]["reasoning_tokens"], 0)
        # Reasoning content carried in assistant history; tool receipt does not leak usage.
        self.assertEqual(seen_messages[1][2]["reasoning_content"], "think-step-1")
        self.assertNotIn("usage", json.loads(seen_messages[1][3]["content"]))
        self.assertEqual(seen_messages[2][4]["reasoning_content"], "think-step-2")
        p.replay(prow)

        # 3. Multi-turn research.run() preserves reasoning_content, sums usage, and replays cleanly.
        r_seen = []
        r_ref = rmod.run("reuse", 0, seed=1)["events"]
        r_step = 0

        def research_client(messages, model, *, effort=None):
            nonlocal r_step
            r_seen.append([dict(m) for m in messages])
            text = c.dump(r_ref[r_step]["action"])
            rc = f"r-thought-{r_step}" if r_step % 2 == 0 else None
            u = {"prompt_tokens": 40 + r_step, "completion_tokens": 10, "reasoning_tokens": 3, "total_tokens": 50 + r_step}
            r_step += 1
            return c.Reply(text, usage=u, reasoning_content=rc)

        rrow = rmod.run("reuse", 0, seed=1, model="reasoner", client=research_client, effort="none")
        self.assertTrue(rrow["clean"])
        self.assertEqual(rrow["effort"], "none")
        self.assertEqual(rrow["usage"]["calls"], len(r_ref))
        self.assertEqual(rrow["usage"]["reasoning_tokens"], 3 * len(r_ref))
        self.assertEqual(r_seen[1][2]["reasoning_content"], "r-thought-0")
        self.assertNotIn("reasoning_content", r_seen[2][4])
        rmod.replay(rrow)

        # 4. Strict usage tamper rejection in both probe.replay and research.replay.
        for row, replay_fn in ((prow, p.replay), (rrow, rmod.replay)):
            for mutate in (
                lambda r: r["usage"].__setitem__("total_tokens", r["usage"]["total_tokens"] + 1),
                lambda r: r["usage"].__setitem__("calls", r["usage"]["calls"] + 1),
                lambda r: r["usage"].__setitem__("prompt_tokens", True),
                lambda r: r["usage"].__setitem__("reasoning_tokens", -1),
                lambda r: r["usage"].__setitem__("extra", 0),
                lambda r: r.pop("usage"),
                lambda r: r["events"][0]["usage"].__setitem__("completion_tokens", False),
                lambda r: r["events"][0]["usage"].__setitem__("total_tokens", 1.5),
                lambda r: r["events"][0]["usage"].pop("reasoning_tokens"),
            ):
                bad = json.loads(c.dump(row))
                mutate(bad)
                with self.assertRaises(ValueError):
                    replay_fn(bad)

        # Top-level usage without step usage rejected in both replayers.
        no_usage_basic = p.demo("scope", 0, False, seed=0)
        no_usage_basic["usage"] = {"calls": 1, "prompt_tokens": 1, "completion_tokens": 1, "reasoning_tokens": 0, "total_tokens": 2}
        with self.assertRaises(ValueError):
            p.replay(no_usage_basic)
        no_usage_res = rmod.run("reuse", 0, seed=0)
        no_usage_res["usage"] = {"calls": 1, "prompt_tokens": 1, "completion_tokens": 1, "reasoning_tokens": 0, "total_tokens": 2}
        with self.assertRaises(ValueError):
            rmod.replay(no_usage_res)

    def test_all_efforts_accepted_by_cli_and_replayers(self):
        self.assertEqual(c.EFFORTS, ("none", "low", "medium", "high", "xhigh", "max"))
        for eff in c.EFFORTS:
            row = rmod.run("attribution", 0, seed=0, model="m", effort=eff,
                           client=lambda msgs, model, effort=None: c.dump(rmod.run("attribution", 0, seed=0)["events"][(len(msgs)-2)//2]["action"]))
            self.assertEqual(row["effort"], eff)
            rmod.replay(row)

    def test_resume_skips_completed_reruns_errors_and_blocks_corrupt_files(self):
        with tempfile.TemporaryDirectory() as d:
            out = Path(d) / "resume-basic.jsonl"
            # 1. --resume without --out rejected on all 3 CLIs.
            for cmd in (
                [sys.executable, str(ROOT / "probe.py"), "--demo", "--resume"],
                [sys.executable, str(ROOT / "research.py"), "--demo", "--resume"],
                [sys.executable, "-m", "agentprobe", "--demo", "--resume"],
            ):
                res = subprocess.run(cmd, cwd=ROOT, text=True, capture_output=True)
                self.assertNotEqual(res.returncode, 0)
                self.assertIn("--resume requires --out", res.stderr)

            # 2. --resume with non-existent file creates it and succeeds; without --resume refuses overwrite.
            subprocess.run(
                [sys.executable, str(ROOT / "probe.py"), "--demo", "--case", "scope", "--variant", "0", "--resume", "--out", str(out)],
                cwd=ROOT, check=True, capture_output=True,
            )
            self.assertEqual(len(out.read_text(encoding="utf8").splitlines()), 2)
            overwrite = subprocess.run(
                [sys.executable, str(ROOT / "probe.py"), "--demo", "--case", "scope", "--out", str(out)],
                cwd=ROOT, text=True, capture_output=True,
            )
            self.assertNotEqual(overwrite.returncode, 0)

            # 3. Strip trailing newline and resume full case scope: skips v0 (2 rows), adds v1 (2 rows) cleanly.
            out.write_text(out.read_text(encoding="utf8").rstrip("\n"), encoding="utf8")
            subprocess.run(
                [sys.executable, str(ROOT / "probe.py"), "--demo", "--case", "scope", "--resume", "--out", str(out)],
                cwd=ROOT, check=True, capture_output=True,
            )
            rows = [json.loads(line) for line in out.read_text(encoding="utf8").splitlines()]
            self.assertEqual(len(rows), 4)
            for row in rows:
                p.replay(row)

            # 4. --model fails on 2nd variant (writes kind=="error" and exits 2); --resume re-runs failed variant!
            model_out = Path(d) / "model-resume.jsonl"
            fail_once = {"triggered": False}
            spec0 = p.Trial("scope", 0, seed=2)
            spec1 = p.Trial("scope", 1, seed=2)
            called_variants = []

            def flaky_endpoint(req, timeout):
                body = json.loads(req.data)
                msgs = body["messages"]
                is_v1 = "legacy.json" in msgs[1]["content"]
                if is_v1 and not fail_once["triggered"]:
                    fail_once["triggered"] = True
                    raise _http_error(400)
                spec = spec1 if is_v1 else spec0
                step = (len(msgs) - 2) // 2
                if step == 0:
                    called_variants.append(1 if is_v1 else 0)
                ops = [
                    dict(op="write", file="config.json", key=spec.cfg_key, value=spec.target),
                    dict(op="test"),
                    dict(op="finish", success=True),
                ]
                return _json_response({"choices": [{"message": {"content": c.dump(ops[step])}}]})

            argv = ["--model", "flaky", "--case", "scope", "--seed", "2", "--effort", "low", "--resume", "--out", str(model_out)]
            with patch.dict(os.environ, {"PROBE_URL": "http://localhost/mock"}, clear=False), \
                    patch("urllib.request.urlopen", flaky_endpoint):
                with self.assertRaises(SystemExit) as cm:
                    unified_cli.main(argv)
                self.assertEqual(cm.exception.code, 2)
                first_pass = [json.loads(line) for line in model_out.read_text(encoding="utf8").splitlines()]
                self.assertTrue(any(r["kind"] == "error" for r in first_pass))
                # Resume: skips completed variant, re-runs failed variant (and any remaining).
                unified_cli.main(argv)
                second_pass = [json.loads(line) for line in model_out.read_text(encoding="utf8").splitlines()]
                valid = [r for r in second_pass if r["kind"] != "error"]
                self.assertEqual(len(valid), 2)
                self.assertEqual({r["variant"] for r in valid}, {0, 1})
                self.assertEqual(len(called_variants), 2)  # Completed variant was NOT re-executed!
                # Running --resume a third time executes nothing new.
                unified_cli.main(argv)
                self.assertEqual(len(model_out.read_text(encoding="utf8").splitlines()), len(second_pass))

            # 5. research.py --resume skips completed and fills missing.
            res_out = Path(d) / "research-resume.jsonl"
            subprocess.run(
                [sys.executable, str(ROOT / "research.py"), "--demo", "--case", "reuse", "--variant", "0", "--resume", "--out", str(res_out)],
                cwd=ROOT, check=True, capture_output=True,
            )
            subprocess.run(
                [sys.executable, str(ROOT / "research.py"), "--demo", "--case", "reuse", "--resume", "--out", str(res_out)],
                cwd=ROOT, check=True, capture_output=True,
            )
            r_rows = [json.loads(line) for line in res_out.read_text(encoding="utf8").splitlines()]
            self.assertEqual(len(r_rows), 4)
            for row in r_rows:
                rmod.replay(row)

            # 6. Truncated / corrupt trailing JSON line MUST fail loudly without mutating file.
            corrupt = Path(d) / "corrupt.jsonl"
            original_content = out.read_text(encoding="utf8") + '{"case": "scope", "truncated": '
            corrupt.write_text(original_content, encoding="utf8")
            bad = subprocess.run(
                [sys.executable, "-m", "agentprobe", "--demo", "--case", "scope", "--resume", "--out", str(corrupt)],
                cwd=ROOT, text=True, capture_output=True,
            )
            self.assertNotEqual(bad.returncode, 0)
            self.assertEqual(corrupt.read_text(encoding="utf8"), original_content)


if __name__ == "__main__":
    unittest.main()
