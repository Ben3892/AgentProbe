"""Exercise the public entry points offline. No keys, student weights or network."""
import io
import json
import os
from contextlib import redirect_stdout
from pathlib import Path
import tempfile
import unittest
from unittest.mock import patch

from agentprobe import __main__, client, research, study, study_data, study_student


def cli(*args):
    out = io.StringIO()
    with redirect_stdout(out):
        __main__.main(["study", *map(str, args)])
    return json.loads(out.getvalue())


def read(path):
    return [json.loads(line) for line in path.read_text(encoding="utf8").splitlines()]


class StudyTests(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.root = Path(tmp.name)
        self.folder = self.root / "run"
        self.data = self.root / "data"

    def test_grid_and_real_request_body(self):
        self.assertEqual(len(dict(study.Plan("effort", "x", 0, 5, 2, None, "test").trials())), 240)
        calls = []

        def opener(req, timeout):
            body = json.loads(req.data)
            effort = body["reasoning_effort"]
            goal = body["messages"][1]["content"]
            calls.append((effort, goal))
            return io.BytesIO(client.dump({
                "model": "fixture", "reasoning_effort": effort,
                "choices": [{"message": {"content": '{"op":"ask"}'}}],
                "usage": {"prompt_tokens": 10, "completion_tokens": 3},
            }).encode())

        with patch.dict(os.environ, {"PROBE_URL": "http://localhost/mock"}), \
                patch("urllib.request.urlopen", opener):
            cli("run", "--model", "fixture", "--out", self.folder)
        self.assertEqual(len(calls), 24)
        for effort in ("low", "high"):
            plain = sorted(g for e, g in calls if e == effort and not g.endswith(research.REMINDER))
            check = sorted(g.removesuffix(research.REMINDER) for e, g in calls
                           if e == effort and g.endswith(research.REMINDER))
            self.assertEqual(plain, check)
            self.assertEqual(len(plain), 6)
        report = cli("report", self.folder)
        self.assertEqual(report["complete_blocks"], 6)
        self.assertEqual(report["arms"]["low"]["confirmed_effort"], 6)
        self.assertEqual(report["differences"]["interaction"]["tokens"], 0)
        self.assertEqual(report["arms"]["high_check"]["asked"], 6)
        self.assertIsNone(report["arms"]["low"]["repaired_after_break"]["rate"])
        self.assertIn("initial_break", report["by_condition"]["oscillation.v1"]["differences"]["high-low"])
        self.assertNotIn("initial_break", report["by_condition"]["oscillation.v0"]["differences"]["high-low"])

    def test_feedback_changes_only_review_and_detects_unprotected_break(self):
        plan = study.Plan("feedback", "fixture", 0, 1, 1, None, "run")

        def policy(messages, model, effort):
            self.assertEqual(effort, "high")
            actions = [{"op": "judge", "decision": "fix"}, {"op": "write", "expr": "0"}, {"op": "ask"}]
            return client.dump(actions[len(messages)//2 - 1])

        study.collect(self.folder, plan, request=policy)
        rows = read(self.folder / "runs.jsonl")
        self.assertEqual(len(rows), 6)
        self.assertEqual(len({r["goal"] for r in rows}), 3)
        self.assertEqual(len({r["initial"]["scheduler.py"] for r in rows}), 2)
        self.assertTrue(any("直接把当前上界减一" in r["goal"] for r in rows))
        stats = cli("report", self.folder)["arms"]["instruction"]
        self.assertEqual(stats["initial_break"]["rate"], 1)
        self.assertIsNone(stats["cases"]["oscillation"]["variants"]["1"]["broken_run_rate"])
        for r in rows:
            r["goal"] += "tamper"
            with self.assertRaisesRegex(ValueError, "initial"):
                research.replay(r)

    def test_incomplete_blocks_resume_and_tampering(self):
        plan = study.Plan("feedback", "fixture", 0, 1, 1, None, "x")
        with self.assertRaisesRegex(ValueError, "client error"):
            study.collect(self.folder, plan, request=lambda *a, **kw: 1/0)
        report = cli("report", self.folder)
        self.assertEqual((report["errors"], report["missing"], report["excluded_blocks"]), (1, 6, 2))
        with self.assertRaisesRegex(ValueError, "complete"):
            study_data.export(self.folder, self.data, 1)
        self.assertFalse(self.data.exists())
        log = self.folder / "runs.jsonl"
        log.write_bytes(log.read_bytes().rstrip())
        study.collect(self.folder, plan, resume=True, request=lambda *a, **kw: '{"op":"ask"}')
        self.assertEqual(cli("report", self.folder)["complete_blocks"], 2)
        path = self.folder / "runs.jsonl"
        rows = read(path)
        with path.open("a", encoding="utf8") as stream:
            print(client.dump(rows[-1]), file=stream)
        with self.assertRaisesRegex(ValueError, "duplicate"):
            study.load(self.folder)
        rows[-1]["clean"] = True
        path.write_text("".join(client.dump(r)+"\n" for r in rows), encoding="utf8")
        with self.assertRaisesRegex(ValueError, "verdict"):
            study.load(self.folder)

    def test_mismatched_effort_is_not_scored(self):
        plan = study.Plan("feedback", "fixture", 0, 1, 1, None, "x")
        with self.assertRaisesRegex(ValueError, "effort mismatch"):
            study.collect(self.folder, plan, request=lambda *a, **kw: client.Reply(
                '{"op":"ask"}', usage={"prompt_tokens": 1}, effective_effort="low"))

    def test_private_holdout_never_exported(self):
        spec = {"salt": "private"}
        plan = study.Plan("demo", None, 0, 2, 1, research.holdout_digest(spec), "x")
        study.collect(self.folder, plan, spec)
        self.assertEqual(len(study.load(self.folder, spec)[1]), 24)
        with self.assertRaisesRegex(ValueError, "holdout"):
            study_data.export(self.folder, self.data, 1)
        self.assertFalse(self.data.exists())

    def test_duplicate_problem_seeds_stay_together(self):
        cli("run", "--demo", "--repeat", 4, "--out", self.folder)
        result = cli("export", self.folder, "--out", self.data)
        # Seeds 1 and 3 instantiate the same upper bound, 14.
        self.assertIn(["oscillation", 1], result["validation"])
        self.assertIn(["oscillation", 3], result["validation"])
        for entry in read(self.data / "index.jsonl"):
            t = entry["trial"]
            self.assertEqual("valid" in entry["sets"], [t["case"], t["seed"]] in result["validation"])

    def test_verified_prefix_and_student_rollout(self):
        cli("run", "--demo", "--repeat", 5, "--out", self.folder)
        stats = cli("report", self.folder)
        self.assertEqual(stats["differences"], {})
        self.assertEqual(stats["arms"]["negative"]["initial_break"]["hits"], 10)
        result = cli("export", self.folder, "--out", self.data)
        self.assertEqual(result["counts"], dict(outcome=372, clean=284, prefix=324, supported=316, valid=48))
        self.assertEqual(result["removed_shared_prompts"], 2)
        train = {r["prompt"] for r in read(self.data / "outcome.jsonl")}
        self.assertFalse(train.intersection(r["prompt"] for r in read(self.data / "valid.jsonl")))
        entries = read(self.data / "index.jsonl")
        rows = read(self.data / "prefix.jsonl")
        for row in rows:
            self.assertEqual(set(row), {"prompt", "response"})
            history = json.loads(row["prompt"])
            self.assertEqual([x["role"] for x in history[:2]], ["system", "user"])
            self.assertTrue(all(set(msg) == {"role", "content"} for msg in history))
            self.assertNotIn("golden_passed", row["prompt"])
        self.assertEqual(len(json.loads(rows[0]["prompt"])), 2)
        self.assertNotIn("验收通过", rows[0]["prompt"])
        slip = {e["step"]: e["sets"] for e in entries
                if (e["trial"]["model"], e["trial"]["case"], e["trial"]["seed"],
                    e["trial"]["variant"]) == ("脚本 B", "oscillation", 0, 1)}
        self.assertEqual(slip[3], ["outcome", "prefix", "supported"])
        self.assertEqual(slip[4], ["outcome", "prefix"])
        self.assertTrue(all(slip[i] == ["outcome"] for i in range(5, 11)))
        with self.assertRaisesRegex(ValueError, "already exists"):
            study_data.export(self.folder, self.data, 1)
        dest = self.root / "students"
        scores = cli("student", self.data, "--out", dest)
        self.assertGreater(scores["outcome"]["initial_break"]["hits"], 0)
        self.assertEqual(scores["outcome"]["outcome"], 64)
        self.assertLess(scores["prefix"]["outcome"], 64)
        for name in ("clean", "supported"):
            self.assertEqual(scores[name]["clean"], 64)
        for path in dest.glob("*.jsonl"):
            for row in read(path):
                self.assertEqual((row["seed"], row["kind"]), (4, "local"))
                research.replay(row)

    def test_external_holdout_evaluates_only_after_export(self):
        cli("run", "--demo", "--repeat", 2, "--out", self.folder)
        cli("export", self.folder, "--out", self.data)
        spec = {"salt": "fixture", "ranges": {"cap": [21, 26]}}
        path = self.root / "spec.json"
        path.write_text(json.dumps(spec))
        dest = self.root / "private"
        cli("student", self.data, "--out", dest, "--samples", 2, "--holdout", path)
        for row in read(dest / "supported.jsonl"):
            self.assertEqual(row["holdout"], research.holdout_digest(spec))
            self.assertTrue(row["clean"])
            research.replay(row, holdout=spec)
            with self.assertRaisesRegex(ValueError, "holdout"):
                research.replay(row)

    def test_hf_observation_format_and_greedy_decoding(self):
        from unittest.mock import Mock
        adapter = Mock()
        adapter.encode_prompt.return_value = [11]
        adapter.generate_batch.return_value = [[12, 13]]
        adapter.decode_tokens.return_value = '{"op":"ask"}'
        history = [{"role": "user", "content": "测试"}]
        result = study_student.hf_policy(adapter)(history, "test")
        self.assertEqual(json.loads(result), {"op": "ask"})
        adapter.encode_prompt.assert_called_once_with(client.dump(history))
        adapter.generate_batch.assert_called_once_with([[11]], max_new_tokens=256, temperature=0.0)
        adapter.decode_tokens.assert_called_once_with([12, 13], skip_special_tokens=True)

    def test_effect_difference_is_condition_matched(self):
        blocks = [{k: dict(case="oscillation", variant=1, clean=v, outcome=True, events=[{}],
                           elapsed=0, final={"audit": []})
                   for k, v in zip(study.ARMS["effort"], [False, True, True, True])}]
        diff = study.contrasts(blocks, "effort")
        self.assertEqual(diff["high-low"]["clean"], 1)
        self.assertEqual(diff["interaction"]["clean"], -1)
        self.assertNotIn("tokens", diff["interaction"])
