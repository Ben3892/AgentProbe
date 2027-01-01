import json
import shutil
import subprocess
import tempfile
import unittest
from pathlib import Path

from reviews.build import build, prepare, summarize

ROOT = Path(__file__).resolve().parents[1]


def entry(**changes):
    return dict(dict(author="Ada", url="https://linux.do/t/topic/123/1", task="Review",
                     summary="Reviewed a patch", date="2026-12-22", verdict="positive"), **changes)


def catalog(*rows):
    return {"as_of": "2026-12-28", "models": [
        {"name": "Example", "id": "example", "brief": "A test", "reviews": list(rows)}]}


class Reviews(unittest.TestCase):
    def annotated(self, *tiers, verdict="mixed"):
        data = catalog(*(entry(url=f"https://linux.do/t/topic/{i+1}/1", author=f"user{i}",
                               verdict=verdict) for i in range(len(tiers))))
        m = data["models"][0]
        m["assessments"] = [
            dict(url=r["url"], author=r["author"], basis="Concrete outcome", tier=t,
                 facets={"reliability": "limit" if t == "D" else "strength"},
                 **({"validation": "External acceptance"} if t in ("S", "A") else {}))
            for r, t in zip(m["reviews"], tiers)]
        return data

    def test_ability_independent_of_popularity(self):
        for tiers, expected in [((), None), (("S",), None), (("S", "S"), "S"),
                                (("S", "A", "B"), "A"), (("A", "B"), "B"), (("B", "C"), "C"),
                                (("D", "D"), "D"), (("C", "D", "D"), None)]:
            data = self.annotated(*tiers)
            result = prepare(data)["models"][0]
            self.assertEqual(result["ability"]["level"], expected)
            self.assertEqual(result["all"]["n"], 0)
            self.assertEqual(len(result["ability"]["facets"]), 5)
            self.assertFalse(any("case" in r for r in data["models"][0]["reviews"]))
        data = self.annotated(*(["B"] * 30), verdict="negative")
        model = prepare(data)["models"][0]
        self.assertEqual((model["all"]["rate"], model["ability"]["level"]), (0, "B"))
        del data["models"][0]["assessments"]
        self.assertIsNone(prepare(data)["models"][0]["ability"]["level"])

    def test_ability_requires_distinct_topics_and_authors(self):
        for urls in [("https://linux.do/t/topic/11/1", "https://linux.do/t/topic/11/2"),
                     ("https://www.reddit.com/r/a/comments/abc/title/",
                      "https://www.reddit.com/r/a/comments/abc/title/xyz/"),
                     ("https://huggingface.co/Qwen/Qwen3.8-27B/discussions/243",
                      "https://huggingface.co/Qwen/Qwen3.8-27B/discussions/243#6af5adb94cfd0f25669b57ab")]:
            data = self.annotated("B", "B")
            for key in ("reviews", "assessments"):
                for r, link in zip(data["models"][0][key], urls):
                    r["url"] = link
            self.assertIsNone(prepare(data)["models"][0]["ability"]["level"])
        distinct_hf = self.annotated("B", "B")
        for key in ("reviews", "assessments"):
            distinct_hf["models"][0][key][0]["url"] = "https://huggingface.co/Qwen/Qwen3.8-27B/discussions/243"
            distinct_hf["models"][0][key][1]["url"] = "https://huggingface.co/Qwen/Qwen3.8-27B/discussions/244#6af5adb94cfd0f25669b57ab"
        self.assertEqual(prepare(distinct_hf)["models"][0]["ability"]["level"], "B")
        for key in ("reviews", "assessments"):
            data["models"][0][key][1].update(author="User0", url="https://linux.do/t/topic/12/1")
        self.assertIsNone(prepare(data)["models"][0]["ability"]["level"])

    def test_ability_rejects_unsupported_claims(self):
        for change in [dict(author="someone"), dict(url="https://linux.do/t/topic/999/1"),
                       dict(tier="A"), dict(tier="S"), dict(tier="D"), dict(tier="SS"),
                       dict(facets={"coding": "limit"}), dict(facets={"invented": "strength"}),
                       dict(facets={"coding": "great"}), dict(basis=" "), dict(facets={})]:
            data = self.annotated("B")
            data["models"][0]["assessments"][0].update(change)
            with self.assertRaises(ValueError):
                prepare(data)
        with self.assertRaises(ValueError):
            prepare(catalog(entry(case={"tier": "S"})))
        with self.assertRaises(ValueError):
            prepare(self.annotated("B", verdict="unverified"))
        data = self.annotated("B")
        data["models"][0]["assessments"] *= 2
        with self.assertRaises(ValueError):
            prepare(data)

    def test_thresholds(self):
        for n, yes, label in [
            (0, 0, "评价不足"), (6, 4, "评价不足"), (29, 29, "评价不足"),
            (30, 24, "初步 · 好评"), (30, 21, "初步 · 多半好评"),
            (30, 12, "初步 · 褒贬不一"), (30, 6, "初步 · 多半差评"),
            (30, 5, "初步 · 差评"), (99, 99, "初步 · 好评"),
            (100, 80, "特别好评"), (100, 70, "多半好评"), (100, 40, "褒贬不一"),
            (100, 20, "多半差评"), (100, 19, "特别差评"),
            (499, 499, "特别好评"), (500, 475, "好评如潮"), (500, 474, "特别好评"),
            (500, 24, "差评如潮"), (500, 25, "特别差评"),
        ]:
            with self.subTest(n=n, yes=yes):
                stats = summarize([entry()] * yes + [entry(verdict="negative")] * (n-yes))
                self.assertEqual(stats["label"], label)
                self.assertEqual(stats["rate"], 100 * yes // n if n >= 30 else None)

    def test_no_vote_and_window(self):
        extras = [entry(verdict="mixed"), entry(verdict="unverified")]
        self.assertIsNone(summarize(extras)["rate"])
        self.assertEqual(summarize(extras + [entry()])["n"], 1)
        model = prepare(catalog(entry(), entry(author="Bob", date="2026-12-21",
                                              url="https://linux.do/t/topic/123/2",
                                              verdict="negative")))["models"][0]
        self.assertIsNone(model["all"]["rate"])
        self.assertEqual(model["all"]["n"], 2)
        self.assertEqual(model["recent"]["n"], 1)
        self.assertTrue(model["reviews"][0]["recent"])

    def test_official_weights_link_validation(self):
        data = catalog(entry())
        for invalid in ["../file", "org/../file", "org/x?ref=1", "https://untrusted.org", "a/.", ""]:
            data["models"][0]["weights"] = invalid
            with self.assertRaises(ValueError):
                prepare(data)
        data["models"][0]["weights"] = "Qwen/Qwen4-35B-A3B"
        self.assertEqual(prepare(data)["models"][0]["weights"], "Qwen/Qwen4-35B-A3B")

    def test_bad_data_and_duplicates_fail_closed(self):
        for row in [entry(author=" "), entry(task=""), entry(date="2026-12-29"),
                    entry(verdict="up"), entry(url="javascript:alert(1)"),
                    entry(url="https://linux.do.invalid/t/topic/123/1"), entry(summary="")]:
            with self.assertRaises(ValueError):
                prepare(catalog(row))
        for duplicate in [entry(author="Bob"),
                          entry(author="aDA", url="https://linux.do/t/topic/123/2")]:
            with self.assertRaises(ValueError):
                prepare(catalog(entry(), duplicate))
        other = entry(url="https://www.reddit.com/r/learn/comments/abc/a_thread/")
        self.assertEqual(prepare(catalog(entry(), other))["models"][0]["all"]["n"], 2)

    def test_guide_examples_require_real_distinct_sources_with_consistent_verdicts(self):
        good = entry()
        bad = entry(author="Bob", url="https://linux.do/t/topic/123/2", verdict="negative")
        data = catalog(good, bad)
        guide = dict(role="review", check="verify", success=dict(author=good["author"], url=good["url"], text="A"),
                     limit=dict(author=bad["author"], url=bad["url"], text="B"))
        data["models"][0]["guide"] = guide
        self.assertEqual(prepare(data)["models"][0]["all"]["n"], 2)
        for update in [dict(author="Oscar"), dict(url="https://linux.do/t/topic/999/1"),
                       dict(url="javascript:alert(1)"), dict(text=""), guide["limit"]]:
            data["models"][0]["guide"] = dict(guide, success=dict(guide["success"], **update))
            with self.assertRaises(ValueError):
                prepare(data)
        data["models"][0]["guide"] = guide
        bad["verdict"] = "unverified"
        with self.assertRaises(ValueError):
            prepare(data)

    def test_build_reproducible_and_safe(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            (root / "reviews").mkdir()
            (root / "web").mkdir()
            for path in ("README.md", "reviews/catalog.json", "web/reviews.template.html"):
                shutil.copy(ROOT / path, root / path)
            build(root)
            for path in ("README.md", "web/reviews.html", "reviews/README.md"):
                self.assertEqual((root / path).read_bytes(), (ROOT / path).read_bytes(), path)
            hostile = catalog(entry(summary="</script><img src=x>", author="[x](bad)"))
            (root / "reviews/catalog.json").write_text(json.dumps(hostile), encoding="utf8")
            build(root)
            self.assertNotIn("</script><img", (root / "web/reviews.html").read_text(encoding="utf8"))
            self.assertNotIn("[x](bad)", (root / "reviews/README.md").read_text(encoding="utf8"))

    def test_sample_bias_and_coverage_metrics(self):
        single_source = prepare(catalog(
            entry(author="A", url="https://linux.do/t/topic/1/1", task="代码重构", verdict="positive"),
            entry(author="B", url="https://linux.do/t/topic/2/1", task="Agent 工作流", verdict="mixed"),
        ))["models"][0]
        cov = single_source["coverage"]
        self.assertEqual((cov["total"], cov["votes"], cov["votes_gap_min"], cov["votes_gap_goal"]), (2, 1, 29, 49))
        self.assertTrue(cov["concentrated"])
        self.assertEqual((cov["distinct_platforms"], cov["dominant_platform"], cov["dominant_share"]), (1, "LINUX DO", 100))
        self.assertEqual((cov["languages"], cov["zh_share"], cov["en_share"]), ({"zh": 2, "en": 0}, 100, 0))
        self.assertEqual(cov["distinct_tasks"], 2)
        self.assertEqual(cov["missing_tasks"], ["research", "design"])

        balanced = prepare(catalog(
            entry(author="A", url="https://linux.do/t/topic/1/1", task="数学推理", verdict="positive"),
            entry(author="B", url="https://news.ycombinator.com/item?id=10", task="Blender 3D 设计", verdict="positive"),
            entry(author="C", url="https://www.reddit.com/r/ai/comments/abc/title/", task="Agent 编程", verdict="negative"),
        ))["models"][0]["coverage"]
        self.assertFalse(balanced["concentrated"])
        self.assertEqual(balanced["distinct_platforms"], 3)
        self.assertEqual(balanced["languages"], {"zh": 1, "en": 2})
        self.assertEqual(balanced["distinct_tasks"], 4)
        self.assertEqual(balanced["missing_tasks"], [])

    @unittest.skipUnless(shutil.which("node"), "requires Node.js")
    def test_web_filters(self):
        subprocess.run(["node", "tests/test_reviews.cjs"], cwd=ROOT, check=True)
