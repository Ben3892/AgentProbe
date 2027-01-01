"""Offline deterministic tests for full-funnel accounting, context checks, and priority ranking."""
from datetime import datetime, timezone
import json
from pathlib import Path
import tempfile
import unittest

from reviews import audit, funnel, intake

WATCH = {
    "repositories": ["openai/codex"],
    "discussion_repositories": ["openai/codex"],
    "v2ex_nodes": ["openai"],
    "models": {
        "alpha-1": ["Alpha 1", "Alpha-1"],
        "beta-2": ["Beta 2", "Beta-2"],
    },
}
PATTERNS = intake.compile_names(WATCH)


def make_catalog():
    return {
        "as_of": "2026-12-31",
        "models": [
            {
                "id": "alpha-1",
                "name": "Alpha 1",
                "brief": "Alpha test model",
                "reviews": [
                    dict(date="2026-12-28", author=f"zh{i}", verdict="positive", task="代码重构",
                         url=f"https://linux.do/t/topic/{100 + i}/1", summary="中文实测")
                    for i in range(25)
                ] + [
                    dict(date="2026-12-29", author="en1", verdict="mixed", task="Agent 工作流",
                         url="https://www.reddit.com/r/ai/comments/abc/alpha/", summary="英文转述"),
                ],
            },
            {
                "id": "beta-2",
                "name": "Beta 2",
                "brief": "Beta test model",
                "reviews": [
                    dict(date="2026-10-15", author="old1", verdict="negative", task="科研推理",
                         url="https://linux.do/t/topic/200/1", summary="早期记录"),
                ],
            },
        ],
    }


def make_post(url, author, body, *, source="Hacker News", day="2026-12-30", context=""):
    return dict(source=source, url=url, author=author, body=body, day=day, context=context)


class FunnelTests(unittest.TestCase):
    def _build_state(self):
        posts = [
            # Alpha-1 priority experience (explicit, task, positive)
            make_post("https://news.ycombinator.com/item?id=1", "hn_a1",
                      "I used Alpha 1 for coding and it worked great."),
            # Alpha-1 same-author follow-up (grouped in same experience bucket)
            make_post("https://news.ycombinator.com/item?id=2", "hn_a1",
                      "I ran another coding task with Alpha 1, still great."),
            # Alpha-1 non-priority experience (no task, unknown sentiment)
            make_post("https://news.ycombinator.com/item?id=3", "hn_a2",
                      "I switched to Alpha 1 yesterday for everyday notes."),
            # Alpha-1 parent-only attribution (explicit=False)
            make_post("https://news.ycombinator.com/item?id=4", "hn_a3",
                      "I tried it for coding and liked the output.", context="Alpha 1 release"),
            # Beta-2 priority experience (explicit, task, negative)
            make_post("https://news.ycombinator.com/item?id=5", "hn_b1",
                      "I tried Beta 2 for agent tool calls and it failed badly."),
            # Multi-model comparison (attribution)
            make_post("https://news.ycombinator.com/item?id=6", "hn_m1",
                      "I tested Alpha 1 and Beta 2 on coding tasks."),
            # Service lane
            make_post("https://news.ycombinator.com/item?id=7", "hn_s1",
                      "Alpha 1 quota and rate limit hit immediately for me."),
            # Context lane (news/non-first-hand)
            make_post("https://news.ycombinator.com/item?id=8", "hn_c1",
                      "Beta 2 was announced today with new benchmarks."),
            # GitHub engineering lead
            make_post("https://github.com/openai/codex/issues/42", "gh_u1",
                      "I ran Alpha 1 in CLI and hit a crash on bug fix.", source="GitHub"),
        ]
        rows = [intake.candidate(p, PATTERNS) for p in posts]
        assert all(rows)
        return dict(
            schema=1,
            day="2027-01-01",
            sources={
                "Hacker News": dict(since="2026-12-01", queries=4, scanned=40, matched=8, capped=2, errors=[], status="ok"),
                "GitHub Issues": dict(since="2026-12-01", queries=2, scanned=12, matched=1, capped=3, errors=[], status="ok"),
                "V2EX": dict(since="2026-12-01", queries=0, scanned=0, matched=0, capped=0, errors=[], status="skipped"),
            },
            cursors={"Hacker News": "2027-01-01", "GitHub Issues": "2027-01-01"},
            added=len(rows),
            duplicates=1,
            excluded=0,
            rows=rows,
            checks={rows[0]["id"]: "matched"},
        )

    def test_five_dimension_funnel_consistency_and_priority_queue(self):
        cat = make_catalog()
        state = self._build_state()
        row_defer = state["rows"][2]
        deferred_rec = dict(
            candidate_id=row_defer["id"], source="Hacker News",
            snapshot_sha256="a" * 64, snapshot_day="2027-01-01",
            reviewed_at="2027-01-01T10:00:00Z", fingerprint=row_defer["fingerprint"],
            check="unchecked", method="defer", decision="defer", reason="暂缺具体任务场景",
        )
        deferred_rec["decision_sha256"] = audit.checksum(deferred_rec)
        deferred = {row_defer["id"]: deferred_rec}

        report = funnel.analyze(cat, state, ignored={}, deferred=deferred, probes=[{"post": "x"}], watch=WATCH)
        s = report["summary"]

        # Exact row conservation across inbox.
        self.assertEqual(s["inbox_rows"], 9)
        self.assertEqual(s["inbox_explicit_single"] + s["inbox_inherited_or_ambiguous"], s["inbox_rows"])
        self.assertEqual(s["inbox_experience_groups"], 3)  # hn_a1(2 rows), hn_a2(deferred), hn_b1
        self.assertEqual(s["inbox_priority54_groups"], 2)  # hn_a1, hn_b1
        self.assertEqual(s["pending_experience_groups"], 2)  # hn_a2 is deferred
        self.assertEqual(s["deferred_count"], 1)
        self.assertEqual(s["catalog_reviews"], 27)
        self.assertEqual(s["counted_votes"], 26)
        self.assertEqual(s["models_reaching_min_votes"], 0)

        # Platform, language, and date totals match global totals.
        self.assertEqual(sum(v["cataloged"] for v in report["by_platform"].values()), s["catalog_reviews"])
        self.assertEqual(sum(v["counted_votes"] for v in report["by_platform"].values()), s["counted_votes"])
        self.assertEqual(sum(v["inbox_rows"] for v in report["by_platform"].values()), s["inbox_rows"])
        self.assertEqual(sum(v["cataloged"] for v in report["by_language"].values()), s["catalog_reviews"])
        self.assertEqual(sum(v["inbox_rows"] for v in report["by_language"].values()), s["inbox_rows"])
        self.assertEqual(sum(v["cataloged"] for v in report["by_date"]["windows"].values()), s["catalog_reviews"])
        self.assertEqual(sum(v["inbox_rows"] for v in report["by_date"]["windows"].values()), s["inbox_rows"])
        self.assertEqual(report["by_language"]["zh"]["cataloged"], 26)
        self.assertEqual(report["by_language"]["en"]["cataloged"], 1)
        self.assertGreater(report["by_task"]["coding"]["cataloged"], 0)

        # Exclusions breakdown is consistent.
        exc = report["exclusions"]
        self.assertEqual(exc["no_explicit_version"], 1)
        self.assertEqual(exc["multi_model_or_comparison"], 1)
        self.assertEqual(exc["news_or_non_first_hand"], 1)
        self.assertEqual(exc["service_or_quota"], 1)
        self.assertEqual(exc["engineering_only"], 1)
        self.assertEqual(exc["duplicate_author_or_text"], 2)  # 1 extra in group + 1 state.duplicates
        self.assertEqual(exc["deferred_pending_context"], 1)
        self.assertEqual(exc["non_voting_catalog"], 1)

        # Unobservables surface real snapshot evidence.
        unobs_ids = {u["id"] for u in report["unobservables"]}
        self.assertIn("search_api_truncation", unobs_ids)
        self.assertIn("skipped_and_restricted_platforms", unobs_ids)
        self.assertIn("historical_window_cutoff", unobs_ids)
        cutoff = next(u for u in report["unobservables"] if u["id"] == "historical_window_cutoff")
        self.assertIn("beta-2", cutoff["evidence"])

        # Priority queue ranks both models cleanly with explicit rationales and scores.
        self.assertEqual([item["rank"] for item in report["priority_queue"]], [1, 2])
        self.assertGreaterEqual(report["priority_queue"][0]["priority_score"],
                                report["priority_queue"][1]["priority_score"])
        # Severe single-source undercoverage (beta-2, 1 vote, 1 platform) vs crossing-threshold alpha-1.
        self.assertEqual({item["id"] for item in report["priority_queue"]}, {"alpha-1", "beta-2"})
        for item in report["priority_queue"]:
            self.assertTrue(item["rationale"])
            self.assertTrue(item["recommended_action"])

        # Markdown renders cleanly without error.
        md = funnel.render_markdown(report)
        self.assertIn("分模型版本全漏斗", md)
        self.assertIn("显式标注的不可观测环节", md)
        self.assertIn("Alpha 1", md)

    def test_compare_reports_and_cli_offline(self):
        cat_before = make_catalog()
        cat_after = make_catalog()
        for i in range(5):
            cat_after["models"][0]["reviews"].append(dict(
                date="2026-12-30", author=f"hn_new_{i}", verdict="positive", task="代码调试",
                url=f"https://news.ycombinator.com/item?id={500 + i}", summary="新增 HN 评论",
            ))
        state = self._build_state()
        before = funnel.analyze(cat_before, state, watch=WATCH)
        after = funnel.analyze(cat_after, state, watch=WATCH)
        diff = funnel.compare_reports(before, after)
        self.assertEqual((diff["delta_reviews"], diff["delta_votes"], diff["delta_models_reaching_min"]), (5, 5, 1))

        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            cat_path = root / "catalog.json"
            snap_path = root / "state.json"
            out_json = root / "funnel.json"
            out_md = root / "funnel.md"
            cat_path.write_text(json.dumps(cat_before), encoding="utf8")
            snap_path.write_text(json.dumps(state), encoding="utf8")
            funnel.main([
                "--snapshot", str(snap_path), "--catalog", str(cat_path),
                "--ignored", str(root / "missing_ignored.json"),
                "--deferred", str(root / "missing_deferred.json"),
                "--watchlist", str(root / "missing_watch.json"),
                "--out-json", str(out_json), "--out-md", str(out_md),
            ])
            loaded = json.loads(out_json.read_text(encoding="utf8"))
            self.assertEqual(loaded["summary"]["inbox_rows"], 9)
            self.assertIn("AgentProbe 评论全漏斗核算", out_md.read_text(encoding="utf8"))

            out_no_snap = root / "funnel_no_snap.json"
            funnel.main([
                "--catalog", str(cat_path),
                "--ignored", str(root / "missing_ignored.json"),
                "--deferred", str(root / "missing_deferred.json"),
                "--watchlist", str(root / "missing_watch.json"),
                "--out-json", str(out_no_snap),
            ])
            loaded_no_snap = json.loads(out_no_snap.read_text(encoding="utf8"))
            self.assertEqual(loaded_no_snap["summary"]["catalog_reviews"], 27)

    def test_conservative_parent_context_attribution(self):
        # Explicit single model with clean parent
        res = intake.assess_context_attribution("I used Alpha 1 for coding.", [], "Show HN", PATTERNS)
        self.assertEqual((res["status"], res["can_attribute"], res["target"]), ("explicit_single", True, "alpha-1"))

        # Inherited single model from story title with zero rival/other models
        res = intake.assess_context_attribution("Worked well on my Rust repo.", ["Nice release!"], "Alpha 1", PATTERNS)
        self.assertEqual((res["status"], res["can_attribute"], res["target"]), ("context_single", True, "alpha-1"))

        # Blocked when parent chain introduces a second tracked model
        res = intake.assess_context_attribution("Worked well on my Rust repo.", ["Beta 2 is slower."], "Alpha 1", PATTERNS)
        self.assertEqual((res["status"], res["can_attribute"], res["target"]), ("ambiguous_multi_model", False, None))

        # Blocked when rival unwatchlisted model appears in parent chain
        res = intake.assess_context_attribution("Worked well on my Rust repo.", ["Mistral was faster."], "Alpha 1", PATTERNS)
        self.assertEqual((res["status"], res["can_attribute"], res["target"]), ("ambiguous_rival_in_context", False, None))

        # Blocked when comment body compares with rival model
        res = intake.assess_context_attribution("Alpha 1 beat Opus 5.6 on my task.", [], "Discussion", PATTERNS)
        self.assertEqual((res["status"], res["can_attribute"]), ("explicit_with_comparison", False))

        # Blocked when two tracked models are mixed in body
        res = intake.assess_context_attribution("Alpha 1 and Beta 2 both failed.", [], "Discussion", PATTERNS)
        self.assertEqual((res["status"], res["can_attribute"], res["target"]), ("ambiguous_multi_model", False, None))

    def test_offline_hn_and_github_context_fetchers(self):
        ts = int(datetime(2026, 12, 30, 12, 0, tzinfo=timezone.utc).timestamp())
        items = {
            "100": dict(id=100, type="story", by="op", time=ts, title="Alpha 1 launch", text="Release notes"),
            "101": dict(id=101, type="comment", by="p1", time=ts, parent=100, text="How is coding?"),
            "102": dict(id=102, type="comment", by="dev1", time=ts, parent=101, text="I tried it on Python, works well!"),
            "103": dict(id=103, type="comment", by="dev2", time=ts, parent=101, deleted=True),
        }

        def fake_hn(url):
            item_id = url.rsplit("/", 1)[-1].removesuffix(".json")
            return items.get(item_id)

        post = make_post("https://news.ycombinator.com/item?id=102", "dev1", items["102"]["text"], context="Alpha 1 launch")
        row = intake.candidate(post, PATTERNS)
        ctx = funnel.fetch_hn_context(post["url"], row=row, patterns=PATTERNS, fetch=fake_hn)
        self.assertEqual((ctx["status"], ctx["check"], ctx["story_id"]), ("ok", "matched", 100))
        self.assertEqual(len(ctx["parents"]), 1)
        self.assertEqual(ctx["attribution"]["status"], "context_single")
        self.assertTrue(ctx["attribution"]["can_attribute"])

        missing = funnel.fetch_hn_context("https://news.ycombinator.com/item?id=103", patterns=PATTERNS, fetch=fake_hn)
        self.assertEqual((missing["status"], missing["check"]), ("missing", "missing"))

        changed_row = dict(row, fingerprint=intake.digest("different"))
        changed = funnel.fetch_hn_context(post["url"], row=changed_row, patterns=PATTERNS, fetch=fake_hn)
        self.assertEqual(changed["check"], "changed")

        mismatch_row = dict(row, day="2026-12-29")
        mismatch = funnel.fetch_hn_context(post["url"], row=mismatch_row, patterns=PATTERNS, fetch=fake_hn)
        self.assertEqual(mismatch["check"], "mismatch")

        def fake_gh(url, token=None):
            if "comments/99" in url:
                return dict(id=99, user=dict(login="bob"), created_at="2026-12-30T01:00:00Z", body="Confirmed on Alpha 1.")
            return dict(number=42, user=dict(login="alice"), created_at="2026-12-29T01:00:00Z",
                        title="Alpha 1 issue", body="Details")

        gh_ctx = funnel.fetch_github_context(
            "https://github.com/openai/codex/issues/42#issuecomment-99",
            patterns=PATTERNS, fetch=fake_gh,
        )
        self.assertEqual((gh_ctx["repo"], gh_ctx["issue_number"], gh_ctx["comment_id"], gh_ctx["author"]),
                         ("openai/codex", 42, 99, "bob"))
        self.assertEqual(gh_ctx["attribution"]["status"], "explicit_single")

    def test_stratified_sample_round_robin_and_deterministic(self):
        state = self._build_state()
        groups = intake.group(state["rows"])
        exp = [b for b in groups if b[0]["lane"] == "experience"]
        s1 = funnel.stratified_sample(exp, per_stratum=1)
        s2 = funnel.stratified_sample(exp, per_stratum=1)
        self.assertEqual([x["bucket"][0]["id"] for x in s1], [x["bucket"][0]["id"] for x in s2])
        self.assertEqual(len(s1), 3)
        excluded = funnel.stratified_sample(exp, exclude_ids=[exp[0][0]["id"]], per_stratum=2)
        self.assertEqual(len(excluded), 2)


if __name__ == "__main__":
    unittest.main()
