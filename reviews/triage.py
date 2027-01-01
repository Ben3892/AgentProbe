"""Explicit local review decisions. No network, commit, publish or sentiment auto-approval."""
import argparse
from datetime import datetime, timezone
import hashlib
import json
from pathlib import Path
import re
import tempfile

from . import audit
from .build import LABELS, prepare, source
from .collect import LANES, ROOT
from .intake import TAGS, TASKS, digest, identity


def validate_row(row, latest):
    fields = {"source", "url", "id", "account", "day", "fingerprint", "models", "lane",
              "first_hand", "explicit", "service", "sentiment", "tasks", "tags"}
    if not isinstance(row, dict) or set(row) != fields:
        raise ValueError("Invalid candidate fields")
    platform, url = row["source"], row["url"]
    if not isinstance(url, str) or not url.isascii():
        raise ValueError("Invalid permalink")
    if platform == "GitHub":  # engineering leads may still be ignored
        valid = re.fullmatch(r"https://github\.com/[\w.-]+/[\w.-]+/(?:issues/[1-9]\d*(?:#issuecomment-[1-9]\d*)?"
                             r"|discussions/[1-9]\d*(?:#discussioncomment-[1-9]\d*)?)", url)
    else:
        try:
            valid = platform in (audit.HN, "V2EX", audit.HF) and platform == source(url)
        except ValueError:
            raise ValueError("Invalid candidate permalink") from None
    if (not valid or row["id"] != digest(platform, url) or not audit.is_digest(row["account"])
            or not audit.is_digest(row["fingerprint"]) or audit.day(row["day"]) > latest):
        raise ValueError("Invalid candidate identity or date")
    if (any(type(row[k]) is not bool for k in ("explicit", "first_hand", "service"))
            or not isinstance(row["lane"], str) or row["lane"] not in LANES
            or row["sentiment"] not in ("positive", "negative", "mixed", "unknown")
            or not isinstance(row["models"], list) or not row["models"]
            or any(not isinstance(m, str) or not re.fullmatch("[a-z0-9]+(-[a-z0-9]+)*", m)
                   for m in row["models"])
            or len(set(row["models"])) != len(row["models"])):
        raise ValueError("Invalid candidate classification")
    for key, allowed in (("tags", TAGS), ("tasks", TASKS)):
        if (not isinstance(row[key], list) or any(not isinstance(v, str) or v not in allowed for v in row[key])
                or len(set(row[key])) != len(row[key])):
            raise ValueError("Invalid candidate labels")


def select(raw, post_id, today):
    state = audit.loads(raw)
    allowed = {"schema", "day", "sources", "cursors", "added", "excluded", "duplicates", "rows", "checks"}
    if (not isinstance(state, dict) or set(state) - allowed or type(state.get("schema")) is not int
            or state["schema"] != 1
            or not isinstance(state.get("rows"), list) or not isinstance(state.get("checks", {}), dict)
            or any(not isinstance(state.get(k, {}), dict) for k in ("sources", "cursors"))
            or any(type(state.get(k, 0)) is not int or state.get(k, 0) < 0
                   for k in ("added", "duplicates", "excluded"))):
        raise ValueError("Invalid inbox snapshot")
    snapshot_day = audit.day(state.get("day"))
    if snapshot_day > today or any(audit.day(d) > snapshot_day for d in state.get("cursors", {}).values()):
        raise ValueError("Invalid snapshot or cursor date")
    for info in state.get("sources", {}).values():
        if (not isinstance(info, dict) or info.get("status") not in ("ok", "partial", "failed", "skipped")
                or audit.day(info.get("since")) > snapshot_day or not isinstance(info.get("errors"), list)
                or any(not isinstance(e, str) for e in info["errors"])
                or any(type(info.get(k)) is not int or info[k] < 0
                       for k in ("queries", "scanned", "matched", "capped"))):
            raise ValueError("Invalid inbox source statistics")
    rows = {}
    for row in state["rows"]:
        validate_row(row, snapshot_day)
        if row["id"] in rows:
            raise ValueError("Duplicate candidate ID")
        rows[row["id"]] = row
    if post_id not in rows:
        raise ValueError("Unknown post ID")
    checks = state.get("checks", {})
    for key, status in checks.items():
        if key not in rows or rows[key]["source"] not in (audit.HN, audit.HF) or status not in audit.HN_CHECKS:
            raise ValueError("Invalid or unrelated source check")
    row = rows[post_id]
    if row["source"] == audit.HN:
        check = checks.get(post_id, "unchecked")
    elif row["source"] == audit.HF and post_id in checks:
        check = checks[post_id]
    else:
        check = "not_applicable"
    return row, state["day"], check


def accept(catalog, row, author, task, verdict, summary, *, evidence=None, ignored=(),
           deferred=(), quote=None, context_verified=False):
    """The legacy in-memory non-voting preview needs no snapshot. All CLI writes do."""
    today = datetime.now(timezone.utc).date()
    validate_row(row, today)
    valid_lane = (row["lane"] == "experience" and row["explicit"]) or (
        context_verified and row["lane"] == "attribution" and not row["explicit"]
        and evidence is not None
    )
    if (row["source"] not in (audit.HN, "V2EX", audit.HF) or not valid_lane
            or row["service"] or not row["first_hand"]
            or len(row["models"]) != 1 or not isinstance(author, str)
            or row["account"] != identity(row["source"], author)):
        raise ValueError("Check the account, source, exact version and personal experience")
    if evidence is None and verdict not in ("mixed", "unverified"):
        raise ValueError("A vote requires a checked snapshot and human decision")
    if any(not isinstance(value, str) or not value or not value.isprintable() or value != value.strip()
           for value in (author, task, summary)):
        raise ValueError("Provide a public author, task and summary on single lines")
    review = dict(date=row["day"], author=author, task=task, verdict=verdict,
                  url=row["url"], summary=summary)
    if quote is not None:
        if (not isinstance(quote, str) or not quote or not quote.isprintable()
                or quote != quote.strip() or len(quote.splitlines()) != 1):
            raise ValueError("Provide a short single-line quote")
        review["quote"] = quote
    if evidence is not None:
        if evidence["fingerprint"] != row["fingerprint"]:
            raise ValueError("Candidate fingerprint changed")
        review["audit"] = dict(evidence, decision_sha256=audit.checksum(evidence, row["models"][0], review))
    # Do not mask invalid prior dates or coerce a broken reviews collection into a list.
    prepare(catalog, ignored)
    updated = dict(catalog, as_of=max(catalog["as_of"], today.isoformat()),
                   models=[dict(m, reviews=list(m["reviews"])) for m in catalog["models"]])
    target = next((m for m in updated["models"] if m["id"] == row["models"][0]), None)
    if target is None:
        raise ValueError("Unknown model version")
    target["reviews"].append(review)
    prepare(updated, ignored)
    return updated


def replace(path, data):
    """Publish the entire decision in one rename, or leave the old file untouched."""
    stream = tempfile.NamedTemporaryFile(dir=path.parent, mode="w", encoding="utf8", delete=False)
    tmp = Path(stream.name)
    try:
        with stream:
            json.dump(data, stream, ensure_ascii=False, indent=2, allow_nan=False)
            stream.write("\n")
        tmp.chmod(path.stat().st_mode if path.exists() else 0o644)
        tmp.replace(path)
    finally:
        tmp.unlink(missing_ok=True)


def _find_merge_target(catalog, row, target_url):
    """Ensure a merge points to an existing review of the same model by the same author."""
    if len(row["models"]) != 1:
        raise ValueError("Merge requires a single-model candidate")
    model = next((m for m in catalog["models"] if m["id"] == row["models"][0]), None)
    if model is None:
        raise ValueError("Unknown model version")
    for review in model["reviews"]:
        if review["url"] != target_url:
            continue
        platform = source(review["url"])
        if platform == row["source"] and identity(platform, review["author"]) == row["account"]:
            return review
    raise ValueError("Merge target must match an existing catalog review by the same author")


def decide(args):
    raw = args.snapshot.read_bytes()
    now = datetime.now(timezone.utc).replace(microsecond=0)
    row, day, check = select(raw, args.id, now.date())
    if args.ignore:
        decision = "ignore"
    elif args.defer:
        decision = "defer"
    elif args.merge:
        decision = "merge"
    else:
        decision = args.verdict

    if args.into is not None and decision != "merge":
        raise ValueError("--into is only valid with --merge")
    if args.context_verified and decision in ("ignore", "defer", "merge"):
        raise ValueError("--context-verified is only valid with --verdict")
    if args.quote is not None and decision in ("ignore", "defer", "merge"):
        raise ValueError("--quote is only valid with --verdict")
    if decision in ("ignore", "defer", "merge") and any(
            value is not None for value in (args.author, args.task, args.summary)):
        raise ValueError(f"{decision} does not take review fields")

    method = audit.method(row["source"], check, decision, args.manual_review, args.reason,
                          context_verified=args.context_verified)
    record = dict(candidate_id=args.id, source=row["source"], snapshot_sha256=hashlib.sha256(raw).hexdigest(),
                  snapshot_day=day, reviewed_at=now.strftime("%Y-%m-%dT%H:%M:%SZ"),
                  fingerprint=row["fingerprint"], check=check, method=method, decision=decision)
    if args.reason is not None:
        record["reason"] = args.reason
    if decision == "merge":
        if not args.into:
            raise ValueError("--merge requires --into <canonical_url>")
        record["merged_into"] = args.into

    path = ROOT / "catalog.json"
    catalog = audit.loads(path.read_bytes())
    ignored_path = ROOT / "ignored.json"
    ignored = audit.ignored_posts(ignored_path)
    deferred_path = ROOT / "deferred.json"
    deferred = audit.deferred_posts(deferred_path)

    if decision == "ignore":
        record["decision_sha256"] = audit.checksum(record)
        audit.validate(record, args.id)
        existing = args.id in ignored
        ignored.setdefault(args.id, record)
        prepare(catalog, ignored)
        if not existing:
            replace(ignored_path, ignored)
        if args.id in deferred:
            deferred.pop(args.id)
            replace(deferred_path, deferred)
        return

    if decision in ("defer", "merge"):
        if args.id in ignored:
            raise ValueError("Post already ignored")
        prepare(catalog, ignored)
        catalog_ids = {digest(source(r["url"]), r["url"])
                       for m in catalog["models"] for r in m["reviews"]}
        if args.id in catalog_ids:
            raise ValueError("Post already cataloged")
        if decision == "merge":
            _find_merge_target(catalog, row, args.into)
        record["decision_sha256"] = audit.checksum(record)
        audit.validate(record, args.id, deferred=True)
        prev = deferred.get(args.id)
        if (prev is not None and prev["decision"] == decision
                and prev["fingerprint"] == record["fingerprint"]
                and prev.get("reason") == record.get("reason")
                and prev.get("merged_into") == record.get("merged_into")):
            return
        deferred[args.id] = record
        replace(deferred_path, deferred)
        return

    if args.id in ignored:
        raise ValueError("Post already ignored")
    if args.id in deferred and deferred[args.id]["decision"] == "merge":
        raise ValueError("Post already merged into another review")
    if args.context_verified and (row["lane"] != "attribution" or row["explicit"]):
        raise ValueError("--context-verified is only for parent-context attribution rows")
    updated = accept(catalog, row, args.author, args.task, decision, args.summary,
                     evidence=record, ignored=ignored, quote=args.quote,
                     context_verified=args.context_verified)
    replace(path, updated)
    if args.id in deferred:
        deferred.pop(args.id)
        replace(deferred_path, deferred)


class Once(argparse.Action):
    def __call__(self, parser, namespace, values, option_string=None):
        if getattr(namespace, self.dest) is not None:
            parser.error(f"Repeated {option_string}")
        setattr(namespace, self.dest, values)


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__, allow_abbrev=False)
    parser.add_argument("snapshot", type=Path)
    parser.add_argument("id")
    action = parser.add_mutually_exclusive_group(required=True)
    action.add_argument("--ignore", action="store_true")
    action.add_argument("--defer", action="store_true")
    action.add_argument("--merge", action="store_true")
    action.add_argument("--verdict", choices=LABELS, action=Once)
    for field in ("author", "task", "summary", "quote", "into"):
        parser.add_argument("--" + field, action=Once)
    parser.add_argument("--manual-review", action="store_true", help="Confirm direct review of the original post")
    parser.add_argument("--context-verified", action="store_true",
                        help="Confirm parent/root context unambiguously attributes a single version")
    parser.add_argument("--reason", action=Once, help="Brief public rationale, without personal data")
    args = parser.parse_args(argv)
    try:
        decide(args)
    except (OSError, ValueError) as exc:
        parser.error(str(exc))
    except (KeyError, TypeError, AttributeError, OverflowError, RecursionError):
        parser.error("Invalid snapshot or catalog structure")


if __name__ == "__main__":
    main()
