"""Validation shared by local triage, the collector and the public catalog build."""
from datetime import date, datetime
import hashlib
import json
import re

HN = "Hacker News"
HF = "Hugging Face"
HN_CHECKS = ("matched", "missing", "mismatch", "changed", "unavailable")


def loads(raw):
    """Do not let a later JSON member silently replace a check or a decision."""
    def unique(pairs):
        obj = dict(pairs)
        if len(obj) != len(pairs):
            raise ValueError("Duplicate JSON key")
        return obj

    def invalid(value):
        raise ValueError("Invalid JSON number")

    return json.loads(raw.decode("utf8"), object_pairs_hook=unique, parse_constant=invalid)


def day(value):
    if not isinstance(value, str) or not re.fullmatch(r"[0-9]{4}-[0-9]{2}-[0-9]{2}", value):
        raise ValueError("Expected YYYY-MM-DD")
    return date.fromisoformat(value)


def is_digest(value, size=24):
    return isinstance(value, str) and len(value) == size and bool(re.fullmatch("[0-9a-f]+", value))


def valid_reason(reason):
    return (isinstance(reason, str) and reason == reason.strip()
            and reason.isprintable() and any(c.isalpha() for c in reason)
            and len(reason) <= 240)


def method(source, check, decision, manual, reason, *, context_verified=False):
    """Use the same policy on admission and when re-reading a recorded decision."""
    if source == HN:
        if check not in (*HN_CHECKS, "unchecked"):
            raise ValueError("Unknown Hacker News check")
    elif source == HF:
        if check not in (*HN_CHECKS, "not_applicable"):
            raise ValueError("Unknown Hugging Face check")
    elif source not in ("V2EX", "GitHub") or check != "not_applicable":
        raise ValueError("Check does not apply to this source")

    if decision == "ignore":
        if manual or context_verified:
            raise ValueError("Ignore does not take an exception")
        if reason is not None and not valid_reason(reason):
            raise ValueError("Invalid ignore reason")
        return "ignore"
    if decision in ("defer", "merge"):
        if manual or context_verified:
            raise ValueError(f"{decision} does not take --manual-review")
        if not valid_reason(reason):
            raise ValueError(f"{decision} requires a short --reason")
        return decision
    if source == "GitHub" or check in ("missing", "mismatch"):
        raise ValueError(f"Cannot approve {source} ({check})")
    if context_verified:
        if not manual or not valid_reason(reason):
            raise ValueError("Context-verified approval requires --manual-review and a short --reason")
        if check == "matched":
            return "hf_api+context" if source == HF else "hn_api+context"
        return "manual+context"
    if check == "matched":
        if manual or reason is not None:
            raise ValueError("A matched check does not take an exception")
        return "hf_api+human" if source == HF else "hn_api+human"
    if not manual or not valid_reason(reason):
        raise ValueError(f"{source} ({check}) requires --manual-review and a short --reason")
    return "manual"


def checksum(record, model=None, review=None):
    """Bind the evidence to the reviewed fields, including the model and verdict."""
    evidence = {k: v for k, v in record.items() if k != "decision_sha256"}
    fields = None if review is None else {k: v for k, v in review.items() if k != "audit"}
    raw = json.dumps([model, fields, evidence], sort_keys=True, separators=(",", ":"))
    return hashlib.sha256(raw.encode()).hexdigest()


def validate(record, candidate_id, *, model=None, review=None, platform=None, as_of=None, deferred=False):
    required = {"candidate_id", "source", "snapshot_sha256", "snapshot_day", "reviewed_at",
                "check", "method", "fingerprint", "decision", "decision_sha256"}
    optional = {"reason"} | ({"merged_into"} if deferred else set())
    if (not isinstance(record, dict) or not required.issubset(record)
            or not set(record).issubset(required | optional)
            or not is_digest(candidate_id) or record["candidate_id"] != candidate_id
            or not is_digest(record["snapshot_sha256"], 64) or not is_digest(record["fingerprint"])):
        raise ValueError("Invalid review provenance")
    timestamp = record["reviewed_at"]
    if (not isinstance(timestamp, str)
            or datetime.strptime(timestamp, "%Y-%m-%dT%H:%M:%SZ").isoformat() + "Z" != timestamp
            or day(record["snapshot_day"]) > day(timestamp[:10])):
        raise ValueError("Invalid review time")
    if review is not None:
        decision = review["verdict"]
        if (record["source"] != platform or review["date"] > record["snapshot_day"]
                or timestamp[:10] > as_of):
            raise ValueError("Review source or date conflicts with provenance")
    elif deferred:
        decision = record.get("decision")
        if decision not in ("defer", "merge"):
            raise ValueError("Expected defer or merge decision")
    else:
        decision = "ignore"
    context_verified = record["method"] in ("manual+context", "hn_api+context", "hf_api+context")
    manual = record["method"] in ("manual", "manual+context", "hn_api+context", "hf_api+context")
    expected = method(record["source"], record["check"], decision,
                      manual, record.get("reason"), context_verified=context_verified)
    needs_reason = expected in ("manual", "defer", "merge", "manual+context", "hn_api+context")
    allows_reason = needs_reason or expected == "ignore"
    if (decision != record["decision"] or record["method"] != expected
            or (needs_reason and "reason" not in record)
            or (not allows_reason and "reason" in record)
            or (("merged_into" in record) != (expected == "merge"))
            or record["decision_sha256"] != checksum(record, model, review)):
        raise ValueError("Review and recorded decision disagree")
    if expected == "merge":
        target = record.get("merged_into")
        if not isinstance(target, str) or not target or target != target.strip() or not target.isascii():
            raise ValueError("Invalid merged_into target")


def ignored_posts(path):
    # Old snapshots only saved IDs. Preserve them without inventing evidence.
    records = loads(path.read_bytes())
    if isinstance(records, list):
        if not all(is_digest(key) for key in records) or len(set(records)) != len(records):
            raise ValueError("Invalid ignored IDs")
        return dict.fromkeys(records)
    if not isinstance(records, dict) or not all(is_digest(key) for key in records):
        raise ValueError("Invalid ignored posts")
    for key, record in records.items():
        if record is not None:
            validate(record, key)
    return records


def deferred_posts(path):
    """Load and validate deferred or author-merged candidate records."""
    if not path.exists():
        return {}
    records = loads(path.read_bytes())
    if not isinstance(records, dict) or not all(is_digest(key) for key in records):
        raise ValueError("Invalid deferred posts")
    for key, record in records.items():
        validate(record, key, deferred=True)
    return records
