from datetime import date
import json
import os
import unittest
from unittest.mock import patch

from reviews import huggingface, sources, v2ex
from reviews.build import prepare, source
from reviews.collect import ROOT, collect, confirm_priority, feeds, read, report
from reviews.intake import candidate, compile_names, group, mentions
from reviews.triage import accept


WATCH = json.loads(read(ROOT / "watchlist.json"))
PATTERNS = compile_names(WATCH)
RAW = json.loads(read(ROOT / "catalog.json"))
CATALOG = prepare(RAW)
DAY = date(2026, 12, 28)
URL = "https://news.ycombinator.com/item?id=7"


def post(**changes):
    return dict(dict(body="I tried Kimi K3.2 Flash for coding. Great but it keeps reading the file.",
                     url=URL, author="LocalTest", source="Hacker News", day="2026-12-26"), **changes)


def run(posts, previous=None, ignored=(), catalog=CATALOG, **extra):
    def fetch(since, stats):
        stats["queries"] += 1
        return iter(posts)
    return collect(DAY, previous or {}, WATCH, catalog, ignored, {"test": fetch, **extra})


class Collection(unittest.TestCase):
    def test_aliases(self):
        self.assertEqual(set(PATTERNS), {m["id"] for m in RAW["models"]})
        for model in RAW["models"]:
            for name in [model["name"], *WATCH["models"][model["id"]]]:
                self.assertEqual(mentions(name, PATTERNS), [model["id"]])
        for text in ("K3.2", "DeepSeek V4.1 Flash", "Step 5: build", "GLM-5.4.1",
                     "GPT 6.2", "Grok 4.80", "GLM-5.4-Flash", "MiniMax M4 Preview"):
            self.assertEqual(mentions(text, PATTERNS), [])

    def test_alias_queries_and_comparisons(self):
        for name in ("DS 4.1 F 1214", "Qwen 4 35B A3B", "Gemini 4.0 Neon", "GPT6.3 Astra", "Kimi 3.2 Flash"):
            self.assertIn(name, list(sources.search_terms(WATCH, normalized=True)))
        for name in ("Gemini 4", "Qwen4", "Kimi 3.2", "DS 4.1 F 1017", "Astra 6.30"):
            self.assertEqual(mentions(name, PATTERNS), [])
        comparison = post(body="I tried Opus 5.6 on coding, it failed. Astra 6.3 solved it.")
        self.assertEqual(candidate(comparison, PATTERNS)["lane"], "attribution")

    def test_alias_revision_backfills_once_and_retries(self):
        def feed(since, stats):
            return []
        def broken(since, stats):
            raise TimeoutError()
        def get(previous, f):
            return collect(DAY, previous, WATCH, CATALOG, (), {"Hacker News": f})
        state = get(dict(schema=1, cursors={"Hacker News": DAY.isoformat()}), broken)
        state = get(state, feed)
        self.assertEqual(state["sources"]["Hacker News"]["since"], "2026-11-29")
        state = get(state, feed)
        self.assertEqual(state["sources"]["Hacker News"]["since"], "2026-12-26")
        self.assertIn("Reddit 回复", report(state, CATALOG, "")[0])

    def test_boundaries(self):
        for change in [dict(bot=True), dict(author="x[bot]"), dict(author=""),
                       dict(body="> Kimi K3.2 Flash is great\nNothing to add"),
                       dict(body="I saw this <blockquote>GLM-5.3 was great</blockquote> elsewhere"),
                       dict(body="I saw this\n~~~\nI recommend GLM-5.3\n~~~\nNothing to add"),
                       dict(body="Kimi K3.2 Flash 邀请码注册即可")]:
            self.assertIsNone(candidate(post(**change), PATTERNS))
        for lane, change in [("experience", {}), ("engineering", dict(source="GitHub")),
                             ("service", dict(body="My Kimi K3.2 Flash quota is gone")),
                             ("attribution", dict(context="Comparing MiniMax M4")),
                             ("attribution", dict(body="I tried both GLM-5.3 and GLM-5.4")),
                             ("attribution", dict(context="K3.2 Flash", body="I got good results.")),
                             ("context", dict(body="GLM-5.4 was released today"))]:
            self.assertEqual(candidate(post(**change), PATTERNS)["lane"], lane)
        row = candidate(post(body="我用过 Kimi K3.2 Flash，不推荐"), PATTERNS)
        self.assertEqual(row["sentiment"], "negative")

    def test_incremental_edits_outage_and_privacy(self):
        a = run([post(), post(url=URL+"1"), post(url=URL+"2", body="I use K3.2 Flash for code review")])
        self.assertEqual((a["added"], a["duplicates"], len(group(a["rows"]))), (2, 1, 1))
        b = run([post()], a, optional=None)
        self.assertEqual((b["added"], b["rows"]), (0, a["rows"]))
        self.assertEqual(b["sources"]["test"]["since"], "2026-12-26")
        self.assertEqual(b["sources"]["optional"]["status"], "skipped")

        def broken(since, stats):
            raise TimeoutError("PRIVATE")
        c = run([post(body="edited without a version")], b, broken=broken)
        self.assertEqual(len(c["rows"]), 1)
        self.assertNotIn("broken", c["cursors"])
        self.assertEqual(c["sources"]["broken"]["status"], "failed")
        self.assertFalse(run([], c, [c["rows"][0]["id"]])["rows"])
        inbox, weekly, probes, _ = report(a, CATALOG, "")
        self.assertEqual(probes[0]["tags"], ["oscillation"])
        self.assertIn("近 30 天", weekly)
        self.assertIn(URL, inbox)
        for token in ("PRIVATE", "LocalTest", "keeps reading"):
            self.assertNotIn(token, json.dumps([c, a, inbox, weekly, probes]))

    def test_crosscheck_before_reading_priority_candidates(self):
        a = run([post()])
        row = a["rows"][0]
        original = dict(id=7, type="comment", by="LocalTest", time=1798243200, text=post()["body"])
        for change, expected in [({}, "matched"), (dict(dead=True), "missing"), (dict(by="other"), "mismatch"),
                                 (dict(text="edited"), "changed"), (dict(id=8), "mismatch")]:
            result = sources.confirm_hn(row, lambda _: dict(original, **change))
            self.assertEqual(result, expected)
        a["checks"] = confirm_priority([row], lambda _: "matched")
        self.assertEqual(a["checks"], {row["id"]: "matched"})
        inbox = report(a, CATALOG, "")[0]
        self.assertLess(inbox.index("## 优先审核"), inbox.index("## 第一人称体验"))
        unknown = dict(row, sentiment="unknown")
        self.assertEqual(confirm_priority([unknown], lambda _: "matched"), {})

        def offline(_):
            raise TimeoutError("no network")
        many = [dict(row, id=str(i), account=str(i)) for i in range(60)]
        self.assertEqual(len(confirm_priority(many, offline)), 3)
        self.assertEqual(len(confirm_priority(many, lambda _: "matched")), 50)

    def test_approval_requires_human_and_unique_account(self):
        r = run([post()])["rows"][0]
        def apply(raw, row):
            return accept(raw, row, "LocalTest", "coding", "mixed", "Reviewed locally")
        updated = apply(RAW, r)
        self.assertFalse(run([post()], catalog=prepare(updated))["rows"])
        self.assertEqual(CATALOG["models"][0]["all"]["n"], prepare(updated)["models"][0]["all"]["n"])
        with self.assertRaises(ValueError):
            apply(updated, r)
        for invalid in (dict(lane="attribution"), dict(service=True), dict(account="other"),
                        dict(source="GitHub"), dict(url=URL + "&unsafe=1")):
            with self.assertRaises(ValueError):
                apply(RAW, dict(r, **invalid))
        self.assertEqual(source("https://www.v2ex.com/t/11#reply9"), "V2EX")
        with self.assertRaises(ValueError):
            source("https://news.ycombinator.com.example/item?id=7")


class Connectors(unittest.TestCase):
    def setUp(self):
        self.stats = dict(queries=0, capped=0, errors=[])
        self.watch = dict(WATCH, models={"glm-5-4": ["GLM-5.4"]},
                          discussion_repositories=["openai/codex"], v2ex_nodes=["openai"])

    def test_alias_recall_deduplicates_expansions(self):
        watch = dict(self.watch, models={"glm-5-4": ["GLM-5.4", "GLM 5.4", "GLM5.4"]})
        queries, expansions = [], []
        def fetch(url, params=None):
            if params:
                queries.append(params["query"])
                return dict(nbHits=1, hits=[dict(author="one", created_at="2026-12-26", objectID="10",
                                                title="GLM-5.4", _tags=["story"])])
            expansions.append(url)
            return dict(children=[])
        results = list(sources.hn(watch, "2026-12-01", self.stats, PATTERNS, fetch))
        self.assertEqual((queries, len(results), len(expansions)), (["GLM 5.4", "GLM5.4"], 1, 1))
        queries.clear()
        def github(url, params, token):
            queries.append(params["q"].split('"')[1])
            return dict(items=[], total_count=0)
        list(sources.issues(watch, "2026-12-01", self.stats, None, github, lambda _: None))
        self.assertEqual(queries, watch["models"]["glm-5-4"])

    def test_hn_nested_replies(self):
        def fetch(url, params=None):
            common = dict(author="tester", created_at="2026-12-26T10:00:00Z")
            if params:
                return dict(nbHits=2, hits=[dict(common, objectID="10", title="GLM-5.4", _tags=["story"])])
            return dict(children=[dict(common, id=11, text="I found this useful",
                                       children=[dict(common, id=12, text="I recommend GLM-5.4")])])
        posts = list(sources.hn(self.watch, "2026-12-01", self.stats, PATTERNS, fetch))
        self.assertEqual(self.stats["capped"], 1)
        self.assertEqual([candidate(p, PATTERNS)["lane"] for p in posts[1:]], ["attribution", "experience"])

    def test_issue_and_reply_whitelist(self):
        def fetch(url, params, token):
            obj = dict(user=dict(login="abc"), created_at="2026-12-25", body="I tried GLM-5.4")
            if "search" in url:
                item = dict(obj, number=12, title="GLM-5.4", comments=1,
                            repository_url="https://api.github.com/repos/openai/codex")
                return dict(items=[item, dict(item, repository_url="https://example.org")], total_count=2)
            self.assertEqual(url, "https://api.github.com/repos/openai/codex/issues/12/comments")
            return [dict(obj, id=543)]
        posts = list(sources.issues(self.watch, "2026-12-26", self.stats, None, fetch))
        self.assertEqual(len(posts), 2)
        self.assertTrue(posts[1]["url"].endswith("#issuecomment-543"))

    def test_graphql_replies(self):
        def fetch(*args, **kwargs):
            page = dict(pageInfo=dict(hasPreviousPage=False))
            reply = dict(databaseId=89, createdAt="2026-12-25", body="I tried GLM-5.4", author=dict(login="abc"))
            comment = dict(reply, databaseId=88, replies=dict(page, nodes=[reply]))
            thread = dict(reply, updatedAt="2026-12-26", number=6, title="GLM-5.4",
                          comments=dict(page, nodes=[comment]))
            discussions = dict(nodes=[thread], pageInfo=dict(hasNextPage=False))
            return dict(data=dict(repository=dict(discussions=discussions)))
        posts = list(sources.discussions(self.watch, "2026-12-24", self.stats, "token", fetch))
        self.assertEqual(len(posts), 3)
        self.assertTrue(posts[2]["url"].endswith("#discussioncomment-89"))

    def test_v2ex_optional_replies(self):
        def fetch(url, params, token):
            self.assertTrue(url.startswith("https://www.v2ex.com/api/v2/"))
            return dict(success=True, result=[dict(id=3, created=1798000000, content="我用了 GLM-5.4",
                                                  member=dict(username="abc"), title="GLM-5.4", replies=1)])
        posts = list(sources.v2ex(self.watch, "2026-12-01", self.stats, "token", PATTERNS, fetch, lambda _: None))
        self.assertEqual(posts[1]["url"], "https://www.v2ex.com/t/3#reply3")

    def test_collect_wires_v2ex_skip_resume_and_huggingface_feed(self):
        clean_env = {k: v for k, v in os.environ.items() if k not in v2ex.TOKEN_ENV_VARS and k != "GH_TOKEN"}
        with patch.dict(os.environ, clean_env, clear=True):
            wired = feeds(WATCH, PATTERNS)
            self.assertIsNotNone(wired["Hugging Face"])
            self.assertIsNone(wired["V2EX"])
            prior = dict(
                schema=1,
                sources={"V2EX": {"resume": {"schema": 1, "in_progress": True, "since": "2026-12-01",
                                             "nodes": ["ai"], "current_node": "ai", "next_topic_page": 2}}},
            )
            skipped_state = collect(DAY, prior, WATCH, CATALOG, (), {"V2EX": wired["V2EX"]})
            self.assertEqual(skipped_state["sources"]["V2EX"]["status"], "skipped")
            self.assertEqual(skipped_state["sources"]["V2EX"]["reason"], "skipped_missing_token")
            self.assertEqual(skipped_state["sources"]["V2EX"]["resume"]["next_topic_page"], 2)

        # V2EX Chinese exact alias + resume persistence through collect() + Hugging Face row ingestion.
        def v2_feed(since, stats):
            return sources.v2ex(
                dict(WATCH, v2ex_nodes=["ai"]),
                since,
                stats,
                "synth-token",
                PATTERNS,
                fetch=lambda url, params, tok: dict(
                    success=True,
                    result=[dict(id=88, created=1798243200,
                                 content="我亲测千问4-35B-A3B写 Python 代码重构一次通过，很稳。",
                                 member=dict(username="v2_dev"), title="千问4-35B-A3B 实测", replies=0)],
                    pagination=dict(per_page=20, total=1, pages=1),
                ),
                pause=lambda _: None,
            )

        hf_item = dict(
            repo_id="Qwen/Qwen4-35B-A3B",
            discussion_num=10,
            event_id="6af5adb94cfd0f25669b57ab",
            is_root=True,
            url="https://huggingface.co/Qwen/Qwen4-35B-A3B/discussions/10",
            discussion_url="https://huggingface.co/Qwen/Qwen4-35B-A3B/discussions/10",
            event_url="https://huggingface.co/Qwen/Qwen4-35B-A3B/discussions/10#6af5adb94cfd0f25669b57ab",
            title="Qwen4-35B-A3B coding experience",
            root_context="",
            raw_comment="I tested Qwen4-35B-A3B on coding and refactoring our service and it worked well.",
            body="I tested Qwen4-35B-A3B on coding and refactoring our service and it worked well.",
            author="hf_tester",
            bot=False,
            created_at="2026-12-26T10:00:00.000Z",
            day="2026-12-26",
        )
        hf_row, hf_rec = huggingface.classify_event(
            hf_item, huggingface.classify_repo("Qwen/Qwen4-35B-A3B", bound_model="qwen4-35b-a3b"), PATTERNS
        )

        def hf_feed(since, stats):
            stats["queries"] += 2
            stats["scanned"] += 3
            yield dict(source="Hugging Face", url=hf_rec["url"], day=hf_rec["day"],
                       context=hf_rec["repo_id"], body=None, row=hf_row, record=hf_rec)

        combined = collect(DAY, {}, WATCH, CATALOG, (), {"V2EX": v2_feed, "Hugging Face": hf_feed})
        self.assertEqual(combined["sources"]["V2EX"]["status"], "ok")
        self.assertIn("resume", combined["sources"]["V2EX"])
        self.assertEqual(combined["sources"]["V2EX"]["matched"], 1)
        self.assertEqual(combined["sources"]["Hugging Face"]["status"], "ok")
        self.assertEqual(combined["sources"]["Hugging Face"]["scanned"], 4)
        self.assertEqual(combined["sources"]["Hugging Face"]["matched"], 1)
        self.assertEqual({r["source"] for r in combined["rows"]}, {"V2EX", "Hugging Face"})
