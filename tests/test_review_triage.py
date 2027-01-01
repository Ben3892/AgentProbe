"""Offline decisions against disposable, synthetic inboxes and catalogs."""
from contextlib import redirect_stderr
from copy import deepcopy
from datetime import date, datetime, timezone
import hashlib
import io
import json
from pathlib import Path
import shutil
import tempfile
import unittest
from unittest.mock import patch

from reviews import audit, triage
from reviews.build import build, prepare
from reviews.collect import collect, confirm_priority
from reviews.intake import candidate, compile_names, digest
from reviews.sources import confirm_hn

WATCH = {"models": {"example": ["Example 4"]}}
PATTERNS = compile_names(WATCH)
POST = dict(body="I tried Example 4 for coding. Great! Private fixture text.",
            day="2024-01-02", author="LocalTest", source="Hacker News",
            url="https://news.ycombinator.com/item?id=7")
DAY = date(2024, 1, 3)
REASON = "已核对原帖，只有排版变化，版本和结论未变"
MANUAL = ("--manual-review", "--reason", REASON)
FIELDS = ("--author", "LocalTest", "--task", "coding", "--summary", "本地转述")
APPROVE = ("--verdict", "positive", *FIELDS)


def inbox(row, check="matched"):
    state = dict(schema=1, day=DAY.isoformat(), rows=[row])
    if check is not None:
        state["checks"] = {row["id"]: check}
    return state


class ReviewTriage(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.root = Path(tmp.name)
        folder = self.root / "reviews"
        folder.mkdir()
        local = patch.object(triage, "ROOT", folder)
        local.start()
        self.addCleanup(local.stop)
        self.catalog = folder / "catalog.json"
        self.ignored = folder / "ignored.json"
        self.snapshot = self.root / "state.json"
        self.row = candidate(POST, PATTERNS)
        self.base = dict(as_of=DAY.isoformat(), models=[
            dict(id="example", name="Example 4", brief="Synthetic", reviews=[])])
        self.reset()

    def reset(self):
        self.catalog.write_text(json.dumps(self.base), encoding="utf8")
        self.ignored.write_bytes(b"[]")

    def files(self):
        return {p.name: p.read_bytes() for p in self.catalog.parent.iterdir()}

    def run_cli(self, state, *args, post_id=None, reject=False):
        raw = state if isinstance(state, bytes) else json.dumps(state).encode()
        self.snapshot.write_bytes(raw)
        before = self.files()
        argv = [str(self.snapshot), post_id or self.row["id"], *args]
        if reject:
            with redirect_stderr(io.StringIO()) as err, self.assertRaises(SystemExit) as exc:
                triage.main(argv)
            self.assertEqual(exc.exception.code, 2, err.getvalue())
            self.assertEqual(before, self.files())
        else:
            triage.main(argv)
        self.assertEqual(self.snapshot.read_bytes(), raw)

    def saved(self):
        return audit.loads(self.catalog.read_bytes())

    def test_six_checks_default_and_manual_paths(self):
        for status in ("matched", "missing", "changed", "mismatch", "unavailable", None):
            with self.subTest(status=status):
                self.reset()
                state = inbox(self.row, status)
                manual = status in ("changed", "unavailable", None)
                self.run_cli(state, *APPROVE, reject=status != "matched")
                self.run_cli(state, *APPROVE, *MANUAL, reject=not manual)
                model = self.saved()["models"][0]
                if status in ("missing", "mismatch"):
                    self.assertEqual(model["reviews"], [])
                    continue
                self.assertEqual(prepare(self.saved())["models"][0]["all"]["n"], 1)
                record = model["reviews"][0]["audit"]
                self.assertEqual(record["check"], status or "unchecked")
                self.assertEqual(record["method"], "manual" if manual else "hn_api+human")
                self.assertEqual(record.get("reason"), REASON if manual else None)
                self.assertEqual(record["decision"], "positive")
                self.assertEqual(record["candidate_id"], self.row["id"])
                self.assertEqual(record["source"], POST["source"])
                self.assertEqual(record["snapshot_day"], state["day"])
                self.assertEqual(record["fingerprint"], self.row["fingerprint"])
                self.assertEqual(record["snapshot_sha256"], hashlib.sha256(self.snapshot.read_bytes()).hexdigest())
                datetime.strptime(record["reviewed_at"], "%Y-%m-%dT%H:%M:%SZ")
                for private in (POST["author"], POST["body"], self.row["account"], str(self.snapshot)):
                    self.assertNotIn(private, json.dumps(record))

    def test_explicit_human_verdict_and_no_force(self):
        matched = inbox(self.row)
        for args in [(), FIELDS, ("--verdict", "positive"), APPROVE + ("--manual-review",),
                     APPROVE + ("--reason", REASON), APPROVE + ("--ignore",),
                     APPROVE + MANUAL, APPROVE + ("--force",), ("--ignore", *FIELDS), ("--ignore", *MANUAL),
                     APPROVE + ("--verdict", "negative"), APPROVE + ("--author", "Other"),
                     ("--verdict", "positive", "--author", "Other", *FIELDS[2:]),
                     (*APPROVE[:-1], ""), (*APPROVE[:-1], "a\nb")]:
            self.run_cli(matched, *args, reject=True)
        for status in ("missing", "mismatch", "changed", "unavailable", None):
            for verdict in ("negative", "mixed", "unverified"):
                self.run_cli(inbox(self.row, status), "--verdict", verdict, *FIELDS, reject=True)
        for extra in [("--manual-review",), ("--reason", REASON)] + [
                ("--manual-review", "--reason", bad) for bad in
                ("", " ", "\u200b", "a\nb", " a", "a\t", "!" * 20, "a" * 241)]:
            self.run_cli(inbox(self.row, "changed"), *APPROVE, *extra, reject=True)
        with self.assertRaises(ValueError):
            triage.accept(self.base, self.row, "LocalTest", "coding", "positive", "No snapshot")

    def test_only_the_selected_candidate_check_applies(self):
        other = candidate(dict(POST, url=POST["url"] + "1"), PATTERNS)
        state = inbox(other)
        state["rows"].append(self.row)
        self.run_cli(state, *APPROVE, reject=True)
        state["checks"][self.row["id"]] = "mismatch"
        self.run_cli(state, *APPROVE, *MANUAL, reject=True)
        state["checks"].clear()
        self.run_cli(state, *APPROVE, *MANUAL)
        self.assertEqual(self.saved()["models"][0]["reviews"][0]["audit"]["check"], "unchecked")

    def test_malformed_snapshot_cannot_use_manual_route(self):
        state = inbox(self.row)
        key = self.row["id"]
        raw = json.dumps(state)
        for invalid in [
                b"{", b"[]", b"\xff", {}, dict(state, schema=True), dict(state, schema=2),
                dict(state, sources={"Hacker News": "matched"}), dict(state, added=False),
                dict(state, cursors={"Hacker News": "2999-11-01"}),
                dict(state, day="2024-01-01"), dict(state, day="2999-01-01"), dict(state, day="20240103"),
                dict(state, rows=[self.row, self.row]), dict(state, rows={key: self.row}),
                dict(state, rows=[None]), dict(state, rows=[]), dict(state, check="matched"),
                raw.replace('"matched"', f'"missing", "{key}": "matched"').encode(),
                raw.replace('"checks":', '"checks": {}, "checks":').encode(),
                raw.replace('"schema": 1', '"schema": NaN').encode(),
                *[dict(state, checks=x) for x in [None, [], True, "matched", {"bad": "matched"},
                                                  {digest("other"): "matched"}]],
                *[inbox(self.row, x) for x in [False, 1, [], {}, "unknown", "matched ", "unchecked"]],
                dict(state, checks={key: None})]:
            with self.subTest(invalid=invalid):
                self.run_cli(invalid, *APPROVE, reject=True)
                self.run_cli(invalid, *APPROVE, *MANUAL, reject=True)
        self.run_cli(state, *APPROVE, post_id=digest("absent"), reject=True)

    def test_identity_flags_and_version_cannot_be_coerced(self):
        for changes in [
                dict(account=digest("other")), dict(id=digest("other")), dict(source="GitHub"),
                dict(day="2024-02-31"), dict(url=POST["url"] + "&id=5"), dict(first_hand=False),
                dict(first_hand=1), dict(service=0), dict(explicit="false"), dict(explicit=False),
                dict(service=True), dict(lane="attribution"), dict(lane="context"),
                dict(models="example"), dict(models=[]), dict(models=["absent"]),
                dict(models=["example", "another"]), dict(models=["example", "example"]),
                dict(fingerprint="bad"), dict(account=None), dict(tasks={}), dict(tags=[1]),
                dict(sentiment="bad"), dict(check="matched")]:
            row = dict(self.row, **changes)
            with self.subTest(changes=changes):
                self.run_cli(inbox(row), *APPROVE, post_id=row["id"], reject=True)
        for url in ("https://news.ycombinator.com.invalid/item?id=7", POST["url"] + "#fragment",
                    "https://www.v2ex.com/t/7", POST["url"] + "７"):
            row = candidate(dict(POST, url=url), PATTERNS)
            self.run_cli(inbox(row), *APPROVE, post_id=row["id"], reject=True)
        for key in self.row:
            row = self.row.copy()
            del row[key]
            self.run_cli(dict(inbox(self.row), rows=[row]), *APPROVE, reject=True)

    def test_v2ex_manual_and_non_voting_outcomes(self):
        row = candidate(dict(POST, source="V2EX", url="https://www.v2ex.com/t/7#reply36"), PATTERNS)
        key = row["id"]
        self.run_cli(inbox(row), *APPROVE, post_id=key, reject=True)
        self.run_cli(inbox(row), *APPROVE, *MANUAL, post_id=key, reject=True)
        self.run_cli(inbox(row, None), *APPROVE, post_id=key, reject=True)
        for verdict in ("mixed", "unverified", "negative"):
            self.reset()
            self.run_cli(inbox(row, None), "--verdict", verdict, *FIELDS, *MANUAL, post_id=key)
            record = self.saved()["models"][0]["reviews"][0]["audit"]
            self.assertEqual((record["source"], record["check"], record["method"]),
                             ("V2EX", "not_applicable", "manual"))
            counts = prepare(self.saved())["models"][0]["all"]
            self.assertEqual(counts["n"], int(verdict == "negative"))

    def test_huggingface_manual_matched_and_merge_paths(self):
        hf_root = candidate(dict(POST, source="Hugging Face",
                                 url="https://huggingface.co/Qwen/Qwen4-35B-A3B/discussions/28"), PATTERNS)
        hf_event = candidate(dict(POST, author="SecondDev", source="Hugging Face",
                                  url="https://huggingface.co/Qwen/Qwen4-35B-A3B/discussions/28#6af5adb94cfd0f25669b57ab"),
                             PATTERNS)
        hf_followup = candidate(dict(POST, source="Hugging Face",
                                     url="https://huggingface.co/Qwen/Qwen4-35B-A3B/discussions/20",
                                     body="I also tested Example 4 on another coding refactor."), PATTERNS)

        # 1) Default unchecked HF snapshot -> check='not_applicable', requires --manual-review + --reason.
        self.run_cli(inbox(hf_root, None), *APPROVE, post_id=hf_root["id"], reject=True)
        self.run_cli(inbox(hf_root, None), *APPROVE, *MANUAL, post_id=hf_root["id"])
        rec_manual = self.saved()["models"][0]["reviews"][0]["audit"]
        self.assertEqual((rec_manual["source"], rec_manual["check"], rec_manual["method"]),
                         ("Hugging Face", "not_applicable", "manual"))

        # 2) Same-author follow-up on Hugging Face merges cleanly into canonical HF review URL.
        state_multi = dict(inbox(hf_followup, None), rows=[hf_followup, hf_event])
        self.run_cli(state_multi, "--merge", "--into", hf_root["url"],
                     "--reason", "同平台同作者多帖反馈归并至主帖", post_id=hf_followup["id"])
        deferred_path = self.catalog.parent / "deferred.json"
        merged = audit.deferred_posts(deferred_path)[hf_followup["id"]]
        self.assertEqual((merged["source"], merged["decision"], merged["merged_into"]),
                         ("Hugging Face", "merge", hf_root["url"]))

        # 3) Official confirm_hf 'matched' check is also supported without manual exception; missing/mismatch rejected.
        state_matched = dict(inbox(hf_event, None), rows=[hf_event], checks={hf_event["id"]: "matched"})
        second_fields = ("--verdict", "mixed", "--author", "SecondDev", "--task", "coding", "--summary", "事件回复转述")
        self.run_cli(state_matched, *second_fields, *MANUAL, post_id=hf_event["id"], reject=True)
        self.run_cli(state_matched, *second_fields, post_id=hf_event["id"])
        rec_matched = self.saved()["models"][0]["reviews"][1]["audit"]
        self.assertEqual((rec_matched["source"], rec_matched["check"], rec_matched["method"]),
                         ("Hugging Face", "matched", "hf_api+human"))
        for bad_check in ("missing", "mismatch"):
            other_ev = candidate(dict(POST, author="ThirdDev", source="Hugging Face",
                                      url="https://huggingface.co/Qwen/Qwen4-35B-A3B/discussions/99"), PATTERNS)
            bad_state = dict(inbox(other_ev, None), rows=[other_ev], checks={other_ev["id"]: bad_check})
            third_fields = ("--verdict", "positive", "--author", "ThirdDev", "--task", "coding", "--summary", "拒绝")
            self.run_cli(bad_state, *third_fields, post_id=other_ev["id"], reject=True)
            self.run_cli(bad_state, *third_fields, *MANUAL, post_id=other_ev["id"], reject=True)
        prepared = prepare(self.saved(), (), audit.deferred_posts(deferred_path))
        self.assertEqual(prepared["models"][0]["coverage"]["platforms"], {"Hugging Face": 2})

    def test_collector_to_catalog_and_back(self):
        def feed(since, stats):
            return iter([POST])
        def fetch(url):
            timestamp = int(datetime(2024, 1, 2, tzinfo=timezone.utc).timestamp())
            return dict(id=7, by=POST["author"], type="comment", time=timestamp, text=POST["body"])
        state = collect(DAY, {}, WATCH, prepare(self.base), [], {"offline": feed})
        state["checks"] = confirm_priority(state["rows"], lambda r: confirm_hn(r, fetch))
        self.run_cli(state, *APPROVE)
        self.run_cli(state, *APPROVE, reject=True)
        self.run_cli(state, "--ignore", reject=True)
        other = candidate(dict(POST, author="localtest", url=POST["url"] + "9"), PATTERNS)
        self.run_cli(inbox(other), *APPROVE, post_id=other["id"], reject=True)
        result = collect(DAY, state, WATCH, prepare(self.saved()), [], {"offline": feed})
        self.assertEqual(result["rows"], [])

    def test_ignore_retains_old_ids_and_blocks_later_acceptance(self):
        previous = digest("legacy")
        self.ignored.write_text(json.dumps([previous]), encoding="utf8")
        self.run_cli(inbox(self.row, "missing"), "--ignore")
        records = audit.ignored_posts(self.ignored)
        self.assertIsNone(records[previous])
        self.assertEqual(records[self.row["id"]]["decision"], "ignore")
        self.assertEqual(records[self.row["id"]]["check"], "missing")
        self.assertNotIn(POST["author"], self.ignored.read_text())
        self.assertEqual(self.saved(), self.base)
        before = self.files()
        self.run_cli(inbox(self.row), "--ignore")
        self.assertEqual(before, self.files())
        self.run_cli(inbox(self.row), *APPROVE, reject=True)
        state = collect(DAY, inbox(self.row), WATCH, prepare(self.base), records, {})
        self.assertEqual(state["rows"], [])

    def test_github_engineering_lead_can_only_be_ignored(self):
        row = candidate(dict(POST, source="GitHub", url="https://github.com/test/repo/issues/7#issuecomment-2"),
                        PATTERNS)
        state = inbox(row, None)
        self.run_cli(state, *APPROVE, *MANUAL, post_id=row["id"], reject=True)
        self.run_cli(state, "--ignore", post_id=row["id"])
        self.assertIn(row["id"], audit.ignored_posts(self.ignored))
        self.assertEqual(self.saved(), self.base)

    def test_invalid_persisted_state_is_never_repaired_by_approval(self):
        for invalid in [dict(self.base, as_of=""), dict(self.base, models=self.base["models"] * 2),
                        dict(self.base, models=[dict(self.base["models"][0], reviews={})])]:
            self.catalog.write_text(json.dumps(invalid), encoding="utf8")
            self.run_cli(inbox(self.row), *APPROVE, reject=True)
        self.reset()
        for invalid in [None, [True], ["bogus"], [self.row["id"]] * 2, {digest("other"): {}}]:
            self.ignored.write_text(json.dumps(invalid), encoding="utf8")
            self.run_cli(inbox(self.row), *APPROVE, reject=True)
            self.run_cli(inbox(self.row), "--ignore", reject=True)

    def test_write_failure_leaves_no_partial_decision(self):
        with patch.object(Path, "replace", side_effect=OSError("simulated failure")):
            self.run_cli(inbox(self.row), *APPROVE, reject=True)
            self.run_cli(inbox(self.row), "--ignore", reject=True)

    def test_build_excludes_notes_and_rejects_conflicts_before_writing(self):
        self.run_cli(inbox(self.row, "changed"), *APPROVE, *MANUAL)
        (self.root / "web").mkdir()
        for path in ("README.md", "web/reviews.template.html"):
            shutil.copy(Path(__file__).resolve().parents[1] / path, self.root / path)
        build(self.root)
        paths = [self.root / name for name in ("README.md", "reviews/README.md", "web/reviews.html")]
        pages = [p.read_text(encoding="utf8") for p in paths]
        self.assertIn("1 条记录", pages[0])
        self.assertIn("本地转述", pages[1])
        self.assertIn('"n":1', pages[2])
        for value in (REASON, self.row["fingerprint"], self.row["id"], "decision_sha256"):
            self.assertNotIn(value, "".join(pages))
        original = self.saved()
        for field, value in [("verdict", "negative"), ("summary", "编辑"), ("author", "Someone"),
                             ("url", POST["url"] + "9"), ("audit", None),
                             ("audit.check", "matched"), ("audit.method", "hn_api+human"),
                             ("audit.decision", "negative"), ("audit.candidate_id", digest("other")),
                             ("audit.source", "V2EX"), ("audit.fingerprint", digest("edited")),
                             ("audit.reason", "  "), ("audit.reviewed_at", "yesterday"),
                             ("audit.snapshot_sha256", "0" * 64), ("audit.body", "not allowed")]:
            data = deepcopy(original)
            review = data["models"][0]["reviews"][0]
            owner = review["audit"] if "." in field else review
            owner[field.split(".")[-1]] = value
            self.catalog.write_text(json.dumps(data), encoding="utf8")
            with self.subTest(field=field), self.assertRaises(ValueError):
                build(self.root)
        self.catalog.write_text(json.dumps(original), encoding="utf8")
        self.ignored.write_text(json.dumps([self.row["id"]]), encoding="utf8")
        with self.assertRaises(ValueError):
            build(self.root)
        self.assertEqual([p.read_text(encoding="utf8") for p in paths], pages)

    def test_defer_merge_ignore_reason_and_context_verified(self):
        # 1. Defer requires reason, rejects manual-review/review fields, and is idempotent.
        self.run_cli(inbox(self.row), "--defer", reject=True)
        self.run_cli(inbox(self.row), "--defer", *MANUAL, reject=True)
        self.run_cli(inbox(self.row), "--defer", "--reason", "待补充结果", *FIELDS, reject=True)
        self.run_cli(inbox(self.row), "--defer", "--reason", "等待作者补充任务结果")
        deferred_path = self.catalog.parent / "deferred.json"
        records = audit.deferred_posts(deferred_path)
        self.assertEqual(records[self.row["id"]]["decision"], "defer")
        self.assertEqual(records[self.row["id"]]["method"], "defer")
        before = self.files()
        self.run_cli(inbox(self.row), "--defer", "--reason", "等待作者补充任务结果")
        self.assertEqual(before, self.files())

        # 2. Approving a deferred post removes it from deferred.json cleanly and binds optional quote.
        self.run_cli(inbox(self.row), *APPROVE, "--quote", "I tried Example 4 for coding.")
        self.assertEqual(audit.deferred_posts(deferred_path), {})
        review = self.saved()["models"][0]["reviews"][0]
        self.assertEqual(review["quote"], "I tried Example 4 for coding.")
        # Re-running approval on the same snapshot fails closed without writing duplicates.
        self.run_cli(inbox(self.row), *APPROVE, reject=True)
        self.run_cli(inbox(self.row), "--defer", "--reason", "已入库不可暂缓", reject=True)

        # 3. Same-author follow-up can be merged into canonical URL; wrong author/url rejected.
        followup = candidate(dict(POST, url="https://news.ycombinator.com/item?id=8",
                                  body="Follow-up on Example 4 coding: still solid!"), PATTERNS)
        other_author = candidate(dict(POST, author="OtherUser", url="https://news.ycombinator.com/item?id=9"), PATTERNS)
        state = dict(inbox(followup, None), rows=[followup, other_author])
        self.run_cli(state, "--merge", "--reason", "合并追评", post_id=followup["id"], reject=True)
        self.run_cli(state, "--merge", "--into", "https://news.ycombinator.com/item?id=999",
                     "--reason", "合并追评", post_id=followup["id"], reject=True)
        self.run_cli(state, "--merge", "--into", POST["url"], "--reason", "不同作者不可合并",
                     post_id=other_author["id"], reject=True)
        self.run_cli(state, "--merge", "--into", POST["url"], "--reason", "同作者追评已合并至主条",
                     post_id=followup["id"])
        before = self.files()
        self.run_cli(state, "--merge", "--into", POST["url"], "--reason", "同作者追评已合并至主条",
                     post_id=followup["id"])
        self.assertEqual(before, self.files())
        merged = audit.deferred_posts(deferred_path)[followup["id"]]
        self.assertEqual((merged["decision"], merged["merged_into"]), ("merge", POST["url"]))
        # Already merged post cannot be approved separately.
        self.run_cli(state, *APPROVE, *MANUAL, post_id=followup["id"], reject=True)

        # 4. Build validates deferred/merge integrity and rejects dangling merge targets.
        (self.root / "web").mkdir(exist_ok=True)
        for path in ("README.md", "web/reviews.template.html"):
            shutil.copy(Path(__file__).resolve().parents[1] / path, self.root / path)
        build(self.root)
        bad_deferred = deepcopy(audit.deferred_posts(deferred_path))
        bad_deferred[followup["id"]]["merged_into"] = "https://news.ycombinator.com/item?id=404"
        bad_deferred[followup["id"]]["decision_sha256"] = audit.checksum(bad_deferred[followup["id"]])
        deferred_path.write_text(json.dumps(bad_deferred), encoding="utf8")
        with self.assertRaises(ValueError):
            build(self.root)
        deferred_path.unlink()

        # 5. Ignore accepts optional public reason (still rejects --manual-review) and clears defer.
        self.run_cli(state, "--defer", "--reason", "暂缓待核", post_id=other_author["id"])
        self.run_cli(state, "--ignore", "--reason", "非任务体验", post_id=other_author["id"])
        self.assertEqual(audit.ignored_posts(self.ignored)[other_author["id"]]["reason"], "非任务体验")
        self.assertNotIn(other_author["id"], audit.deferred_posts(deferred_path))

        # 6. Context-verified attribution approval requires explicit flags and single inherited model.
        ctx_post = dict(POST, author="CtxAuthor", url="https://news.ycombinator.com/item?id=10",
                        context="Example 4 launch thread", body="I used it for coding today and it worked great.")
        ctx_row = candidate(ctx_post, PATTERNS)
        self.assertEqual((ctx_row["lane"], ctx_row["explicit"]), ("attribution", False))
        ctx_state = inbox(ctx_row, None)
        ctx_fields = ("--verdict", "positive", "--author", "CtxAuthor", "--task", "coding", "--summary", "父帖核验转述")
        self.run_cli(ctx_state, *ctx_fields, *MANUAL, post_id=ctx_row["id"], reject=True)
        self.run_cli(ctx_state, *ctx_fields, "--context-verified", "--reason", "父帖单版本", post_id=ctx_row["id"], reject=True)
        self.run_cli(ctx_state, *ctx_fields, *MANUAL, "--context-verified", post_id=ctx_row["id"])
        saved_ctx = self.saved()["models"][0]["reviews"][-1]["audit"]
        self.assertEqual(saved_ctx["method"], "manual+context")
        # Context-verified is rejected on explicit experience rows.
        explicit_new = candidate(dict(POST, author="NewExp", url="https://news.ycombinator.com/item?id=11"), PATTERNS)
        self.run_cli(inbox(explicit_new, None), "--verdict", "positive", "--author", "NewExp",
                     "--task", "coding", "--summary", "转述", *MANUAL, "--context-verified",
                     post_id=explicit_new["id"], reject=True)
        build(self.root)
