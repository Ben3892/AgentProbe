"""Explicit local review decisions. No network, commit, publish or sentiment auto-approval."""
import argparse
from datetime import datetime, timezone
import json
from pathlib import Path

from .build import LABELS, prepare, source
from .collect import ROOT, read, save
from .intake import digest, identity


def accept(catalog, row, author, task, verdict, summary):
    platform = source(row["url"])
    if (platform not in ("Hacker News", "V2EX") or platform != row["source"]
            or row["id"] != digest(platform, row["url"]) or row["lane"] != "experience"
            or row["service"] or not row["explicit"] or not row["first_hand"]
            or len(row["models"]) != 1 or not author or row["account"] != identity(platform, author)):
        raise ValueError("Check the account, source, exact version and personal experience")
    models = {m["id"]: m for m in catalog["models"]}
    review = dict(date=row["day"], author=author, task=task, verdict=verdict,
                  url=row["url"], summary=summary)
    # Validate the entire modified copy before writing, including the per-account limit.
    updated = dict(catalog, as_of=max(catalog["as_of"], datetime.now(timezone.utc).date().isoformat()),
                   models=[dict(m, reviews=list(m["reviews"])) for m in models.values()])
    if row["day"] > updated["as_of"]:
        raise ValueError("Future review")
    target = next(m for m in updated["models"] if m["id"] == row["models"][0])
    target["reviews"].append(review)
    prepare(updated)
    return updated


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("snapshot", type=Path)
    parser.add_argument("id")
    action = parser.add_mutually_exclusive_group(required=True)
    action.add_argument("--ignore", action="store_true")
    action.add_argument("--verdict", choices=LABELS)
    for field in ["author", "task", "summary"]:
        parser.add_argument("--" + field)
    args = parser.parse_args()
    rows = {r["id"]: r for r in json.loads(read(args.snapshot))["rows"]}
    if args.id not in rows:
        parser.error("Unknown post ID")
    ignored = set(json.loads(read(ROOT / "ignored.json")))
    if args.ignore:
        save(ROOT / "ignored.json", sorted(ignored | {args.id}))
    else:
        if args.id in ignored:
            parser.error("Post already ignored")
        path = ROOT / "catalog.json"
        save(path, accept(json.loads(read(path)), rows[args.id], args.author,
                          args.task, args.verdict, args.summary))


if __name__ == "__main__":
    main()
