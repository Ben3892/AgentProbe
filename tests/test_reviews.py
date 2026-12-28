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
    def test_thresholds(self):
        for n, yes, label in [
            (0, 0, "评价不足"), (4, 4, "评价不足"), (5, 4, "好评"),
            (10, 8, "特别好评"), (10, 7, "多半好评"), (10, 4, "褒贬不一"),
            (10, 2, "多半差评"), (5, 0, "差评"), (10, 1, "特别差评"),
            (49, 49, "特别好评"), (50, 48, "好评如潮"), (100, 95, "好评如潮"),
            (100, 94, "特别好评"), (50, 2, "差评如潮"), (100, 5, "特别差评"),
        ]:
            with self.subTest(n=n, yes=yes):
                stats = summarize([entry()] * yes + [entry(verdict="negative")] * (n-yes))
                self.assertEqual(stats["label"], label)
                self.assertEqual(stats["rate"], 100 * yes // n if n else None)

    def test_no_vote_and_window(self):
        extras = [entry(verdict="mixed"), entry(verdict="unverified")]
        self.assertIsNone(summarize(extras)["rate"])
        self.assertEqual(summarize(extras + [entry()])["n"], 1)
        model = prepare(catalog(entry(), entry(author="Bob", date="2026-12-21",
                                              url="https://linux.do/t/topic/123/2",
                                              verdict="negative")))["models"][0]
        self.assertEqual(model["all"]["rate"], 50)
        self.assertEqual(model["recent"]["n"], 1)
        self.assertTrue(model["reviews"][0]["recent"])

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

    @unittest.skipUnless(shutil.which("node"), "requires Node.js")
    def test_web_filters(self):
        subprocess.run(["node", "tests/test_reviews.cjs"], cwd=ROOT, check=True)
