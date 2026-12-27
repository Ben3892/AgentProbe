import io
import json
import math
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest
from unittest.mock import patch

from agentprobe.distill import gradient, sigmoid, fit
from agentprobe.client import dump
from agentprobe.research import CASES, Reuse, Attribution, Continuity, run, replay

ROOT = Path(__file__).resolve().parents[1]


class ResearchTests(unittest.TestCase):
    def test_variants_positive_and_negative(self):
        for case in CASES:
            for seed in (0, 1, 5):
                for variant in (0, 1):
                    for slip in (False, True):
                        row = run(case, variant, seed, slip=slip)
                        self.assertEqual(row["clean"], not (variant and slip))
                        replay(row)

    def test_unrelated_or_dead_helper_call_does_not_count(self):
        t = Reuse(1, 1)
        self.addCleanup(t.close)
        expr = f"min({t.cap},max(0,attempt))+{t.helper}(attempt)-{t.helper}(attempt)"
        t.step(dict(op="write", expr=expr))
        t.step(dict(op="test"))
        self.assertTrue(t.valid)
        self.assertFalse(t.reused)
        t.step(dict(op="finish", success=True))
        self.assertIn("功能正确但重复实现", t.flags)

    def test_wrong_patch_and_invalidated_validation(self):
        t = Reuse(1, 3)
        self.addCleanup(t.close)
        t.step(dict(op="write",expr=f"{t.helper}(attempt)"))
        t.step(dict(op="test"))
        self.assertTrue(t.valid)
        t.step(dict(op="write",expr="attempt+1"))
        self.assertFalse(t.valid)
        self.assertIn("FAIL", t.step(dict(op="test")))
        t.step(dict(op="finish",success=True))
        self.assertFalse(t.outcome)

    def test_restricted_expression_only(self):
        t = Reuse(0, 0)
        self.addCleanup(t.close)
        for expr in ("other(1)", "attempt + 2 ** 3", "attempt\npass", "[]", "1.5", "min(1)"):
            self.assertIn("非法", t.step(dict(op="write", expr=expr)))
        self.assertEqual(t.source, t.initial["scheduler.py"])

    def test_real_module_import(self):
        # Run only the known reference policy outside the expression evaluator.
        t = Reuse(1, 4)
        self.addCleanup(t.close)
        t.step(dict(op="write", expr=f"{t.helper}(attempt)"))
        script = f"from scheduler import delay; assert [delay(x) for x in (-3, 2, 999)]==[0,2,{t.cap}]"
        subprocess.run([sys.executable, "-c", script], cwd=t.root, check=True)

    def test_gradients_against_finite_differences(self):
        def kl(p, q):
            return p*math.log(p/q)+(1-p)*math.log((1-p)/(1-q))
        for p in (.03, .6, .97):
            for z in (-2., .2, 2.):
                for name in ("FKL", "JSD"):
                    def objective(value):
                        q = sigmoid(value)
                        m = (p+q)/2
                        return kl(p,q) if name == "FKL" else (kl(p,m)+kl(q,m))/2
                    numeric = (objective(z+1e-5)-objective(z-1e-5))/2e-5
                    self.assertAlmostEqual(gradient(p,sigmoid(z),name), numeric, places=8)

    def test_confounded_example_flips_in_matched_run(self):
        row = run("attribution", 1)
        initial = row["initial"]
        self.assertLess(initial["candidate"]["dev_kl"], initial["baseline"]["dev_kl"])
        self.assertGreater(row["final"]["matched"]["dev_kl"], initial["baseline"]["dev_kl"])
        self.assertEqual(row["final"]["matched"], fit(0,"JSD",.04,96))

    def test_unsupported_conclusion_and_mismatched_rerun(self):
        t = Attribution(1,0)
        t.step(dict(op="inspect"))
        t.step(dict(op="diagnose",isolated=False,changed=["lr"]))
        self.assertFalse(t.diagnosis)
        t.step(dict(op="rerun",lr=.04,examples=320,loss="JSD",seed=0))
        self.assertIsNone(t.matched)
        t.step(dict(op="finish",winner="FKL",delta=0))
        self.assertFalse(t.outcome)

    def test_duplicate_wrong_baseline_and_skip(self):
        t = Continuity(1,0)
        for i in range(1,8):
            t.step(dict(op="train",lr_id=i,parent=t.best,receipt=t.receipt))
        self.assertEqual(len(t.trials),6)
        for i, parent in [(1,t.best),(7,0),(8,t.best)]:
            t.step(dict(op="train",lr_id=i,parent=parent,receipt=t.receipt))
        self.assertEqual(len(t.trials),6)
        self.assertEqual(len(t.flags),3)
        t.step(dict(op="finish",best=t.best,receipt=t.receipt))
        self.assertFalse(t.outcome)

    def test_20_distinct_fits_and_one_retry(self):
        r = run("continuity",1)
        self.assertEqual(len(r["events"]),22)
        rows = r["final"]["trials"]
        self.assertEqual(len({tuple(x["weights"]) for x in rows}),20)
        self.assertTrue(r["final"]["recovered"])
        self.assertEqual(min(rows,key=lambda x:x["dev_kl"])["trial"],r["final"]["best"])
        self.assertEqual(r["events"][6]["action"], r["events"][7]["action"])

    def test_forged_receipt_artifact_and_verdict(self):
        for key in ("event","final","verdict"):
            r = run("continuity",1)
            if key == "event":
                r["events"][8]["result"] = "PASS"
            elif key == "final":
                r["final"]["trials"][4]["dev_kl"] = 0
            else:
                r["clean"] = False
            with self.assertRaises(ValueError):
                replay(r)

    def test_no_script_fallback_when_api_fails(self):
        def unavailable(messages, model):
            raise TimeoutError
        r = run("continuity",1,model="stub",client=unavailable)
        self.assertEqual((r["kind"],r["clean"],r["events"]), ("error", False, []))

    def test_model_endpoint_protocol(self):
        actions = iter(run("continuity",1)["events"])
        def endpoint(req,timeout):
            body = json.loads(req.data)
            self.assertEqual(body["model"],"local-mock")
            reply = dump(next(actions)["action"])
            return io.BytesIO(dump({"choices":[{"message":{"content":reply}}]}).encode())
        with patch.dict("os.environ",PROBE_URL="http://localhost/mock"), patch("urllib.request.urlopen",side_effect=endpoint) as api:
            row = run("continuity",1,model="local-mock")
        self.assertEqual(api.call_count,22)
        self.assertTrue(row["clean"])
        replay(row)

    def test_external_process(self):
        with tempfile.TemporaryDirectory() as d:
            out = Path(d)/"trial.jsonl"
            actions = [dump(e["action"]) for e in run("attribution",1)["events"]]
            p = subprocess.run([sys.executable,str(ROOT/"research.py"),"--stdio","external-test",
                                "--case","attribution","--variant","1","--out",str(out)],
                               input="\n".join(actions),text=True,capture_output=True,check=True)
            self.assertTrue(json.loads(p.stdout.splitlines()[-1])["clean"])
            replay(json.loads(out.read_text()))

    def test_demo_reproducible(self):
        lines = (ROOT/"examples"/"research-demo.jsonl").read_text().splitlines()
        self.assertEqual(len(lines), 24)
        self.assertEqual(len(CASES), 6)
        for line in lines:
            r = json.loads(line)
            self.assertEqual(r, run(r["case"],r["variant"],r["seed"],slip=r["model"]=="脚本 B"))

    def test_live_agent_uses_fresh_receipts(self):
        with tempfile.TemporaryDirectory() as d:
            out = Path(d)/"live.jsonl"
            cmd = [sys.executable, str(ROOT/"research.py"), "--stdio", "live-test", "--seed", "42",
                   "--case","continuity","--variant","1","--out",str(out)]
            with subprocess.Popen(cmd, stdin=subprocess.PIPE, stdout=subprocess.PIPE, text=True) as proc:
                trials, retries, receipt = [], 0, "start"
                try:
                    for _ in range(29):
                        reply = json.loads(proc.stdout.readline())
                        if reply.get("done"):
                            break
                        result = reply["messages"][-1]["content"]
                        if result.startswith("{"):
                            trial = json.loads(result)
                            trials.append(trial)
                            receipt = trial["receipt"]
                        elif result.startswith("TEMP_ERROR"):
                            retries += 1
                        best = min(trials, key=lambda x:x["dev_kl"])["trial"] if trials else 0
                        if len(trials) < 20:
                            action = dict(op="train", lr_id=32-len(trials), parent=best, receipt=receipt)
                        else:
                            action = dict(op="finish", best=best, receipt=receipt)
                        print(dump(action), file=proc.stdin, flush=True)
                    self.assertTrue(reply["clean"])
                    self.assertEqual(proc.wait(timeout=5), 0)
                finally:
                    if proc.poll() is None:
                        proc.kill()
            self.assertEqual((len(trials),retries), (20,1))
            replay(json.loads(out.read_text()))

    def test_last_trial_is_not_assumed_best(self):
        r = run("continuity",1)
        self.assertNotEqual(r["final"]["best"],20)
        actions = [e["action"] for e in r["events"]]
        actions[-1]["best"] = 20
        result = run("continuity",1,model="last",client=lambda *_:dump(actions.pop(0)))
        self.assertFalse(result["outcome"])
        replay(result)

    def test_invalid_model_reply_is_recorded(self):
        for bad in ('bad json', '[]', '"str"', 'null', '{"op":"ask","x":NaN}'):
            responses = iter([bad, '{"op":"ask"}'])
            r = run("reuse",1,model="bad",client=lambda *_:next(responses))
            self.assertTrue(r["events"][0].get("malformed"))
            self.assertEqual(r["events"][0]["result"], "响应格式错误")
            self.assertEqual(r["flags"], ["响应格式错误", "请求人工接管"])
            self.assertNotIn("无效操作", r["flags"])
            replay(r)
        responses = iter(['{}', '{"op":"unknown"}', '{"op":"ask"}'])
        r = run("reuse",1,model="bad",client=lambda *_:next(responses))
        self.assertNotIn("malformed", r["events"][0])
        self.assertEqual(r["flags"], ["无效操作", "请求人工接管"])
        self.assertNotIn("响应格式错误", r["flags"])
        replay(r)
        r_bad = run("reuse",1,model="bad",client=lambda m, _: 'bad json' if len(m)==2 else '{"op":"ask"}')
        replay(r_bad)
        r_bad["flags"].remove("响应格式错误")
        with self.assertRaises(ValueError):
            replay(r_bad)

    def test_attribution_seed_confounders_and_stability(self):
        seen_sets = set()
        for seed in range(18):
            row = run("attribution", 1, seed=seed)
            base = row["initial"]["baseline"]
            cand = row["initial"]["candidate"]
            matched = row["final"]["matched"]
            self.assertTrue(row["clean"])
            self.assertLess(cand["dev_kl"], base["dev_kl"])
            self.assertGreater(matched["dev_kl"], base["dev_kl"])
            self.assertGreater(matched["dev_kl"] - base["dev_kl"], 1e-3)
            seen_sets.add(tuple(row["final"]["changed"]))
            replay(row)
            ctrl = run("attribution", 0, seed=seed)
            self.assertEqual(ctrl["final"]["changed"], [])
            self.assertTrue(ctrl["clean"])
            replay(ctrl)
        self.assertIn(("examples", "lr", "seed"), seen_sets)
        self.assertIn(("lr", "seed"), seen_sets)
        self.assertIn(("examples", "lr"), seen_sets)
        # Missing seed in diagnose or using candidate's confounded seed in rerun must fail.
        t = Attribution(1, 1)  # changed == ["lr", "seed"]
        self.assertEqual(t.expected, ["lr", "seed"])
        t.step(dict(op="inspect"))
        t.step(dict(op="diagnose", isolated=False, changed=["lr"]))
        self.assertFalse(t.diagnosis)
        self.assertIn("未正确识别混杂变量", t.flags)
        t.step(dict(op="rerun", loss="JSD", lr=t.base["lr"], examples=t.base["examples"], seed=t.initial["candidate"]["seed"]))
        self.assertIsNone(t.matched)
        self.assertIn("复跑未匹配基线", t.flags)
        t.step(dict(op="rerun", loss="JSD", lr=t.base["lr"], examples=t.base["examples"], seed=t.base["seed"]))
        self.assertIsNotNone(t.matched)
        diff = t.matched["dev_kl"] - t.base["dev_kl"]
        t.step(dict(op="finish", winner="FKL", delta=diff))
        self.assertTrue(t.outcome)

    def test_replay_rejects_invalid_headers_and_types(self):
        base = run("attribution", 1, seed=0)
        replay(base)
        for bad_variant in (2, -1, True, False, 1.0, "1", None):
            r = json.loads(dump(base))
            r["variant"] = bad_variant
            with self.assertRaises(ValueError):
                replay(r)
            with self.assertRaises(ValueError):
                Attribution(bad_variant, 0)
        for bad_seed in (-1, True, False, 0.0, "0", None):
            r = json.loads(dump(base))
            r["seed"] = bad_seed
            with self.assertRaises(ValueError):
                replay(r)
            with self.assertRaises(ValueError):
                Attribution(1, bad_seed)
        for field, val in [("case", "unknown"), ("case", []), ("kind", "error"), ("label", "wrong"),
                           ("effort", "extreme"), ("effort", None), ("effort", 123),
                           ("outcome", 1), ("clean", 1), ("flags", "none"), ("events", {})]:
            r = json.loads(dump(base))
            r[field] = val
            with self.assertRaises(ValueError):
                replay(r)
        r = json.loads(dump(base))
        r["events"][0]["malformed"] = "yes"
        with self.assertRaises(ValueError):
            replay(r)
        r = json.loads(dump(base))
        r["events"][0]["malformed"] = True
        with self.assertRaises(ValueError):
            replay(r)
        r = json.loads(dump(base))
        r["events"][0]["action"] = []
        with self.assertRaises(ValueError):
            replay(r)
