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


if __name__ == "__main__":
    unittest.main()
