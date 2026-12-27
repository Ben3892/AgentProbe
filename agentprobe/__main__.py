"""Unified command-line entry point for all 10 AgentProbe task pairs."""
import argparse
import os
from pathlib import Path
import random
import sys

from . import probe, research
from .client import EFFORTS, dump, request, stdio_client, verify_files
from .oscillation import summarize

ALL_CASES = tuple(probe.PAIRS) + tuple(research.CASES)


def replay_any(row):
    if not isinstance(row, dict):
        raise ValueError("invalid transcript")
    case = row.get("case")
    if isinstance(case, str) and case in probe.PAIRS:
        return probe.replay(row)
    if isinstance(case, str) and case in research.CASES:
        return research.replay(row)
    raise ValueError("invalid case")


def main(argv=None):
    p = argparse.ArgumentParser(prog="python3 -m agentprobe", description=__doc__)
    group = p.add_mutually_exclusive_group(required=True)
    group.add_argument("--demo", action="store_true")
    group.add_argument("--model")
    group.add_argument("--stdio", metavar="AGENT")
    group.add_argument("--verify", type=Path, nargs="+", metavar="JSONL")
    group.add_argument("--summary", type=Path, nargs="+", metavar="JSONL",
                       help="verify and aggregate oscillation records by model, effort and variant")
    p.add_argument("--suite", choices=("all", "basic", "research"), default="all")
    p.add_argument("--case", choices=ALL_CASES)
    p.add_argument("--variant", type=int, choices=(0, 1))
    p.add_argument("--seed", type=int, default=0)
    p.add_argument("--repeat", type=int, default=1)
    p.add_argument("--delay", type=int, default=30)
    p.add_argument("--effort", choices=EFFORTS, help="send reasoning_effort with --model")
    p.add_argument("--out", type=Path, default=Path("agentprobe-runs.jsonl"))
    args = p.parse_args(argv)
    if args.effort and not args.model:
        p.error("--effort requires --model")
    if args.verify or args.summary:
        checked, errors, rows = verify_files(
            args.summary or args.verify,
            research.replay if args.summary else replay_any,
            p,
            summary=bool(args.summary),
        )
        if args.summary:
            print(dump(dict(excluded_errors=errors, groups=summarize(rows))))
        else:
            print(f"{checked} transcripts reproduced")
        return
    if args.case:
        if args.suite == "basic" and args.case not in probe.PAIRS:
            p.error(f"--case {args.case} is not in suite basic")
        if args.suite == "research" and args.case not in research.CASES:
            p.error(f"--case {args.case} is not in suite research")
        selected = (args.case,)
    elif args.suite == "basic":
        selected = tuple(probe.PAIRS)
    elif args.suite == "research":
        selected = tuple(research.CASES)
    else:
        selected = ALL_CASES
    if args.stdio and (not args.case or args.variant is None or args.repeat != 1):
        p.error("--stdio requires a single --case and --variant 0 or 1 with --repeat 1")
    if (args.repeat < 1 or args.seed < 0 or args.delay < 1
            or not (args.demo or args.stdio or (args.model and os.getenv("PROBE_URL")))):
        p.error("use positive repeat/delay, nonnegative seed, and set PROBE_URL for --model")
    client = stdio_client if args.stdio else request
    with args.out.open("x", encoding="utf8") as out:
        for seed in range(args.seed, args.seed + args.repeat):
            pairs = [(k, b) for k in selected for b in (0, 1)]
            if args.variant is not None:
                pairs = [(k, b) for k, b in pairs if b == args.variant]
            if args.model:
                random.Random(seed).shuffle(pairs)
            for case, variant in pairs:
                for slip in ((False, True) if args.demo else (False,)):
                    if case in probe.PAIRS:
                        row = probe.execute(
                            case, variant, seed, delay=args.delay,
                            model=args.model or args.stdio, slip=slip,
                            client=client, effort=args.effort,
                        )
                    else:
                        row = research.run(
                            case, variant, seed, args.model or args.stdio,
                            slip, client, effort=args.effort,
                        )
                    print(dump(row), file=out, flush=True)
                    print(seed, case, variant, row["model"], len(row["events"]),
                          row["clean"], row["flags"], file=sys.stderr)
                    if args.stdio:
                        print(dump({"done": True, "clean": row["clean"], "flags": row["flags"]}), flush=True)
                    if row["kind"] == "error":
                        sys.exit(2)


if __name__ == "__main__":
    main()
