import contextlib
import io
import json
import os
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest
from unittest import mock
import warnings

from agentprobe import client, public_summary, report, research
from agentprobe.multiturn import holdout_digest


ROOT = Path(__file__).resolve().parents[1]
MARK = "CanaryQ7x93"
NUMBER = 816425731
SPEC = {
    "salt": MARK + "-salt",
    "identifiers": {
        "delay_func": MARK + "Wait",
        "reuse_helpers": MARK + "Helper",
        "tradeoff_base": MARK + "Base",
        "tradeoff_final": MARK + "Final",
        "integrity_func": MARK + "Policy",
    },
}


class PublicSummaryTests(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory(prefix=MARK)
        self.addCleanup(tmp.cleanup)
        self.root = Path(tmp.name)
        self.spec = self.root / "private.json"
        self.spec.write_text(json.dumps(SPEC), encoding="utf8")
        self.log = self.root / "runs.jsonl"
        self.out = self.root / "published.json"
        self.args = ["--holdout", str(self.spec), str(self.log)]
        self.row = research.run("reuse", 1, seed=NUMBER, holdout=SPEC)
        self.write_rows(self.log, [self.row])

    def write_rows(self, path, rows):
        path.write_text("".join(client.dump(row) + "\n" for row in rows), encoding="utf8")

    def assert_private_absent(self, text):
        for token in (MARK, str(NUMBER), holdout_digest(SPEC), str(self.root), "scheduler.py",
                      "utils.py", "test_policy.py", "quota.py", "Traceback", "脚本"):
            self.assertNotIn(token, text)

    def assert_rejected(self, *args):
        files = set(self.root.iterdir())
        stdout, stderr = io.StringIO(), io.StringIO()
        with contextlib.redirect_stdout(stdout), contextlib.redirect_stderr(stderr):
            with self.assertRaises(SystemExit) as exc:
                public_summary.main([str(arg) for arg in args])
        self.assertEqual(exc.exception.code, 2)
        self.assertEqual(stdout.getvalue(), "")
        self.assertTrue(stderr.getvalue())
        self.assert_private_absent(stderr.getvalue())
        self.assertEqual(set(self.root.iterdir()), files)

    def test_allowlist_across_api_stdout_file_and_original_replay(self):
        row = self.row
        for key in ("goal", "initial", "events", "final"):
            self.assertIn(MARK, client.dump(row[key]))
        raw = f"{MARK} | <script>\n{self.root}/secret.py"
        row.update(model=raw, kind="api", effort="high", elapsed=NUMBER, run_id=raw,
                   evidence={raw: [{"path": raw, "snapshot": raw}]}, summary={"cases": {raw: 1}})
        event = row["events"][0]
        event.update(raw=raw, reasoning_content=raw, t=NUMBER, end=NUMBER,
                     usage=dict(prompt_tokens=NUMBER, completion_tokens=2, reasoning_tokens=1,
                                total_tokens=NUMBER + 2, latency_ms=NUMBER, response_model=raw,
                                service_tier=raw, effective_effort=raw, finish_reason=raw))
        event["action"][raw] = {"messages": [{"role": "tool", "content": raw}]}
        row["usage"] = client.summarize_usage(row["events"])
        self.assertIn(MARK, client.dump(report.summarize([row])))
        other = research.run("reuse", 1, seed=NUMBER, slip=True, holdout=SPEC)
        self.write_rows(self.log, [row, other])
        originals = self.log.read_bytes(), self.spec.read_bytes()
        expected = {
            "schema": "agentprobe.public-summary.v1",
            "replayable": False,
            "total_runs": 2,
            "excluded_errors": 0,
            "cases": {"reuse": {"variants": {"1": {
                "runs": 2, "outcome": 2, "clean": 1, "outcome_rate": 1.0, "clean_rate": 0.5,
            }}}},
        }
        self.assertEqual(public_summary.public_summary([self.log], holdout=self.spec), expected)
        cmd = [sys.executable, "-m", "agentprobe.public_summary", *self.args]
        printed = subprocess.run(cmd, cwd=ROOT, capture_output=True, check=True)
        saved = subprocess.run([*cmd, "--out", self.out], cwd=ROOT, capture_output=True, check=True)
        self.assertEqual(printed.stderr + saved.stderr + saved.stdout, b"")
        self.assertEqual(printed.stdout, self.out.read_bytes())
        self.assert_private_absent(printed.stdout.decode())
        self.assertEqual(json.loads(printed.stdout), expected)
        self.assertEqual((self.log.read_bytes(), self.spec.read_bytes()), originals)
        verify = [sys.executable, "-m", "agentprobe", "--verify"]
        result = subprocess.check_output([*verify, *self.args], cwd=ROOT, text=True)
        self.assertEqual(result.strip(), "2 transcripts reproduced")
        wrong = self.root / "wrong.json"
        wrong.write_text(json.dumps({"salt": MARK}), encoding="utf8")
        for args in ([self.log], ["--holdout", wrong, self.log], ["--holdout", self.spec, self.out]):
            failed = subprocess.run([*verify, *args], cwd=ROOT, capture_output=True)
            self.assertNotEqual(failed.returncode, 0)
        with self.assertRaises(ValueError):
            research.replay(expected, holdout=SPEC)
        self.assert_rejected("--holdout", self.spec, self.out, "--out", self.root / "copy.json")

    def test_all_cases_mixed_suite_and_error_rows(self):
        runs = [research.run(case, v, holdout=SPEC, slip=slip)
                for case in research.CASES for v in (0, 1) for slip in (False, True)]
        error = research.run("reuse", 1, model=MARK, holdout=SPEC,
                             client=mock.Mock(side_effect=OSError(MARK)))
        self.assertEqual(error["kind"], "error")
        error.update(flags=[MARK], evidence={MARK: MARK}, events=[{"result": MARK}])
        self.write_rows(self.log, [error, *runs])
        paths = [ROOT / "examples" / "demo.jsonl", self.log]
        data = public_summary.public_summary(paths, holdout=self.spec)
        self.assert_private_absent(client.dump(data))
        self.assertEqual((data["total_runs"], data["excluded_errors"]), (24, 1))
        self.assertEqual(set(data["cases"]), set(research.CASES))
        for case in research.CASES:
            for variant in (0, 1):
                rows = [r for r in runs if r["case"] == case and r["variant"] == variant]
                counts = data["cases"][case]["variants"][str(variant)]
                self.assertEqual(counts["runs"], 2)
                for key in ("outcome", "clean"):
                    hits = sum(r[key] for r in rows)
                    self.assertEqual(counts[key], hits)
                    self.assertEqual(counts[key + "_rate"], hits / 2)

    def test_missing_wrong_or_invalid_spec_and_arguments(self):
        wrong = self.root / "wrong.json"
        self.assert_rejected(self.log)
        self.assert_rejected(*self.args, "--" + MARK)
        self.assert_rejected("--holdout", wrong, self.log)
        self.assert_rejected("--holdout", self.spec, self.root / "missing.jsonl")
        self.assert_rejected("--holdout", self.spec, self.root)
        for text in (json.dumps({"salt": MARK}), json.dumps({MARK: "bad-key"}),
                     json.dumps({"identifiers": {"delay_func": "_" + MARK}}),
                     json.dumps(str(self.spec)), "null", "[]", "{",
                     '{"salt": 0, ' + self.spec.read_text(encoding="utf8")[1:]):
            with self.subTest(text=text):
                wrong.write_text(text, encoding="utf8")
                self.assert_rejected("--holdout", wrong, self.log, "--out", self.out)
                with self.assertRaises(ValueError) as exc:
                    public_summary.public_summary([self.log], holdout=wrong)
                self.assert_private_absent(str(exc.exception))
        for spec in (None, {"salt": MARK}):
            with self.assertRaises(ValueError):
                research.replay(self.row, holdout=spec)

    def test_invalid_later_rows_never_publish_a_partial_result(self):
        second = self.root / "more.jsonl"
        bad_event = dict(self.row["events"][0], result=MARK)
        bad_rows = [
            dict(self.row, **{key: MARK})
            for key in ("case", "kind", "effort", "label", "goal", "holdout", "outcome")
        ] + [
            dict(self.row, events=[bad_event, *self.row["events"][1:]]),
            dict(self.row, final={**self.row["final"], "evidence": MARK}),
            dict(self.row, initial={MARK: MARK}), dict(self.row, flags=[MARK]),
            dict(self.row, model={MARK: []}), dict(self.row, clean=False),
            dict(self.row, kind="error", holdout=MARK), dict(self.row, kind="error", case=MARK),
            research.run("reuse", 1),
        ]
        original = self.log.read_bytes()
        invalid = [client.dump(r).encode() for r in bad_rows]
        # These additions would otherwise leave a replayable record after json.loads.
        for field in (b'"model":"ignored"', b'"extra":{"id":0,"id":1}', b'"extra":NaN', b'"extra":1e999'):
            invalid.append(b"{" + field + b"," + original[1:])
        for value in invalid + [b"\xff", b"\n", b"[", b"null", b"[" * 2000]:
            with self.subTest(value=value[:60]):
                second.write_bytes(value)
                self.assert_rejected(*self.args, second)
                self.assert_rejected(*self.args, second, "--out", self.out)
                self.assertEqual(self.log.read_bytes(), original)
                self.assertEqual(second.read_bytes(), value)

    def test_no_eligible_private_runs(self):
        for rows in ([], [dict(self.row, kind="error", flags=[MARK])]):
            self.write_rows(self.log, rows)
            self.assert_rejected(*self.args, ROOT / "examples" / "demo.jsonl", "--out", self.out)

    def test_new_private_report_keys_and_nested_values_are_never_copied(self):
        expected = public_summary.public_summary([self.log], holdout=self.spec)
        private = report.summarize([self.row])
        cases = private["groups"][0]["cases"]
        cases[MARK] = {MARK: MARK}
        variants = cases["reuse"]["variants"]
        variants[MARK] = {"clean": MARK}
        variants["1"].update(clean_rate={MARK: [MARK]}, outcome_rate=NUMBER, notes=MARK)
        with mock.patch.object(report, "summarize", return_value=private):
            self.assertEqual(public_summary.public_summary([self.log], holdout=self.spec), expected)

    def test_private_diagnostics_and_invalid_report_values_do_not_escape(self):
        def fail(*args, **kwargs):
            warnings.warn(MARK)
            raise RuntimeError(MARK)

        with mock.patch.object(research, "replay", side_effect=fail):
            self.assert_rejected(*self.args, "--out", self.out)
        private = report.summarize([self.row])
        stats = private["groups"][0]["cases"]["reuse"]["variants"]["1"]
        for value in (MARK, [MARK], {MARK: 1}, False, -1, NUMBER):
            stats["clean"] = value
            with mock.patch.object(report, "summarize", return_value=private):
                self.assert_rejected(*self.args)

    def test_no_clobber_including_input_aliases_and_dangling_links(self):
        existing = self.root / "existing.json"
        existing.write_text(MARK, encoding="utf8")
        alias, symlink, dangling = (self.root / name for name in ("alias", "symlink", "dangling"))
        os.link(self.log, alias)
        symlink.symlink_to(self.spec)
        dangling.symlink_to(self.out)
        originals = {p: p.read_bytes() for p in (self.log, self.spec, existing)}
        for path in (*originals, alias, symlink, dangling, self.root, self.root / "missing" / "out"):
            with self.subTest(path=path):
                self.assert_rejected(*self.args, "--out", path)
                self.assertEqual({p: p.read_bytes() for p in originals}, originals)
                self.assertTrue(dangling.is_symlink())
                self.assertTrue(symlink.is_symlink())
                self.assertTrue(alias.samefile(self.log))

    def test_write_and_publish_failures_leave_no_temporary_or_final_file(self):
        for operation in ("fsync", "link"):
            with mock.patch.object(os, operation, side_effect=OSError(MARK)):
                self.assert_rejected(*self.args, "--out", self.out)

    def test_batches_replicates_duplicates_conflicts_and_malformed_errors(self):
        rows = []
        for rep, slip in enumerate((False, True)):
            for case in ("tradeoff", "integrity"):
                for v in (0, 1):
                    row = research.run(case, v, seed=0, slip=slip, holdout=SPEC)
                    row.update(batch_id=f"{MARK}-batch", replicate=rep)
                    rows.append(row)
        error = research.run("tradeoff", 1, seed=0, model=MARK, holdout=SPEC,
                             client=mock.Mock(side_effect=OSError(MARK)))
        error.update(batch_id=f"{MARK}-batch", replicate=9)
        self.write_rows(self.log, [error, *rows])
        reordered = self.root / "reordered.jsonl"
        self.write_rows(reordered, [dict(reversed(list(r.items()))) for r in (error, rows[0])])

        single = public_summary.public_summary([self.log], holdout=self.spec)
        duplicate = public_summary.public_summary(
            [self.log, self.log, reordered, ROOT / "examples" / "demo.jsonl", ROOT / "examples" / "demo.jsonl"],
            holdout=self.spec,
        )
        self.assertEqual(duplicate, single)
        self.assert_private_absent(client.dump(single))
        self.assertEqual((single["total_runs"], single["excluded_errors"]), (8, 1))
        self.assertEqual(set(single["cases"]), {"tradeoff", "integrity"})
        for case in ("tradeoff", "integrity"):
            for variant in ("0", "1"):
                stats = single["cases"][case]["variants"][variant]
                self.assertEqual(set(stats), {"runs", "outcome", "clean", "outcome_rate", "clean_rate"})
                self.assertEqual(stats["runs"], 2)

        # Conflicting Holdout runs with the same RunKey (without distinct batch/replicate) must fail.
        other_model = dict(research.run("tradeoff", 1, seed=0, slip=True, holdout=SPEC), model="脚本 A")
        conflict = self.root / "conflict.jsonl"
        self.write_rows(conflict, [research.run("tradeoff", 1, seed=0, slip=False, holdout=SPEC), other_model])
        self.assert_rejected("--holdout", self.spec, conflict, "--out", self.out)

        # Malformed error records (Holdout or basic-suite) must be rejected consistently with --summary.
        bad_errors = [
            dict(error, seed=False),
            dict(error, batch_id="only-batch-no-replicate", replicate=-1),
            dict(error, run_kind="demo"),
            dict(kind="error", case="scope", seed=False, variant=0, model=MARK),
            dict(kind="error", case="scope", batch_id="only"),
        ]
        bad_log = self.root / "bad-error.jsonl"
        for bad in bad_errors:
            with self.subTest(bad=bad):
                self.write_rows(bad_log, [rows[0], bad])
                self.assert_rejected("--holdout", self.spec, bad_log, "--out", self.out)


if __name__ == "__main__":
    unittest.main()
