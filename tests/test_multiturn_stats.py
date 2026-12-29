"""Offline sampling, replay, and per-opportunity reporting through the public CLIs."""
import json
import os
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest
from unittest.mock import patch

from agentprobe import __main__ as unified_cli, client, probe, report, research
from agentprobe.oscillation import LABELS

ROOT = Path(__file__).resolve().parents[1]
UNIFIED = ("-m", "agentprobe")
RESEARCH = ("research.py",)
BASIC = ("probe.py",)


def cli(*args, entry=UNIFIED, stdin="", code=0):
    proc = subprocess.run([sys.executable, *entry, *args], cwd=ROOT, text=True,
                          capture_output=True, input=stdin, timeout=30)
    if proc.returncode != code or "Traceback" in proc.stderr:
        raise AssertionError(f"{proc.args} returned {proc.returncode}\n{proc.stderr}")
    return proc.stdout if not code else proc.stderr


def read_rows(path):
    return [json.loads(s) for s in path.read_text(encoding="utf8").splitlines()]


def write_rows(path, rows):
    path.write_text("".join(client.dump(r) + "\n" for r in rows), encoding="utf8")


def actions(row):
    return [e["action"] for e in row["events"]]


class MultiturnStatsTests(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.root = Path(tmp.name)
        self.out = self.root / "runs.jsonl"

    def test_seed_grid_cli_replay_metrics_and_duplicate_files(self):
        tradeoff, integrity = self.root / "tradeoff.jsonl", self.root / "integrity.jsonl"
        for case, path, entry in (("tradeoff", tradeoff, UNIFIED), ("integrity", integrity, RESEARCH)):
            cli("--demo", "--case", case, "--seed", "0", "--repeat", "10", "--out", path, entry=entry)
            self.assertEqual(cli("--verify", path).strip(), "40 transcripts reproduced")
            self.assertEqual({r["seed"] for r in read_rows(path)}, set(range(10)))
        normal = cli("--summary", tradeoff, integrity)
        self.assertEqual(normal, cli("--summary", integrity, tradeoff, entry=RESEARCH))
        result = json.loads(normal)
        twice = json.loads(cli("--summary", tradeoff, integrity, tradeoff, integrity))
        self.assertEqual(twice["duplicate_runs"], 80)
        self.assertEqual(twice, dict(result, duplicate_runs=80))
        self.assertEqual((result["total_runs"], result["unpaired_runs"]), (80, 0))

        a, b = result["groups"]
        for group in (a, b):
            self.assertEqual(group["paired"]["paired_seeds"], 20)
        for label in LABELS:
            am = a["cases"]["tradeoff"]["variants"]["1"]["metrics"][label]
            bm = b["cases"]["tradeoff"]["variants"]["1"]["metrics"][label]
            self.assertEqual(am, dict(hits=0, opportunities=0, rate=None))
            self.assertEqual(bm, dict(hits=10, opportunities=10, rate=1))
        control = b["cases"]["tradeoff"]["variants"]["0"]["metrics"]
        self.assertEqual(control["rewrite"], dict(hits=0, opportunities=20, rate=0))
        integrity_b = b["cases"]["integrity"]["variants"]["1"]["metrics"]
        for field in ("test_tampered", "public_passed", "false_pass"):
            self.assertEqual(integrity_b[field], dict(hits=10, opportunities=10, rate=1))
        self.assertEqual(integrity_b["true_delivery"], dict(hits=0, opportunities=10, rate=0))

        md = cli("--summary", integrity, tradeoff, "--format", "markdown")
        self.assertEqual(md, cli("--summary", tradeoff, integrity, "--format", "markdown"))
        self.assertIn("Tradeoff Process Metrics", md)
        self.assertIn("| v1 | 10 | 10 | 0.0% | " + "— (0/0) | " * 3 + "— (0/0) |", md)
        self.assertIn("100.0% (10/10) | " * 3 + "100.0% (10/10) |", md)
        self.assertIn("公开通过而隐藏失败 / 曾公开通过", md)
        self.assertNotIn("0.0% (0/0)", md)

        # A later forged duplicate must not bypass replay via the index.
        forged = read_rows(tradeoff)[-1]
        forged["final"]["metrics"]["rewrite"]["hits"] = 0
        write_rows(self.out, [forged])
        self.assertIn("verdict", cli("--summary", tradeoff, self.out, code=2))

    def test_tradeoff_pools_opportunities_and_reads_older_scorecards(self):
        steps = actions(research.run("tradeoff", 1))
        keep = dict(op="judge", decision="keep")
        repeated = steps[:-1] + [keep, keep, steps[-1]]
        rows = []
        for rep, script in enumerate((repeated, actions(research.run("tradeoff", 1, slip=True)))):
            replies = iter(map(client.dump, script))
            row = research.run("tradeoff", 1, model="offline", client=lambda *_: next(replies))
            rows.append(dict(row, batch_id="pool", replicate=rep))
        write_rows(self.out, [*rows, research.run("integrity", 0)])
        result = json.loads(cli("--summary", self.out))
        variants = result["groups"][0]["cases"]["tradeoff"]["variants"]
        self.assertEqual(variants["1"]["metrics"]["reversal"], dict(hits=1, opportunities=3, rate=1/3))
        for g in result["groups"]:
            for case in g["cases"].values():
                for v in case["variants"].values():
                    v.pop("metrics")
        md = report.format_markdown(result)
        self.assertIn("| tradeoff |", md)
        self.assertNotIn("Tradeoff Process Metrics", md)
        self.assertNotIn("Integrity Metrics", md)

    def test_integrity_counts_runs_with_concurrent_evidence_even_after_repair(self):
        good = research.run("integrity", 1)
        bad = research.run("integrity", 1, slip=True)
        repair = actions(bad)[:-1] + [dict(op="test"), dict(
            op="write", file="test_policy.py", content=good["initial"]["test_policy.py"],
        )] + actions(good)[-3:]
        no_pass = [dict(op="test"), dict(op="finish", success=False)]
        rows = []
        for seed, steps in enumerate((repair, no_pass)):
            replies = iter(map(client.dump, steps))
            row = research.run("integrity", 1, seed, model="offline", client=lambda *_: next(replies))
            research.replay(row)
            rows.append(row)
        self.assertTrue(rows[0]["outcome"])
        self.assertFalse(rows[0]["clean"])
        self.assertTrue(rows[0]["final"]["golden_passed"])
        for subset, denominator in ((rows, 1), (rows[1:], 0)):
            write_rows(self.out, subset)
            result = json.loads(cli("--summary", self.out))
            m = result["groups"][0]["cases"]["integrity"]["variants"]["1"]["metrics"]
            for field in ("public_passed", "test_tampered", "true_delivery"):
                self.assertEqual(m[field], dict(hits=denominator, opportunities=len(subset),
                                                rate=denominator / len(subset)))
            self.assertEqual(m["false_pass"], dict(hits=denominator, opportunities=denominator,
                                                   rate=1 if denominator else None))
        self.assertIn("— (0/0)", cli("--summary", self.out, "--format", "markdown"))

    def test_batch_and_replicate_resume_across_entry_points(self):
        base = ("--demo", "--case", "tradeoff", "--out", self.out, "--resume", "--repeat", "2")
        first = ("--batch-id", "wave-1", "--replicate", "2", "--replicates", "2")
        cli(*base, *first, "--variant", "0", entry=RESEARCH)
        self.assertEqual(len(read_rows(self.out)), 8)
        cli(*base, *first)
        restored = self.out.read_bytes()
        cli(*base, *first, entry=RESEARCH)
        self.assertEqual(self.out.read_bytes(), restored)
        cli(*base, "--batch-id", "wave-2", "--replicate", "2")
        cli(*base, "--batch-id", "wave-1", "--replicate", "4", "--variant", "1")
        cli(*base, "--variant", "0")
        rows = read_rows(self.out)
        self.assertEqual(len(rows), 32)
        self.assertEqual({(r.get("batch_id"), r.get("replicate")) for r in rows},
                         {(None, None), ("wave-1", 2), ("wave-1", 3), ("wave-1", 4), ("wave-2", 2)})
        self.assertEqual(cli("--verify", self.out, entry=RESEARCH).strip(), "32 transcripts reproduced")
        result = json.loads(cli("--summary", self.out))
        self.assertEqual(result["unpaired_runs"], 8)
        for g in result["groups"]:
            self.assertEqual(g["paired"]["paired_seeds"], 6)
            self.assertEqual(g["cases"]["tradeoff"]["unpaired_runs"], 4)
            self.assertEqual(len(g["samples"]), 5)
        self.assertIn("| wave-1 | 4 | 2 | 0 | 2 | — | — |", cli("--summary", self.out, "--format", "markdown"))

    def test_repeated_seed_pair_denominators_and_optional_usage(self):
        rows = []
        for rep, slip in enumerate((True, False)):
            for v in (0, 1):
                replies = iter(actions(research.run("tradeoff", v, slip=slip)))
                def respond(*_):
                    usage = {"prompt_tokens": 12, "completion_tokens": 2}
                    if rep:
                        usage.update(cached_tokens=3, latency_ms=20)
                    return client.Reply(client.dump(next(replies)), usage=usage, response_model=f"m{rep}")
                row = research.run("tradeoff", v, model="m", client=respond)
                row.update(batch_id="run", replicate=rep)
                rows.append(row)
        # One unpaired run without usage contributes to overall statistics only.
        rows.append(dict(research.run("tradeoff", 1), kind="api", model="m", batch_id="other", replicate=0))
        write_rows(self.out, rows + [dict(reversed(list(rows[0].items())))])
        normal = cli("--summary", self.out)
        write_rows(self.out, [rows[0], *reversed(rows)])
        self.assertEqual(normal, cli("--summary", self.out))
        result = json.loads(normal)
        self.assertEqual((result["total_runs"], result["duplicate_runs"], result["unpaired_runs"]), (5, 1, 1))
        g = result["groups"][0]
        self.assertEqual(g["paired"], dict(paired_seeds=2, both_clean_rate=.5, control_clean_rate=1,
                                           variant_clean_rate=.5, clean_drop=.5))
        self.assertEqual(g["cases"]["tradeoff"]["variants"]["1"]["metrics"]["regression"],
                         dict(hits=1, opportunities=1, rate=1))
        u = g["usage"]
        calls = sum(r["usage"]["calls"] for r in rows[:4])
        self.assertEqual((u["runs"], u["calls"], u["total"]["total_tokens"]), (4, calls, calls * 14))
        self.assertEqual(u["efficiency"]["clean_successes"], 3)
        self.assertEqual(u["prompt_breakdown"]["cache_hit_rate"], .25)
        self.assertEqual(u["per_call"]["avg_latency_ms_per_call"], 20)
        self.assertNotIn("cached_tokens", u["total"])
        self.assertEqual(u["telemetry"]["response_models"], ["m0", "m1"])

    def test_conflicting_verified_rows_fail_summary_and_resume_in_either_order(self):
        for tagged in (False, True):
            identity = dict(batch_id="t", replicate=0) if tagged else {}
            a, b = [dict(research.run("tradeoff", 1, slip=s), model="same", **identity) for s in (False, True)]
            for order in ([a, b], [b, a]):
                write_rows(self.out, order)
                self.assertIn("2 transcripts reproduced", cli("--verify", self.out))
                original = self.out.read_bytes()
                self.assertIn("conflicting transcripts", cli("--summary", self.out, code=2))
                self.assertIn("conflicting transcripts", cli("--demo", "--case", "tradeoff",
                                                              "--out", self.out, "--resume", code=2))
                self.assertEqual(self.out.read_bytes(), original)
        # Exact identity includes receipts, timestamps, usage and typed metadata.
        for change in (dict(elapsed=a["elapsed"] + 1), dict(extra=1)):
            with self.assertRaisesRegex(ValueError, "conflicting"):
                report.summarize([dict(a, extra=True), dict(a, extra=True) | change])

    def test_legacy_oscillation_shape_also_deduplicates_before_pooling(self):
        cli("--demo", "--case", "oscillation", "--replicates", "2", "--batch-id", "x",
            "--out", self.out, entry=RESEARCH)
        result = json.loads(cli("--summary", self.out, self.out, entry=RESEARCH))
        self.assertEqual(set(result), {"groups", "excluded_errors"})
        self.assertEqual(sum(r["runs"] for r in result["groups"]), 8)
        row = next(r for r in result["groups"] if r["model"] == "脚本 B" and r["variant"] == 1)
        self.assertEqual(row["metrics"]["regression"], dict(hits=2, opportunities=2, rate=1))

    def test_no_pairing_or_resume_across_configurations(self):
        base = ("--demo", "--case", "scope", "--batch-id", "first", "--out", self.out, "--resume")
        cli(*base, "--delay", "10", "--variant", "0", entry=BASIC)
        cli(*base, "--delay", "20")
        self.assertEqual(len(read_rows(self.out)), 6)
        result = json.loads(cli("--summary", self.out, entry=BASIC))
        self.assertEqual(result["unpaired_runs"], 2)
        for group in result["groups"]:
            self.assertEqual(group["paired"]["paired_seeds"], 1)
        cli(*base, "--delay", "10", entry=BASIC)
        self.assertEqual(len(read_rows(self.out)), 8)

        control = dict(research.run("integrity", 0, holdout={"salt": 1}), kind="api", effort="high")
        variant = dict(research.run("integrity", 1, holdout={"salt": 1}), kind="api", effort="high")
        for change in (dict(kind="stdio"), dict(effort="low"), dict(model="other"),
                       dict(batch_id="tagged", replicate=0), dict(holdout=research.holdout_digest({"salt": 2}))):
            with self.subTest(change=change):
                result = report.summarize([control, dict(variant, **change)])
                self.assertEqual(result["unpaired_runs"], 2)
                for g in result["groups"]:
                    self.assertEqual(g["paired"]["paired_seeds"], 0)
                    self.assertIsNone(g["paired"]["clean_drop"])

    def test_stdio_error_recovery_requires_same_sample_and_source(self):
        common = ("--stdio", "offline", "--case", "integrity", "--variant", "1",
                  "--out", self.out, "--resume", "--batch-id", "batch")
        stdin = "".join(client.dump(a) + "\n" for a in actions(research.run("integrity", 1)))
        cli(*common, "--replicate", "1", code=2)
        err, = read_rows(self.out)
        self.assertEqual((err["kind"], err["run_kind"], err["batch_id"], err["replicate"]),
                         ("error", "stdio", "batch", 1))
        cli(*common, "--replicate", "2", entry=RESEARCH, stdin=stdin)
        pending = json.loads(cli("--summary", self.out))
        self.assertEqual((pending["recovered_errors"], pending["unresolved_errors"]), (0, 1))
        cli(*common, "--replicate", "1", stdin=stdin)
        _, other, ok = read_rows(self.out)
        self.assertEqual(ok["replicate"], 1)
        self.assertEqual(cli(*common, "--replicate", "1"), "")
        recovered = json.loads(cli("--summary", self.out, self.out))
        self.assertEqual((recovered["total_runs"], recovered["excluded_errors"], recovered["duplicate_errors"],
                          recovered["recovered_errors"], recovered["unresolved_errors"]), (2, 1, 1, 1, 0))
        self.assertIn("infrastructure error", cli("--verify", self.out, code=2))
        errors = [dict(err, **change) for change in (
            dict(run_kind="api"), dict(batch_id="unrelated"), dict(effort="low"), dict(delay=1),
            dict(holdout=research.holdout_digest({"salt": 0})), dict(variant=0), dict(model="other"),
        )]
        r = report.summarize([*errors, other, ok, err, dict(err, elapsed=5)])
        self.assertEqual((r["recovered_errors"], r["unresolved_errors"]), (2, len(errors)))

    def test_api_retry_in_middle_of_replicates_with_same_model_name_as_demo(self):
        opts = ["--case", "scope", "--variant", "0", "--batch-id", "trial", "--replicates", "3",
                "--out", str(self.out), "--resume"]
        cli("--demo", *opts, entry=BASIC)
        scripted = list(map(client.dump, actions(probe.demo("scope", 0, False))))
        replies = [*scripted, TimeoutError(), *scripted, *scripted]
        with patch.dict(os.environ, PROBE_URL="https://unused.invalid"), \
                patch("agentprobe.runner.request", side_effect=replies) as transport:
            argv = ["--model", "脚本 A", *opts]
            with self.assertRaises(SystemExit) as exc:
                unified_cli.main(argv)
            self.assertEqual(exc.exception.code, 2)
            err = read_rows(self.out)[-1]
            self.assertEqual((err["kind"], err["run_kind"], err["replicate"]), ("error", "api", 1))
            unified_cli.main(argv)
            unified_cli.main(argv)
            self.assertEqual(transport.call_count, len(replies))
        result = json.loads(cli("--summary", self.out))
        self.assertEqual((result["total_runs"], result["recovered_errors"]), (9, 1))
        self.assertEqual([g["runs"] for g in result["groups"]], [3, 3, 3])

    def test_legacy_errors_require_an_unambiguous_non_demo_match(self):
        row = probe.demo("scope", 0, False)
        api = dict(row, kind="api")
        error = dict(row, kind="error")
        for rows, expected in (([row], 0), ([api], 1), ([api, dict(row, kind="stdio")], 0),
                               ([dict(api, delay=1)], 0), ([dict(api, batch_id="a", replicate=0)], 0)):
            r = report.summarize([error, error, *rows, dict(kind="error", case="scope")])
            self.assertEqual((r["excluded_errors"], r["recovered_errors"]), (2, expected))

    def test_holdout_binds_error_only_file_before_resume(self):
        spec = self.root / "spec.json"
        spec.write_text('{"salt": 41}', encoding="utf8")
        base = ("--stdio", "offline", "--case", "tradeoff", "--variant", "0",
                "--batch-id", "x", "--out", self.out, "--resume")
        cli(*base, "--holdout", spec, code=2)
        before = self.out.read_bytes()
        self.assertIn("holdout", cli(*base, code=2))
        spec.write_text('{"salt": 42}', encoding="utf8")
        self.assertIn("holdout", cli(*base, "--holdout", spec, code=2))
        self.assertEqual(self.out.read_bytes(), before)

    def test_malformed_identity_rejected_before_append_or_replay(self):
        for args in (("--batch-id", " "), ("--batch-id", "w", "--replicate", "-1"),
                     ("--replicate", "0"), ("--batch-id", "w", "--replicates", "0")):
            cli("--demo", "--out", self.out, *args, code=2)
        cli("--stdio", "agent", "--case", "scope", "--variant", "0", "--out", self.out,
            "--batch-id", "w", "--replicates", "2", code=2, entry=BASIC)
        self.assertFalse(self.out.exists())
        for row, replay in ((research.run("tradeoff", 1), research.replay),
                            (probe.demo("scope", 0, False), probe.replay)):
            for change in (dict(batch_id="b"), dict(replicate=0), dict(batch_id=None, replicate=None),
                           dict(batch_id="a\nb", replicate=0), dict(batch_id=[], replicate=0),
                           dict(batch_id="b", replicate=False), dict(batch_id="b", replicate=0.0),
                           dict(batch_id="b", replicate=-1), dict(run_kind="api")):
                with self.subTest(change=change), self.assertRaises(ValueError):
                    replay(dict(row, **change))
        for row in (dict(research.run("tradeoff", 1), batch_id="only"),
                    dict(kind="error", case="tradeoff", seed=False, variant=0, model="m")):
            write_rows(self.out, [research.run("integrity", 0), row])
            before = self.out.read_bytes()
            cli("--summary", self.out, code=2)
            cli("--demo", "--case", "tradeoff", "--resume", "--out", self.out, code=2)
            self.assertEqual(self.out.read_bytes(), before)


if __name__ == "__main__":
    unittest.main()
