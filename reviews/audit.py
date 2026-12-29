"""Validation shared by local triage, the collector and the public catalog build."""
from datetime import date, datetime
import hashlib
import json
import re

HN = "Hacker News"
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


def method(source, check, decision, manual, reason):
    """Use the same policy on admission and when re-reading a recorded decision."""
    if source == HN:
        if check not in (*HN_CHECKS, "unchecked"):
            raise ValueError("Unknown Hacker News check")
    elif source not in ("V2EX", "GitHub") or check != "not_applicable":
        raise ValueError("Check does not apply to this source")

    if decision == "ignore":
        if manual or reason is not None:
            raise ValueError("Ignore does not take an exception")
        return "ignore"
    if source == "GitHub" or check in ("missing", "mismatch"):
        raise ValueError(f"Cannot approve {source} ({check})")
    if check == "matched":
        if manual or reason is not None:
            raise ValueError("A matched check does not take an exception")
        return "hn_api+human"
    if (not manual or not isinstance(reason, str) or reason != reason.strip()
            or not reason.isprintable() or not any(c.isalpha() for c in reason) or len(reason) > 240):
        raise ValueError(f"{source} ({check}) requires --manual-review and a short --reason")
    return "manual"


def checksum(record, model=None, review=None):
    """Bind the evidence to the reviewed fields, including the model and verdict."""
    evidence = {k: v for k, v in record.items() if k != "decision_sha256"}
    fields = None if review is None else {k: v for k, v in review.items() if k != "audit"}
    raw = json.dumps([model, fields, evidence], sort_keys=True, separators=(",", ":"))
    return hashlib.sha256(raw.encode()).hexdigest()


def validate(record, candidate_id, *, model=None, review=None, platform=None, as_of=None):
    required = {"candidate_id", "source", "snapshot_sha256", "snapshot_day", "reviewed_at",
                "check", "method", "fingerprint", "decision", "decision_sha256"}
    if (not isinstance(record, dict) or set(record) not in (required, required | {"reason"})
            or not is_digest(candidate_id) or record["candidate_id"] != candidate_id
            or not is_digest(record["snapshot_sha256"], 64) or not is_digest(record["fingerprint"])):
        raise ValueError("Invalid review provenance")
    timestamp = record["reviewed_at"]
    if (not isinstance(timestamp, str)
            or datetime.strptime(timestamp, "%Y-%m-%dT%H:%M:%SZ").isoformat() + "Z" != timestamp
            or day(record["snapshot_day"]) > day(timestamp[:10])):
        raise ValueError("Invalid review time")
    decision = "ignore" if review is None else review["verdict"]
    if review is not None and (record["source"] != platform or review["date"] > record["snapshot_day"]
                               or timestamp[:10] > as_of):
        raise ValueError("Review source or date conflicts with provenance")
    expected = method(record["source"], record["check"], decision,
                      record["method"] == "manual", record.get("reason"))
    if (decision != record["decision"] or record["method"] != expected
            or ("reason" in record) != (expected == "manual")
            or record["decision_sha256"] != checksum(record, model, review)):
        raise ValueError("Review and recorded decision disagree")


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
