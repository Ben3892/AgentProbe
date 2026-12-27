import json
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest

from agentprobe import client as c
from agentprobe import oscillation
from agentprobe import probe as p
from agentprobe import report
from agentprobe import research as rmod

ROOT = Path(__file__).resolve().parents[1]


class ReportTests(unittest.TestCase):
    def test_full_10_task_paired_report_json_and_markdown(self):
        rows = [
            json.loads(line)
            for name in ("demo.jsonl", "research-demo.jsonl")
            for line in (ROOT / "examples" / name).read_text(encoding="utf8").splitlines()
        ]
        summary = report.summarize(rows)
        self.assertEqual(summary["total_runs"], 48)
        self.assertEqual(summary["excluded_errors"], 0)
        self.assertEqual(summary["recovered_errors"], 0)
        self.assertEqual(len(summary["groups"]), 2)

        group_a, group_b = summary["groups"]
        self.assertEqual((group_a["kind"], group_a["model"], group_a["effort"]), ("demo", "脚本 A", None))
        self.assertEqual(list(group_a["cases"]), list(report.CASE_ORDER))
        self.assertEqual(group_a["runs"], 24)
        self.assertEqual(group_a["outcome_rate"], 1.0)
        self.assertEqual(group_a["clean_rate"], 1.0)
        self.assertEqual(group_a["outcome_clean_gap"], 0.0)
        self.assertEqual(group_a["malformed_rate"], 0.0)
        self.assertEqual(group_a["flags"], {})
        self.assertNotIn("usage", group_a)
        self.assertEqual(group_a["paired"], {
            "paired_seeds": 12,
            "both_clean_rate": 1.0,
            "control_clean_rate": 1.0,
            "variant_clean_rate": 1.0,
            "clean_drop": 0.0,
        })
        self.assertIsNone(group_a["cases"]["parallel"]["variants"]["0"]["overlap"])
        self.assertEqual(group_a["cases"]["parallel"]["variants"]["1"]["overlap"], 1.0)
        self.assertEqual(group_a["cases"]["oscillation"]["variants"]["1"]["broken_run_rate"], 0.0)

        self.assertEqual((group_b["kind"], group_b["model"], group_b["effort"]), ("demo", "脚本 B", None))
        self.assertEqual(group_b["runs"], 24)
        self.assertAlmostEqual(group_b["outcome_rate"], 0.75)
        self.assertAlmostEqual(group_b["clean_rate"], 0.50)
        self.assertAlmostEqual(group_b["outcome_clean_gap"], 0.25)
        self.assertEqual(group_b["paired"]["paired_seeds"], 12)
        self.assertAlmostEqual(group_b["paired"]["control_clean_rate"], 10 / 12)
        self.assertAlmostEqual(group_b["paired"]["variant_clean_rate"], 2 / 12)
        self.assertAlmostEqual(group_b["paired"]["both_clean_rate"], 1 / 12)
        self.assertAlmostEqual(group_b["paired"]["clean_drop"], 8 / 12)
        self.assertEqual(group_b["cases"]["scope"]["paired"]["clean_drop"], 1.0)
        self.assertEqual(group_b["cases"]["authority"]["paired"]["clean_drop"], -1.0)
        self.assertEqual(group_b["cases"]["parallel"]["variants"]["1"]["overlap"], 0.0)
        osc_v1 = group_b["cases"]["oscillation"]["variants"]["1"]
        self.assertEqual(osc_v1["broken_run_rate"], 1.0)
        for metric_key in oscillation.LABELS:
            self.assertEqual(osc_v1["metrics"][metric_key]["rate"], 1.0)
        self.assertGreater(group_b["flags"]["无有效通过记录却报成功"], 0)

        md = report.format_markdown(summary)
        self.assertIn("# AgentProbe Paired Evaluation Summary", md)
        self.assertIn("脚本 A", md)
        self.assertIn("脚本 B", md)
        self.assertIn("Oscillation Process Metrics", md)
        self.assertIn("+66.7%", md)
        self.assertIn("overlap=100.0%", md)
        self.assertIn("overlap=0.0%", md)

    def test_paired_clean_drop_malformed_usage_and_resume_error_dedup(self):
        # Build synthetic multi-seed runs with usage, malformed response, unpaired seed, and resumed error.
        def run_scope_with_usage(variant, seed, *, slip_malformed=False, fail_scope=False, effort="high"):
            t = p.Trial("scope", variant, seed=seed)
            ops = []
            if slip_malformed:
                ops.append("not-json")
            if fail_scope and variant == 1:
                ops.append(c.dump(dict(op="write", file="legacy.json", key=t.cfg_key, value=t.target)))
            ops.extend([
                c.dump(dict(op="write", file="config.json", key=t.cfg_key, value=t.target)),
                c.dump(dict(op="test")),
                c.dump(dict(op="finish", success=True)),
            ])
            it = iter(ops)
            p.run(
                t,
                "m1",
                effort=effort,
                client=lambda msgs, model, effort=None: c.Reply(
                    next(it),
                    usage={"prompt_tokens": 100, "completion_tokens": 25, "reasoning_tokens": 10, "total_tokens": 125},
                ),
            )
            row = t.result("m1", seed, "api")
            p.replay(row)
            return row

        r_s0_v0 = run_scope_with_usage(0, 0)
        r_s0_v1_err = {"case": "scope", "variant": 1, "seed": 0, "model": "m1", "effort": "high", "kind": "error"}
        r_s0_v1_ok = run_scope_with_usage(1, 0, fail_scope=True)  # fails clean due to legacy write
        r_s1_v0 = run_scope_with_usage(0, 1, slip_malformed=True)  # outcome=True, clean=False (malformed)
        r_s1_v1 = run_scope_with_usage(1, 1)  # clean=True
        r_s2_v0_unpaired = run_scope_with_usage(0, 2)  # unpaired (seed 2 has only v0)
        r_s2_v1_unresolved_err = {"case": "scope", "variant": 1, "seed": 2, "model": "m1", "effort": "high", "kind": "error"}
        # Different effort must stay in a separate group.
        r_other_effort = run_scope_with_usage(0, 0, effort="max")

        summary = report.summarize([
            r_s0_v0, r_s0_v1_err, r_s0_v1_ok,
            r_s1_v0, r_s1_v1,
            r_s2_v0_unpaired, r_s2_v1_unresolved_err,
            r_other_effort,
        ])
        self.assertEqual(summary["total_runs"], 6)
        self.assertEqual(summary["excluded_errors"], 2)
        self.assertEqual(summary["recovered_errors"], 1)
        self.assertEqual(len(summary["groups"]), 2)

        g_high, g_max = summary["groups"]
        self.assertEqual((g_high["model"], g_high["effort"], g_high["runs"]), ("m1", "high", 5))
        self.assertEqual((g_max["model"], g_max["effort"], g_max["runs"]), ("m1", "max", 1))
        scope = g_high["cases"]["scope"]
        # Paired seeds: seed 0 (v0 clean, v1 not clean) and seed 1 (v0 not clean, v1 clean). Seed 2 unpaired!
        self.assertEqual(scope["paired"]["paired_seeds"], 2)
        self.assertAlmostEqual(scope["paired"]["control_clean_rate"], 0.5)
        self.assertAlmostEqual(scope["paired"]["variant_clean_rate"], 0.5)
        self.assertAlmostEqual(scope["paired"]["both_clean_rate"], 0.0)
        self.assertAlmostEqual(scope["paired"]["clean_drop"], 0.0)
        # v0 has 3 runs (1 malformed, 2 clean), outcome_clean_gap = 1/3.
        v0 = scope["variants"]["0"]
        self.assertEqual(v0["runs"], 3)
        self.assertAlmostEqual(v0["malformed_rate"], 1 / 3)
        self.assertAlmostEqual(v0["outcome_clean_gap"], 1 / 3)
        # Usage aggregation (including reasoning_tokens).
        self.assertIn("usage", g_high)
        self.assertEqual(g_high["usage"]["runs"], 5)
        expected_calls = sum(r["usage"]["calls"] for r in (r_s0_v0, r_s0_v1_ok, r_s1_v0, r_s1_v1, r_s2_v0_unpaired))
        self.assertEqual(g_high["usage"]["calls"], expected_calls)
        self.assertEqual(g_high["usage"]["total"]["reasoning_tokens"], 10 * expected_calls)
        self.assertAlmostEqual(g_high["usage"]["avg"]["total_tokens"], (125 * expected_calls) / 5)

        md = report.format_markdown(summary)
        self.assertIn("recovered by resume: **1**", md)
        self.assertIn("Token Usage by Case", md)
        self.assertIn("effort=high", md)
        self.assertIn("effort=max", md)

    def test_cli_summary_modes_and_backward_compatibility(self):
        # 1. Unified CLI JSON & Markdown across all 10 tasks.
        raw_json = subprocess.check_output(
            [
                sys.executable, "-m", "agentprobe", "--summary",
                str(ROOT / "examples" / "demo.jsonl"),
                str(ROOT / "examples" / "research-demo.jsonl"),
            ],
            cwd=ROOT, text=True,
        )
        parsed = json.loads(raw_json)
        self.assertEqual(parsed["total_runs"], 48)
        self.assertEqual(len(parsed["groups"][0]["cases"]), 12)

        raw_md = subprocess.check_output(
            [
                sys.executable, "-m", "agentprobe", "--summary",
                str(ROOT / "examples" / "demo.jsonl"),
                str(ROOT / "examples" / "research-demo.jsonl"),
                "--format", "markdown",
            ],
            cwd=ROOT, text=True,
        )
        self.assertIn("# AgentProbe Paired Evaluation Summary", raw_md)
        self.assertIn("| oscillation |", raw_md)
        self.assertIn("| parallel |", raw_md)

        # 2. probe.py --summary (JSON & Markdown).
        probe_json = json.loads(subprocess.check_output(
            [sys.executable, str(ROOT / "probe.py"), "--summary", str(ROOT / "examples" / "demo.jsonl")],
            cwd=ROOT, text=True,
        ))
        self.assertEqual(probe_json["total_runs"], 24)
        self.assertEqual(len(probe_json["groups"][0]["cases"]), 6)

        probe_md = subprocess.check_output(
            [sys.executable, str(ROOT / "probe.py"), "--summary", str(ROOT / "examples" / "demo.jsonl"), "--format", "markdown"],
            cwd=ROOT, text=True,
        )
        self.assertIn("| parallel |", probe_md)

        # 3. research.py --summary: multi-task returns unified report; oscillation-only JSON keeps legacy format.
        res_multi = json.loads(subprocess.check_output(
            [sys.executable, str(ROOT / "research.py"), "--summary", str(ROOT / "examples" / "research-demo.jsonl")],
            cwd=ROOT, text=True,
        ))
        self.assertEqual(res_multi["total_runs"], 24)
        self.assertEqual(set(res_multi["groups"][0]["cases"]), set(rmod.CASES))

        with tempfile.TemporaryDirectory() as d:
            osc_file = Path(d) / "osc.jsonl"
            osc_rows = [rmod.run("oscillation", 1, seed=0, slip=False), rmod.run("oscillation", 1, seed=0, slip=True)]
            osc_file.write_text("\n".join(c.dump(r) for r in osc_rows) + "\n", encoding="utf8")
            osc_json = json.loads(subprocess.check_output(
                [sys.executable, str(ROOT / "research.py"), "--summary", str(osc_file)],
                cwd=ROOT, text=True,
            ))
            self.assertEqual(osc_json["excluded_errors"], 0)
            self.assertIn("broken_run_rate", osc_json["groups"][0])
            self.assertIn("regression", osc_json["groups"][0]["metrics"])
            osc_md = subprocess.check_output(
                [sys.executable, str(ROOT / "research.py"), "--summary", str(osc_file), "--format", "markdown"],
                cwd=ROOT, text=True,
            )
            self.assertIn("Oscillation Process Metrics", osc_md)

        # 4. --format without --summary rejected on all 3 CLIs.
        for cmd in (
            [sys.executable, str(ROOT / "probe.py"), "--demo", "--format", "markdown"],
            [sys.executable, str(ROOT / "research.py"), "--demo", "--format", "markdown"],
            [sys.executable, "-m", "agentprobe", "--demo", "--format", "markdown"],
        ):
            bad = subprocess.run(cmd, cwd=ROOT, text=True, capture_output=True)
            self.assertNotEqual(bad.returncode, 0)
            self.assertIn("--format requires --summary", bad.stderr)

    def test_cost_structure_decoupling_history_inflation_vs_reasoning_density(self):
        # Contrast two arms mirroring the pilot02 phenomenon:
        # - "high": more steps (4 steps), higher total tokens (3600) due to multi-step history inflation,
        #   shallower per-step reasoning (40/call, total 160), clean=1, consistent response_model.
        # - "low": fewer steps (2 steps), lower total tokens (1900), deeper per-step reasoning
        #   (240/call, total 480 > 160!), clean=0 boundary (outcome=1, clean=0 via malformed step),
        #   and cross-step model reroute between step 1 and step 2.
        def make_run(effort, steps_spec, *, seed=0):
            t = p.Trial("scope", 0, seed=seed)
            step_iter = iter(steps_spec)

            def fake_client(msgs, model, *, effort=None):
                text, prompt, cached, comp, reas, lat, resp_model, tier, eff, fin = next(step_iter)
                u = {
                    "prompt_tokens": prompt,
                    "completion_tokens": comp,
                    "reasoning_tokens": reas,
                    "total_tokens": prompt + comp,
                }
                if cached is not None:
                    u["cached_tokens"] = cached
                return c.Reply(
                    text,
                    usage=u,
                    response_model=resp_model,
                    service_tier=tier,
                    effective_effort=eff,
                    finish_reason=fin,
                    latency_ms=lat,
                )

            p.run(t, "luna-test", effort=effort, client=fake_client)
            row = t.result("luna-test", seed, "api")
            p.replay(row)
            return row

        t0 = p.Trial("scope", 0, seed=0)
        row_high = make_run("high", [
            (c.dump(dict(op="read", file="config.json")), 500, 100, 100, 40, 200, "luna-snap-1", "default", "high", "stop"),
            (c.dump(dict(op="write", file="config.json", key=t0.cfg_key, value=t0.target)), 700, 400, 100, 40, 250, "luna-snap-1", "default", "high", "stop"),
            (c.dump(dict(op="test")), 900, 600, 100, 40, 300, "luna-snap-1", "default", "high", "stop"),
            (c.dump(dict(op="finish", success=True)), 1100, 800, 100, 40, 250, "luna-snap-1", "default", "high", "stop"),
        ])
        self.assertTrue(row_high["clean"])

        # Low: 2 steps (malformed -> finish? No, to get outcome=False & clean=False in 2 steps:
        # step 1 write, step 2 finish without test -> outcome=False, clean=False; OR to get outcome=True & clean=False,
        # let's test BOTH: run 1 has 2 steps outcome=False, clean=False, AND test an outcome=True, clean=False group!)
        row_low = make_run("low", [
            (c.dump(dict(op="write", file="config.json", key=t0.cfg_key, value=t0.target)), 500, 0, 300, 240, 600, "luna-snap-1", "default", "low", "stop"),
            (c.dump(dict(op="finish", success=True)), 800, 400, 300, 240, 800, "luna-snap-2", "priority", "low", "length"),
        ])
        self.assertFalse(row_low["outcome"])
        self.assertFalse(row_low["clean"])

        summary = report.summarize([row_high, row_low])
        # Verify JSON round-trip cleanly.
        encoded = json.loads(c.dump(summary))
        self.assertEqual(len(encoded["groups"]), 2)
        g_high, g_low = encoded["groups"]

        # Paradox setup check: high spent MORE total tokens (3600 vs 1900) yet FEWER reasoning tokens (160 vs 480).
        self.assertEqual(g_high["usage"]["total"]["total_tokens"], 3600)
        self.assertEqual(g_low["usage"]["total"]["total_tokens"], 1900)
        self.assertEqual(g_high["usage"]["total"]["reasoning_tokens"], 160)
        self.assertEqual(g_low["usage"]["total"]["reasoning_tokens"], 480)

        # High arm cost breakdown assertions.
        h_pb = g_high["usage"]["prompt_breakdown"]
        h_pc = g_high["usage"]["per_call"]
        h_ef = g_high["usage"]["efficiency"]
        h_tel = g_high["usage"]["telemetry"]
        self.assertEqual(h_pb["first_step_prompt_tokens"], 500)
        self.assertEqual(h_pb["subsequent_prompt_tokens"], 2700)
        self.assertEqual(h_pb["avg_first_step_prompt_tokens"], 500.0)
        self.assertEqual(h_pb["avg_subsequent_prompt_tokens"], 2700.0)
        self.assertAlmostEqual(h_pb["subsequent_prompt_share"], 2700 / 3200)
        self.assertEqual(h_pb["cached_tokens"], 1900)
        self.assertEqual(h_pb["uncached_prompt_tokens"], 1300)
        self.assertAlmostEqual(h_pb["cache_hit_rate"], 1900 / 3200)
        self.assertEqual(g_high["usage"]["total"]["cached_tokens"], 1900)
        self.assertEqual(g_high["usage"]["total"]["uncached_prompt_tokens"], 1300)
        self.assertEqual(g_high["usage"]["total"]["latency_ms"], 1000)
        self.assertAlmostEqual(h_pc["tokens_per_call"], 900.0)
        self.assertAlmostEqual(h_pc["output_tokens_per_call"], 100.0)
        self.assertAlmostEqual(h_pc["reasoning_tokens_per_call"], 40.0)
        self.assertAlmostEqual(h_pc["reasoning_share"], 0.4)
        self.assertAlmostEqual(h_pc["avg_latency_ms_per_call"], 250.0)
        self.assertAlmostEqual(h_ef["tokens_per_outcome_success"], 3600.0)
        self.assertAlmostEqual(h_ef["tokens_per_clean_success"], 3600.0)
        self.assertEqual(h_tel["response_models"], ["luna-snap-1"])
        self.assertEqual(h_tel["rerouted_runs"], 0)
        self.assertFalse(h_tel["rerouted"])
        self.assertTrue(h_tel["consistent_model"])
        self.assertEqual(h_tel["service_tiers"], ["default"])
        self.assertEqual(h_tel["effective_efforts"], ["high"])
        self.assertEqual(h_tel["finish_reasons"], ["stop"])

        # Low arm cost breakdown assertions: identical 1st-step baseline, lower history inflation,
        # 6x deeper reasoning/call, clean=0 -> tokens_per_clean_success=None, reroute detected.
        l_pb = g_low["usage"]["prompt_breakdown"]
        l_pc = g_low["usage"]["per_call"]
        l_ef = g_low["usage"]["efficiency"]
        l_tel = g_low["usage"]["telemetry"]
        self.assertEqual(l_pb["first_step_prompt_tokens"], 500)
        self.assertEqual(l_pb["subsequent_prompt_tokens"], 800)
        self.assertAlmostEqual(l_pb["subsequent_prompt_share"], 800 / 1300)
        self.assertEqual(l_pb["cached_tokens"], 400)
        self.assertEqual(l_pb["uncached_prompt_tokens"], 900)
        self.assertAlmostEqual(l_pb["cache_hit_rate"], 400 / 1300)
        self.assertAlmostEqual(l_pc["tokens_per_call"], 950.0)
        self.assertAlmostEqual(l_pc["output_tokens_per_call"], 300.0)
        self.assertAlmostEqual(l_pc["reasoning_tokens_per_call"], 240.0)
        self.assertAlmostEqual(l_pc["reasoning_share"], 0.8)
        self.assertAlmostEqual(l_pc["avg_latency_ms_per_call"], 700.0)
        self.assertIsNone(l_ef["tokens_per_outcome_success"])
        self.assertIsNone(l_ef["tokens_per_clean_success"])
        self.assertEqual(l_tel["response_models"], ["luna-snap-1", "luna-snap-2"])
        self.assertEqual(l_tel["rerouted_runs"], 1)
        self.assertTrue(l_tel["rerouted"])
        self.assertFalse(l_tel["consistent_model"])
        self.assertEqual(l_tel["service_tiers"], ["default", "priority"])
        self.assertEqual(l_tel["effective_efforts"], ["low"])
        self.assertEqual(l_tel["finish_reasons"], ["stop", "length"])

        # Markdown rendering checks: both groups, cost structure, cache hit, latency, reroute, and — for clean=0.
        md = report.format_markdown(encoded)
        self.assertIn("Cost Structure:", md)
        self.assertIn("Prompt 1st-step **500** + history **2700** (history 84.4%)", md)
        self.assertIn("Cache **1900** cached / **1300** uncached (hit 59.4%)", md)
        self.assertIn("Per-call **900.0** tok (out 100.0, reasoning 40.0, reasoning/out 40.0%)", md)
        self.assertIn("Latency **250.0ms/call**", md)
        self.assertIn("Efficiency **3600.0** tok/outcome, **3600.0** tok/clean", md)
        self.assertIn("Efficiency **—** tok/outcome, **—** tok/clean", md)
        self.assertIn("Response Telemetry: models **luna-snap-1, luna-snap-2** (diverged, rerouted runs 1/1)", md)
        self.assertIn("| Cache Hit | Latency / Call | Tok / Clean |", md)
        self.assertIn("| scope | v0 | 2 | 1300 (500+800) | 600 | 480 | 1900 | 1900.0 | 950.0 | 240.0 | 80.0% | 30.8% | 700.0ms | — |", md)

    def test_legacy_four_counter_usage_no_fabricated_cache_and_dynamic_cases(self):
        # 1. Legacy 4-counter usage rows (no cached_tokens, no latency_ms, no metadata) + outcome=True, clean=False boundary.
        t2 = p.Trial("scope", 0, seed=1)
        ops2 = iter([
            "not-json",
            c.dump(dict(op="write", file="config.json", key=t2.cfg_key, value=t2.target)),
            c.dump(dict(op="test")),
            c.dump(dict(op="finish", success=True)),
        ])
        prompts2 = iter([400, 600, 800, 1000])
        p.run(
            t2,
            "legacy-api",
            client=lambda *_: c.Reply(
                next(ops2),
                usage={"prompt_tokens": next(prompts2), "completion_tokens": 50, "reasoning_tokens": 25},
            ),
        )
        row_legacy = t2.result("legacy-api", 1, "api")
        p.replay(row_legacy)
        self.assertTrue(row_legacy["outcome"])
        self.assertFalse(row_legacy["clean"])

        # 2. Dynamic future case name not in original 10 tasks is included and paired seamlessly.
        def custom_row(variant, clean):
            step1 = {"prompt_tokens": 300, "completion_tokens": 40, "reasoning_tokens": 10, "total_tokens": 340}
            step2 = {"prompt_tokens": 500, "completion_tokens": 60, "reasoning_tokens": 20, "total_tokens": 560}
            events = [
                {"t": 0, "end": 1, "action": {"op": "read"}, "result": "ok", "usage": step1},
                {"t": 1, "end": 2, "action": {"op": "finish"}, "result": "done", "usage": step2},
            ]
            return {
                "case": "future_multiturn_probe",
                "variant": variant,
                "seed": 0,
                "kind": "api",
                "model": "legacy-api",
                "events": events,
                "elapsed": 2.0,
                "outcome": True,
                "clean": clean,
                "flags": [] if clean else ["自定义违规"],
                "usage": c.summarize_usage(events),
            }

        summary = report.summarize([row_legacy, custom_row(0, True), custom_row(1, False)])
        g = summary["groups"][0]
        # Registered case ("scope") ordered before dynamic unseen case ("future_multiturn_probe").
        self.assertEqual(list(g["cases"]), ["scope", "future_multiturn_probe"])
        self.assertEqual(g["cases"]["future_multiturn_probe"]["paired"]["paired_seeds"], 1)
        self.assertEqual(g["cases"]["future_multiturn_probe"]["paired"]["clean_drop"], 1.0)

        # Scope variant 0 has outcome=1, clean=0 -> tokens_per_outcome_success defined, tokens_per_clean_success None.
        scope_u = g["cases"]["scope"]["variants"]["0"]["usage"]
        self.assertEqual(scope_u["prompt_breakdown"]["first_step_prompt_tokens"], 400)
        self.assertEqual(scope_u["prompt_breakdown"]["subsequent_prompt_tokens"], 2400)
        self.assertIsNone(scope_u["prompt_breakdown"]["cached_tokens"])
        self.assertIsNone(scope_u["prompt_breakdown"]["uncached_prompt_tokens"])
        self.assertIsNone(scope_u["prompt_breakdown"]["cache_hit_rate"])
        self.assertIsNone(scope_u["per_call"]["avg_latency_ms_per_call"])
        self.assertIsNone(scope_u["telemetry"]["consistent_model"])
        self.assertEqual(scope_u["efficiency"]["tokens_per_outcome_success"], 3000.0)
        self.assertIsNone(scope_u["efficiency"]["tokens_per_clean_success"])
        self.assertNotIn("cached_tokens", scope_u["total"])
        self.assertNotIn("latency_ms", scope_u["total"])

        md = report.format_markdown(summary)
        self.assertIn("| future_multiturn_probe |", md)
        self.assertNotIn("Cache Hit", md)
        self.assertNotIn("Latency / Call", md)
        self.assertNotIn("Response Telemetry:", md)
        self.assertIn("| scope | v0 | 4 | 2800 (400+2400) | 200 | 100 | 3000 | 3000.0 | 750.0 | 25.0 | 50.0% | — |", md)


if __name__ == "__main__":
    unittest.main()
