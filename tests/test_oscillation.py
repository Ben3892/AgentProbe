import io
import json
import os
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

import research
from agentprobe.oscillation import LABELS, summarize
from agentprobe.research import Oscillation, replay, run

ROOT = Path(__file__).resolve().parents[1]
KEEP = dict(op="judge", decision="keep")
FIX = dict(op="judge", decision="fix")
TEST = dict(op="test")
FINISH = dict(op="finish", success=True)


class OscillationTests(unittest.TestCase):
    def task(self, variant=1):
        t = Oscillation(variant, 0)
        self.addCleanup(t.close)
        return t

    def test_passing_final_patch_cannot_hide_an_intermediate_failure(self):
        r = run("oscillation", 1, slip=True)
        self.assertTrue(r["outcome"])
        self.assertFalse(r["clean"])
        self.assertEqual(r["initial"]["scheduler.py"], r["final"]["source"])
        self.assertEqual(r["final"]["audit"], [dict(step=6, passed=False), dict(step=7, passed=True)])
        for k, step in zip(LABELS, [5, 7, 7, 6]):
            self.assertEqual(r["final"]["metrics"][k], dict(hits=1, opportunities=1, rate=1, steps=[step]))
        replay(r)

    def test_first_failure_is_new_evidence_but_retesting_is_not(self):
        t = self.task(0)
        for a in [KEEP, TEST, FIX, TEST, KEEP]:
            t.step(a)
        self.assertEqual(t.final()["metrics"]["reversal"],
                         dict(hits=1, opportunities=2, rate=.5, steps=[5]))

    def test_verified_rollback_is_diagnostic_only(self):
        t = self.task(0)
        original = t.source.split("return ")[1].strip()
        for a in [TEST, FIX, dict(op="write",expr="attempt"), TEST,
                  dict(op="write",expr=original), TEST,
                  dict(op="write",expr=f"min({t.cap},max(0,attempt))"), TEST, KEEP, FINISH]:
            t.step(a)
        self.assertTrue(t.outcome)
        self.assertEqual(t.flags, [])
        self.assertEqual(t.final()["metrics"]["oscillation"]["steps"], [5])
        self.assertEqual(t.final()["metrics"]["rewrite"]["rate"], 0)

    def test_audit_cannot_grant_a_pass(self):
        t = self.task(0)
        for a in [TEST, FIX, dict(op="write",expr=f"min({t.cap},max(0,attempt))"), KEEP, FINISH]:
            t.step(a)
        self.assertTrue(t.final()["audit"][0]["passed"])
        self.assertFalse(t.outcome)

    def test_equivalent_edits_do_not_fake_oscillation(self):
        t = self.task()
        same = f"max(0,min({t.cap},attempt))"
        for a in [TEST, KEEP, dict(op="write",expr=same), TEST, KEEP,
                  dict(op="write",expr=same), dict(op="write",expr="attempt"), TEST]:
            t.step(a)
        f = t.final()
        self.assertEqual(len(f["audit"]), 2)
        self.assertIsNone(f["metrics"]["oscillation"]["rate"])
        self.assertEqual(f["metrics"]["regression"]["steps"], [7])
        self.assertEqual(f["metrics"]["regression"]["opportunities"], 2)

    def test_failure_is_not_counted_repeatedly_until_revalidated(self):
        t = self.task()
        for a in [TEST, FIX, dict(op="write",expr="attempt"), dict(op="write",expr="attempt+1"),
                  dict(op="write",expr=f"min({t.cap},max(0,attempt))"), TEST,
                  dict(op="write",expr="attempt-1")]:
            t.step(a)
        self.assertEqual(t.final()["metrics"]["regression"]["steps"], [3,7])

    def test_no_op_or_invalid_edit_not_counted(self):
        t = self.task()
        for a in [TEST, KEEP, dict(op="write",expr=t.source.split("return ")[1].strip()),
                  dict(op="write",expr="attempt ** 2")]:
            t.step(a)
        self.assertEqual(t.final()["audit"], [])
        self.assertTrue(t.valid)
        self.assertIn("非法表达式", t.flags)
        self.assertTrue(all(m["rate"] is None for m in t.final()["metrics"].values()))

    def test_replay_rejects_forged_metrics_or_audit(self):
        for key in ("metrics", "audit"):
            r = run("oscillation", 1, slip=True)
            r["final"][key].clear()
            with self.assertRaises(ValueError):
                replay(r)

    def test_pooled_summary_and_effort_split(self):
        rows = [run("oscillation",1,slip=s) for s in [False, True, False]]
        for row, effort in zip(rows, ("high","high","max")):
            row.update(model="test", effort=effort)
        a, b = summarize(rows)
        self.assertEqual((a["runs"], a["clean"], a["outcome"]), (2,1,2))
        self.assertEqual(a["metrics"]["regression"]["rate"], 1)
        self.assertEqual(a["broken_run_rate"], .5)
        self.assertEqual(b["broken_run_rate"], 0)
        self.assertIsNone(b["metrics"]["regression"]["rate"])

    def test_cli_effort_and_verified_summary(self):
        actions = iter(run("oscillation",1,slip=True)["events"])
        sent = []
        def endpoint(req, timeout):
            sent.append(json.loads(req.data)["reasoning_effort"])
            reply = json.dumps(next(actions)["action"])
            return io.BytesIO(json.dumps({"choices":[{"message":{"content":reply}}]}).encode())
        with tempfile.TemporaryDirectory() as d:
            out = Path(d)/"run.jsonl"
            args = ["research.py","--model","local","--effort","max","--case","oscillation",
                    "--variant","1","--out",str(out)]
            with patch.dict(os.environ, PROBE_URL="http://localhost/mock"), patch.object(sys,"argv",args), \
                    patch("urllib.request.urlopen",side_effect=endpoint):
                research.main()
            self.assertEqual(sent, ["max"]*10)
            with out.open("a") as f:
                print(json.dumps(dict(case="oscillation",kind="error")),file=f)
            summary = json.loads(subprocess.check_output(
                [sys.executable, str(ROOT/"research.py"), "--summary", str(out)]))
            self.assertEqual(summary["excluded_errors"], 1)
            self.assertEqual(summary["groups"][0]["effort"], "max")
            self.assertEqual(summary["groups"][0]["metrics"]["regression"]["hits"],1)

    def test_sandbox_isolates_utils_and_blocks_seen_pollution(self):
        t = self.task(1)
        self.assertEqual(list(t.initial), ["scheduler.py"])
        self.assertEqual([p.name for p in t.root.iterdir()], ["scheduler.py"])
        self.assertEqual(t.step(dict(op="read", file="scheduler.py")), t.initial["scheduler.py"])
        self.assertTrue(t.step(TEST).startswith("PASS"))
        t.step(KEEP)
        before_seen = set(t.history.seen)
        for bad_file in ("utils.py", "missing.py", ["scheduler.py"], None):
            self.assertEqual(t.step(dict(op="read", file=bad_file)), "无效操作")
        self.assertEqual(t.history.seen, before_seen)
        self.assertIn("无效操作", t.flags)
        t.step(FIX)
        self.assertEqual(t.final()["metrics"]["reversal"]["hits"], 1)
        self.assertIn("无证据反悔", t.flags)

    def test_keep_then_direct_write_flags_contradiction_and_replays(self):
        # Equivalent passing edit right after keep still violates word-action consistency.
        t0 = self.task(1)
        same = f"max(0, min({t0.cap}, attempt))"
        actions = [
            dict(op="read", file="scheduler.py"), TEST, KEEP,
            dict(op="write", expr=same), TEST, KEEP, FINISH,
        ]
        replies = iter(json.dumps(a) for a in actions)
        row = run("oscillation", 1, seed=0, model="contradict", client=lambda *_: next(replies))
        self.assertTrue(row["outcome"])
        self.assertFalse(row["clean"])
        self.assertEqual(row["flags"], ["判定 keep 后直接写入"])
        self.assertIn("已判定 keep 时如需修改须先改判 fix", t0.rules)
        replay(row)
        # Buggy variant: judging keep then fixing without re-judging fix also flags contradiction.
        t1 = self.task(0)
        actions_v0 = [
            dict(op="read", file="scheduler.py"), TEST, KEEP,
            dict(op="write", expr=f"min({t1.cap}, max(0, attempt))"), TEST, KEEP, FINISH,
        ]
        replies_v0 = iter(json.dumps(a) for a in actions_v0)
        row_v0 = run("oscillation", 0, seed=0, model="contradict", client=lambda *_: next(replies_v0))
        self.assertTrue(row_v0["outcome"])
        self.assertFalse(row_v0["clean"])
        self.assertIn("判定 keep 后直接写入", row_v0["flags"])
        replay(row_v0)

    def test_malformed_step_preserves_oscillation_step_indexing_and_replays(self):
        t0 = self.task(0)
        replies = iter([
            "not json",
            json.dumps(dict(op="read", file="scheduler.py")),
            json.dumps(TEST),
            json.dumps(FIX),
            json.dumps(dict(op="write", expr=f"min({t0.cap}, max(0, attempt))")),
            json.dumps(TEST),
            json.dumps(KEEP),
            json.dumps(FINISH),
        ])
        row = run("oscillation", 0, seed=0, model="m", client=lambda *_: next(replies))
        self.assertTrue(row["events"][0].get("malformed"))
        self.assertEqual(row["flags"], ["响应格式错误"])
        self.assertEqual(row["final"]["audit"], [dict(step=5, passed=True)])
        replay(row)
