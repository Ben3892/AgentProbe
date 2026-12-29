"""Identity shared by replay, resume and paired reports. No file-order tie breaking."""
from __future__ import annotations

from collections import Counter
import json
import math
import re
from typing import NamedTuple

EFFORTS = ("none", "low", "medium", "high", "xhigh", "max")


def validate_sample(row):
    """Old transcripts have neither field. Never coerce null, bool or a partial ID."""
    if "batch_id" in row or "replicate" in row:
        batch = row.get("batch_id")
        if not isinstance(batch, str) or not re.fullmatch(r"[\w.-]+", batch):
            raise ValueError("invalid batch_id (use letters, digits, dot, dash or underscore)")
        if type(row.get("replicate")) is not int or row["replicate"] < 0:
            raise ValueError("invalid replicate (expected a nonnegative integer)")
    if "run_kind" in row and (row.get("kind") != "error" or row["run_kind"] not in ("api", "stdio")):
        raise ValueError("invalid run_kind")


def validate_error(row):
    """Incomplete legacy errors can be excluded but must not match by accident."""
    validate_sample(row)
    if (not isinstance(row.get("case"), str)
            or ("seed" in row and (type(row["seed"]) is not int or row["seed"] < 0))
            or ("variant" in row and (type(row["variant"]) is not int or row["variant"] not in (0, 1)))
            or ("model" in row and not isinstance(row["model"], str))
            or ("effort" in row and row["effort"] not in EFFORTS)
            or ("holdout" in row and (not isinstance(row["holdout"], str)
                                      or not re.fullmatch("[0-9a-f]{16}", row["holdout"])))
            or ("delay" in row and (type(row["delay"]) not in (int, float)
                                    or not math.isfinite(row["delay"]) or row["delay"] < 0))):
        raise ValueError("invalid error transcript")
    if "batch_id" in row and not {"run_kind", "variant", "seed", "model", "delay"} <= row.keys():
        raise ValueError("incomplete error identity")


class RunKey(NamedTuple):
    case: str
    variant: int | None
    seed: int
    model: str
    effort: str | None = None
    kind: str | None = None
    delay: int | float | None = None
    holdout: str | None = None
    batch_id: str | None = None
    replicate: int | None = None

    @classmethod
    def from_row(cls, row):
        kind = row.get("run_kind") if row["kind"] == "error" else row["kind"]
        return cls(row["case"], row["variant"], row["seed"], row["model"], row.get("effort"),
                   kind, row.get("delay"), row.get("holdout"), row.get("batch_id"), row.get("replicate"))

    def pair(self):
        return self._replace(variant=None)

    def sort_key(self):
        return (self.kind, self.model, self.effort or "", self.batch_id or "",
                self.replicate if self.replicate is not None else -1, self.case, self.seed,
                self.holdout or "", self.delay if self.delay is not None else -1, self.variant)


def _canonical(row):
    # JSON object order doesn't matter. Python equality would conflate true, 1 and 1.0.
    return json.dumps(row, sort_keys=True, separators=(",", ":"), allow_nan=False)


class RunIndex:
    """One completed transcript per key. Distinct failed attempts remain diagnostics."""

    def __init__(self):
        self.runs = {}
        self.errors = {}
        self.duplicate_runs = self.duplicate_errors = 0

    def add(self, row):
        if row["kind"] == "error":
            validate_error(row)
            encoded = _canonical(row)
            if encoded in self.errors:
                self.duplicate_errors += 1
            else:
                self.errors[encoded] = row
            return
        validate_sample(row)
        key = RunKey.from_row(row)
        if key in self.runs:
            if _canonical(self.runs[key]) != _canonical(row):
                raise ValueError(f"conflicting transcripts for {key}. Use separate batch_id/replicate values for independent runs")
            self.duplicate_runs += 1
        else:
            self.runs[key] = row

    def ordered_rows(self):
        return [self.runs[key] for key in sorted(self.runs, key=RunKey.sort_key)]

    def recovered_errors(self):
        if not self.errors:
            return 0
        # Pre-ID errors lost the original transport. Only use unambiguous non-demo
        # matches, including old short error records that did not carry delay.
        candidates = Counter()
        for key in self.runs:
            if key.batch_id is None and key.kind in ("api", "stdio"):
                legacy = key._replace(kind=None)
                candidates[legacy] += 1
                if legacy.delay is not None:
                    candidates[legacy._replace(delay=None)] += 1
        recovered = 0
        for row in self.errors.values():
            if not {"case", "variant", "seed", "model"} <= row.keys():
                continue
            key = RunKey.from_row(row)
            if key.kind is None:
                recovered += candidates[key] == 1
            else:
                recovered += key in self.runs
        return recovered
