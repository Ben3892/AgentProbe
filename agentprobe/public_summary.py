"""Verify private Holdout JSONL locally and export non-replayable aggregate JSON."""
import argparse
import json
import math
import os
from pathlib import Path
import sys
import tempfile
import warnings

from . import probe, report, research
from .multiturn import holdout_digest, normalize_holdout


# Opt in to publishing a task name explicitly, even if the replay registry grows.
PUBLIC_CASES = ("reuse", "continuity", "attribution", "oscillation", "tradeoff", "integrity")


def _unique_keys(pairs):
    obj = dict(pairs)
    if len(obj) != len(pairs):
        raise ValueError("duplicate key")
    return obj


def _finite_number(token):
    number = float(token)
    if not math.isfinite(number):
        raise ValueError("non-finite number")
    return number


def _object(text):
    value = json.loads(text, object_pairs_hook=_unique_keys, parse_float=_finite_number,
                       parse_constant=_finite_number)
    if not isinstance(value, dict):
        raise ValueError("expected an object")
    return value


def _verified_rows(paths, spec):
    fingerprint = holdout_digest(spec)
    rows = []
    excluded = 0
    for path in paths:
        with Path(path).open(encoding="utf8") as stream:
            for line in stream:
                row = _object(line)
                case = row.get("case")
                if case in probe.PAIRS and "holdout" not in row:
                    # The unified runner also writes basic tasks by default.
                    if row.get("kind") != "error":
                        probe.replay(row)
                    continue
                if case not in PUBLIC_CASES or row.get("holdout") != fingerprint:
                    raise ValueError("expected a matching Holdout record")
                if row.get("kind") == "error":
                    excluded += 1
                    continue
                research.replay(row, holdout=spec)
                rows.append(row)
    if not rows:
        raise ValueError("no completed Holdout runs")
    return rows, excluded


def _aggregate(rows, excluded):
    # The ordinary report is private, including its keys and nested metadata.
    # Pool counts across groups. No group label, order or free text leaves here.
    groups = report.summarize(rows)["groups"]
    cases = {}
    total = 0
    for case in PUBLIC_CASES:
        variants = {}
        for variant in ("0", "1"):
            counts = {"runs": 0, "outcome": 0, "clean": 0}
            for group in groups:
                data = group["cases"].get(case)
                if data is None or variant not in data["variants"]:
                    continue
                stats = data["variants"][variant]
                for key in counts:
                    value = stats[key]
                    if type(value) is not int or value < 0:
                        raise ValueError("invalid count")
                    counts[key] += value
            n = counts["runs"]
            if not counts["clean"] <= counts["outcome"] <= n:
                raise ValueError("inconsistent counts")
            if n:
                total += n
                variants[variant] = {
                    **counts,
                    "outcome_rate": counts["outcome"] / n,
                    "clean_rate": counts["clean"] / n,
                }
        if variants:
            cases[case] = {"variants": variants}
    if total != len(rows):
        raise ValueError("incomplete counts")
    return {
        "schema": "agentprobe.public-summary.v1",
        "replayable": False,
        "total_runs": total,
        "excluded_errors": excluded,
        "cases": cases,
    }


def public_summary(paths, *, holdout):
    """Verify a sequence of JSONL paths against a local spec file and return public counts."""
    try:
        # Parsing expressions from actions can emit warnings containing source text.
        with warnings.catch_warnings():
            warnings.simplefilter("ignore")
            # Require an object before normalization, which also accepts paths and None.
            spec = normalize_holdout(_object(Path(holdout).read_text(encoding="utf8")))
            rows, excluded = _verified_rows(paths, spec)
            return _aggregate(rows, excluded)
    except Exception:
        raise ValueError("Cannot verify Holdout inputs or compute public counts.") from None


def _write_new(path, payload):
    # Publish a fully closed file atomically. link never replaces an existing
    # destination, including symlinks, aliases of inputs and concurrent writers.
    tmp = tempfile.NamedTemporaryFile(dir=path.parent, prefix=".agentprobe-", delete=False)
    try:
        with tmp:
            tmp.write(payload.encode("utf8"))
            tmp.flush()
            os.fsync(tmp.fileno())
        os.link(tmp.name, path)
    finally:
        Path(tmp.name).unlink(missing_ok=True)


class _Parser(argparse.ArgumentParser):
    def error(self, message):
        # argparse normally quotes unknown arguments, which may be private paths.
        self.exit(2, "Invalid public summary arguments. Use --help for usage.\n")


def main(argv=None):
    parser = _Parser(prog="python3 -m agentprobe.public_summary", description=__doc__,
                     allow_abbrev=False)
    parser.add_argument("paths", type=Path, nargs="+", metavar="JSONL")
    parser.add_argument("--holdout", type=Path, required=True, help="matching private JSON spec")
    parser.add_argument("--out", type=Path, help="create a new JSON file instead of stdout")
    args = parser.parse_args(argv)
    try:
        summary = public_summary(args.paths, holdout=args.holdout)
        payload = json.dumps(summary, allow_nan=False, indent=2) + "\n"
    except Exception:
        parser.exit(2, "Cannot export summary. Check the Holdout spec and replay inputs.\n")
    try:
        if args.out is None:
            sys.stdout.write(payload)
        else:
            _write_new(args.out, payload)
    except Exception:
        parser.exit(2, "Cannot write summary. Use a new file in a writable directory.\n")


if __name__ == "__main__":
    main()
