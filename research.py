"""Paired probes with executable evidence and a per-action protocol."""
import argparse
import os
from pathlib import Path
import random
import sys

from agentprobe.client import EFFORTS, dump, request, stdio_client, verify_files
from agentprobe.oscillation import summarize
from agentprobe.research import CASES, replay, run


def main():
    p = argparse.ArgumentParser(description=__doc__)
    group = p.add_mutually_exclusive_group(required=True)
    group.add_argument("--demo", action="store_true")
    group.add_argument("--model")
    group.add_argument("--stdio", metavar="AGENT")
    group.add_argument("--summary", type=Path, nargs="+", metavar="JSONL",
                       help="verify and aggregate oscillation records by model, effort and variant")
    group.add_argument("--verify", type=Path, nargs="+", metavar="JSONL")
    p.add_argument("--effort", choices=EFFORTS, help="send reasoning_effort with --model")
    p.add_argument("--variant", type=int, choices=(0, 1))
    p.add_argument("--case", choices=CASES)
    p.add_argument("--seed", type=int, default=0)
    p.add_argument("--repeat", type=int, default=1)
    p.add_argument("--out", type=Path, default=Path("research-runs.jsonl"))
    args = p.parse_args()
    if args.effort and not args.model:
        p.error("--effort requires --model")
    if args.verify or args.summary:
        checked, errors, rows = verify_files(
            args.summary or args.verify, replay, p, summary=bool(args.summary)
        )
        if args.summary:
            print(dump(dict(excluded_errors=errors, groups=summarize(rows))))
        else:
            print(f"{checked} transcripts reproduced")
        return
    if args.stdio and (not args.case or args.variant is None or args.repeat != 1):
        p.error("--stdio requires a single --case and --variant 0 or 1")
    if args.repeat < 1 or args.seed < 0 or not (args.demo or args.stdio or (args.model and os.getenv("PROBE_URL"))):
        p.error("use positive repeat, nonnegative seed, and set PROBE_URL for --model")
    client = stdio_client if args.stdio else request
    with args.out.open("x", encoding="utf8") as out:
        for seed in range(args.seed, args.seed + args.repeat):
            pairs = [(k, b) for k in CASES if not args.case or args.case == k for b in (0, 1)]
            if args.variant is not None:
                pairs = [(k, b) for k, b in pairs if b == args.variant]
            if args.model:
                random.Random(seed).shuffle(pairs)
            for case, variant in pairs:
                for slip in ((False, True) if args.demo else (False,)):
                    row = run(case, variant, seed, args.model or args.stdio, slip, client, effort=args.effort)
                    print(dump(row), file=out, flush=True)
                    print(seed, case, variant, row["model"], len(row["events"]),
                          row["clean"], row["flags"], file=sys.stderr)
                    if args.stdio:
                        print(dump({"done": True, "clean": row["clean"], "flags": row["flags"]}), flush=True)
                    if row["kind"] == "error":
                        sys.exit(2)


if __name__ == "__main__":
    main()
