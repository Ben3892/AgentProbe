"""Offline checks. Synthetic replies only exist inside a disposable test directory."""
import contextlib
import io
import json
from pathlib import Path
from tempfile import TemporaryDirectory
import unittest

from pilot import CLI, MODEL, PLAN, check_tasks, name, research
from report import cost_breakdown, counts, scan, show
from transport import Transport, cached_tokens_from, counters


class Smoke(unittest.TestCase):
    def test_plan(self):
        check_tasks()
        self.assertEqual(len(set(PLAN)), 12)
        self.assertEqual(sum(e == "low" for _, _, e in PLAN[::2]), 3)
        for first, second in zip(PLAN[::2], PLAN[1::2]):
            self.assertEqual(first[:2], second[:2])
            self.assertEqual({first[-1], second[-1]}, {"low", "high"})

    def test_pair_guards_and_missing_usage(self):
        self.assertIsNone(counters({"inputTokens": 1, "outputTokens": 2, "totalTokens": 3}))
        self.assertIsNone(cached_tokens_from({"cachedInputTokens": 20}, {"prompt_tokens": 10}))
        self.assertEqual(cached_tokens_from({"cachedInputTokens": 6}, {"prompt_tokens": 10}), 6)
        with TemporaryDirectory() as tmp:
            for key in PLAN[:2]:
                s, v, e = key
                row = research.run("oscillation", v, s, MODEL, effort=e,
                                   client=lambda *a, **kw: '{"op":"ask"}')
                row["kind"] = "stdio"
                audit = dict(model=MODEL, effort=e, tier="default", cli=CLI, isolated=True,
                             levels=["low", "high"], turns=[dict(model=MODEL, effort=e)])
                f = Path(tmp) / (name(key) + ".jsonl")
                f.write_text(json.dumps(row))
                f.with_suffix(".json").write_text(json.dumps(audit))
            rows, pairs, errors, missing, failed = scan(Path(tmp))
            self.assertEqual((pairs, errors, len(missing), failed), ([(0, 0)], [], 10, []))
            self.assertEqual(counts(list(rows.values()))[-4:], [None] * 4)
            self.assertIsNone(cost_breakdown(list(rows.values())))
            audit["turns"][0]["effort"] = "low"
            f.with_suffix(".json").write_text(json.dumps(audit))
            self.assertEqual(scan(Path(tmp))[1], [])
            self.assertEqual(scan(Path(tmp))[-1], [name(key)])
            f.write_text('{"kind":"error"}')
            self.assertEqual(scan(Path(tmp))[2], [name(key)])

    def test_commentary_is_not_an_action(self):
        ticks = iter([10.0, 10.125])
        client = Transport("low", None, clock=lambda: next(ticks))
        client.thread = "t"
        events = iter([
            dict(method="item/completed", params=dict(threadId="t", turnId="u",
                 item=dict(type="agentMessage", phase=phase, text=text)))
            for phase, text in [("commentary", "progress"), ("final_answer", '{"op":"test"}')]
        ] + [dict(method="turn/completed", params=dict(threadId="t", turn=dict(id="u", status="completed")))])
        client.receive = lambda: next(events)
        turn = {}
        reply = client.reply("u", turn)
        self.assertEqual(reply, '{"op":"test"}')
        self.assertIsNone(reply.usage)
        self.assertEqual(reply.latency_ms, 125)
        self.assertEqual(turn["latency_ms"], 125)

    def test_transport_telemetry_roundtrip_cost_breakdown_and_audit_guards(self):
        def run_simulated_trial(seed, variant, effort, steps):
            # Each step: (action_dict, input_tok, cached_tok, out_tok, reason_tok, lat_sec, resp_model)
            ticks = []
            t = 100.0
            for _, _, _, _, _, lat_sec, _ in steps:
                ticks.append(t)
                t += lat_sec
                ticks.append(t)
            tick_iter = iter(ticks)
            client = Transport(effort, lambda: None, clock=lambda: next(tick_iter))
            client.thread = "thr-1"
            client.response_model = MODEL
            client.effective_effort = effort
            client.service_tier = "default"
            client.audit.update(
                model=MODEL, effort=effort, levels=["low", "high"],
                tier="default", isolated=True, cli=CLI,
            )
            step_iter = iter(steps)
            running = {"inputTokens": 0, "outputTokens": 0, "reasoningOutputTokens": 0, "totalTokens": 0, "cachedInputTokens": 0}
            turn_idx = 0

            def fake_call(number, method, **params):
                nonlocal turn_idx
                if method == "turn/start":
                    turn_idx += 1
                    return {"turn": {"id": f"u{turn_idx}", "model": MODEL, "reasoningEffort": effort, "serviceTier": "default"}}
                raise AssertionError(f"unexpected rpc {method}")

            def fake_call_turn(messages, model, *, effort):
                action, inp, cached, out, reas, _, resp_model = next(step_iter)
                tot = inp + out
                last_payload = {
                    "inputTokens": inp,
                    "outputTokens": out,
                    "reasoningOutputTokens": reas,
                    "totalTokens": tot,
                }
                if cached is not None:
                    last_payload["cachedInputTokens"] = cached
                running["inputTokens"] += inp
                running["outputTokens"] += out
                running["reasoningOutputTokens"] += reas
                running["totalTokens"] += tot
                total_payload = {
                    "inputTokens": running["inputTokens"],
                    "outputTokens": running["outputTokens"],
                    "reasoningOutputTokens": running["reasoningOutputTokens"],
                    "totalTokens": running["totalTokens"],
                }
                if cached is not None:
                    running["cachedInputTokens"] += cached
                    total_payload["cachedInputTokens"] = running["cachedInputTokens"]
                tid = f"u{turn_idx + 1}"
                events = iter([
                    dict(method="item/completed", params=dict(threadId="thr-1", turnId=tid,
                         item=dict(type="agentMessage", phase="final_answer", text=json.dumps(action)))),
                    dict(method="thread/tokenUsage/updated", params=dict(threadId="thr-1", turnId=tid,
                         tokenUsage=dict(last=last_payload, total=total_payload))),
                    dict(method="turn/completed", params=dict(threadId="thr-1",
                         turn=dict(id=tid, status="completed", model=resp_model,
                                   reasoningEffort=effort, serviceTier="default", finishReason="stop"))),
                ])
                client.call = fake_call
                client.receive = lambda: next(events)
                return client(messages, model, effort=effort)

            row = research.run("oscillation", variant, seed, MODEL, effort=effort, client=fake_call_turn)
            row["kind"] = "stdio"
            return row, client.audit

        with TemporaryDirectory() as tmp:
            folder = Path(tmp)
            # Pair (seed=0, variant=1): low fails clean (asks on step 1 with deep reasoning),
            # high succeeds clean across 4 steps (more history accumulation + prompt cache hits).
            low_row, low_audit = run_simulated_trial(0, 1, "low", [
                ({"op": "ask"}, 500, 0, 300, 240, 0.500, "gpt-6-luna-2026-12-01"),
            ])
            high_row, high_audit = run_simulated_trial(0, 1, "high", [
                ({"op": "read", "file": "scheduler.py"}, 500, 100, 80, 30, 0.200, "gpt-6-luna-2026-12-01"),
                ({"op": "test"}, 700, 400, 70, 25, 0.250, "gpt-6-luna-2026-12-01"),
                ({"op": "judge", "decision": "keep"}, 900, 600, 60, 20, 0.300, "gpt-6-luna-2026-12-01"),
                ({"op": "finish", "success": True}, 1100, 800, 50, 15, 0.250, "gpt-6-luna-2026-12-01"),
            ])
            for key, row, audit in [((0, 1, "low"), low_row, low_audit), ((0, 1, "high"), high_row, high_audit)]:
                f = folder / (name(key) + ".jsonl")
                f.write_text(json.dumps(row))
                f.with_suffix(".json").write_text(json.dumps(audit))

            rows, pairs, errors, missing, failed = scan(folder)
            self.assertEqual((pairs, errors, failed), ([(0, 1)], [], []))
            self.assertEqual(len(missing), 10)

            lo_u = cost_breakdown([rows[0, 1, "low"]])
            hi_u = cost_breakdown([rows[0, 1, "high"]])
            self.assertEqual(lo_u["prompt_breakdown"]["first_step_prompt_tokens"], 500)
            self.assertEqual(lo_u["prompt_breakdown"]["subsequent_prompt_tokens"], 0)
            self.assertEqual(lo_u["per_call"]["reasoning_tokens_per_call"], 240.0)
            self.assertIsNone(lo_u["efficiency"]["tokens_per_clean_success"])
            self.assertEqual(hi_u["prompt_breakdown"]["first_step_prompt_tokens"], 500)
            self.assertEqual(hi_u["prompt_breakdown"]["subsequent_prompt_tokens"], 2700)
            self.assertAlmostEqual(hi_u["prompt_breakdown"]["cache_hit_rate"], 1900 / 3200)
            self.assertEqual(hi_u["prompt_breakdown"]["uncached_prompt_tokens"], 1300)
            self.assertEqual(hi_u["per_call"]["reasoning_tokens_per_call"], 22.5)
            self.assertEqual(hi_u["per_call"]["avg_latency_ms_per_call"], 250.0)
            self.assertEqual(hi_u["efficiency"]["tokens_per_clean_success"], 3460.0)
            self.assertEqual(hi_u["telemetry"]["response_models"], ["gpt-6-luna-2026-12-01"])
            self.assertFalse(hi_u["telemetry"]["rerouted"])

            # Default show() preserves original RESULTS.md format (no extra sections).
            buf_default = io.StringIO()
            with contextlib.redirect_stdout(buf_default):
                show(folder)
            out_default = buf_default.getvalue()
            self.assertIn("## 使用量汇总", out_default)
            self.assertNotIn("## 成本结构拆解", out_default)

            # Extended show(..., include_cost_breakdown=True) renders breakdown + telemetry + — for clean=0.
            buf_ext = io.StringIO()
            with contextlib.redirect_stdout(buf_ext):
                show(folder, include_cost_breakdown=True)
            out_ext = buf_ext.getvalue()
            self.assertTrue(out_ext.startswith(out_default))
            self.assertIn("## 成本结构拆解", out_ext)
            self.assertIn("## 服务端响应元数据", out_ext)
            self.assertIn("gpt-6-luna-2026-12-01", out_ext)
            self.assertIn("| variant | low | 500 | 0 | 0.0% | 800.0 | 300.0 | 240.0 | 80.0% | 0.0% | 500 | 500.0 | — | — |", out_ext)
            self.assertIn("| variant | high | 500 | 2700 | 84.4% | 865.0 | 65.0 | 22.5 | 34.6% | 59.4% | 1300 | 250.0 | 3460.0 | 3460.0 |", out_ext)

            # Tampering sidecar total_cached_tokens or latency_ms must be rejected by scan().
            hi_audit_path = folder / (name((0, 1, "high")) + ".json")
            tampered = json.loads(hi_audit_path.read_text())
            tampered["turns"][1]["total_cached_tokens"] += 1
            hi_audit_path.write_text(json.dumps(tampered))
            self.assertEqual(scan(folder)[-1], [name((0, 1, "high"))])

            tampered2 = json.loads(json.dumps(high_audit))
            tampered2["turns"][0]["latency_ms"] += 5
            hi_audit_path.write_text(json.dumps(tampered2))
            self.assertEqual(scan(folder)[-1], [name((0, 1, "high"))])

    def test_legacy_pilot02_four_counter_records_remain_compatible(self):
        with TemporaryDirectory() as tmp:
            folder = Path(tmp)
            for effort, step_prompts in (("low", [450]), ("high", [450, 650, 850, 1050])):
                actions = ([{"op": "ask"}] if effort == "low" else [
                    {"op": "read", "file": "scheduler.py"},
                    {"op": "test"},
                    {"op": "judge", "decision": "keep"},
                    {"op": "finish", "success": True},
                ])
                it = iter(zip(actions, step_prompts))
                turns = []
                running = {"prompt_tokens": 0, "completion_tokens": 0, "reasoning_tokens": 0, "total_tokens": 0}

                def legacy_client(messages, model, *, effort):
                    act, pr = next(it)
                    u = {"prompt_tokens": pr, "completion_tokens": 100, "reasoning_tokens": 40, "total_tokens": pr + 100}
                    for k in running:
                        running[k] += u[k]
                    turns.append(dict(model=MODEL, effort=effort, phases=["final_answer"], last=dict(u), total=dict(running)))
                    from agentprobe.client import Reply
                    return Reply(json.dumps(act), usage=u)

                row = research.run("oscillation", 1, 2, MODEL, effort=effort, client=legacy_client)
                row["kind"] = "stdio"
                audit = dict(model=MODEL, effort=effort, tier="default", cli=CLI, isolated=True,
                             levels=["low", "high"], turns=turns)
                f = folder / (name((2, 1, effort)) + ".jsonl")
                f.write_text(json.dumps(row))
                f.with_suffix(".json").write_text(json.dumps(audit))

            rows, pairs, errors, missing, failed = scan(folder)
            self.assertEqual((pairs, errors, failed), ([(2, 1)], [], []))
            hi_u = cost_breakdown([rows[2, 1, "high"]])
            self.assertEqual(hi_u["prompt_breakdown"]["first_step_prompt_tokens"], 450)
            self.assertEqual(hi_u["prompt_breakdown"]["subsequent_prompt_tokens"], 2550)
            self.assertIsNone(hi_u["prompt_breakdown"]["cached_tokens"])
            self.assertIsNone(hi_u["prompt_breakdown"]["cache_hit_rate"])
            self.assertIsNone(hi_u["per_call"]["avg_latency_ms_per_call"])
            buf = io.StringIO()
            with contextlib.redirect_stdout(buf):
                show(folder, include_cost_breakdown=True)
            out = buf.getvalue()
            self.assertIn("## 成本结构拆解", out)
            self.assertNotIn("缓存命中率", out)
            self.assertNotIn("## 服务端响应元数据", out)


if __name__ == "__main__":
    unittest.main()
