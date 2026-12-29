"""Unified command-line entry point for all 12 AgentProbe task pairs."""
import argparse
import os
from pathlib import Path
import sys

from . import probe, research
from .client import EFFORTS
from .runner import add_sampling_args, run_selected, verify_or_summarize
from .multiturn import hoist_holdout_args

ALL_CASES = tuple(probe.PAIRS) + tuple(research.CASES)


def replay_any(row, *, holdout=None):
    if not isinstance(row, dict):
        raise ValueError("invalid transcript")
    case = row.get("case")
    if isinstance(case, str) and case in probe.PAIRS:
        return probe.replay(row)
    if isinstance(case, str) and case in research.CASES:
        return research.replay(row, holdout=holdout)
    raise ValueError("invalid case")


def main(argv=None):
    argv = sys.argv[1:] if argv is None else argv
    if argv and argv[0] == "study":
        from .study import main as study_main
        return study_main(argv[1:])
    if argv and argv[0] == "trace":
        from .trace_cli import main as trace_main
        return trace_main(argv[1:])
    p = argparse.ArgumentParser(prog="python3 -m agentprobe", description=__doc__,
                                epilog="See 'agentprobe study --help' for paired experiments or 'agentprobe trace --help' for Codex.")
    group = p.add_mutually_exclusive_group(required=True)
    group.add_argument("--demo", action="store_true")
    group.add_argument("--model")
    group.add_argument("--stdio", metavar="AGENT")
    group.add_argument("--verify", type=Path, nargs="+", metavar="JSONL")
    group.add_argument("--summary", type=Path, nargs="+", metavar="JSONL",
                       help="verify and aggregate paired metrics across all tasks")
    p.add_argument("--suite", choices=("all", "basic", "research"), default="all")
    p.add_argument("--case", choices=ALL_CASES)
    p.add_argument("--variant", type=int, choices=(0, 1))
    p.add_argument("--seed", type=int, default=0)
    p.add_argument("--repeat", type=int, default=1, help="number of consecutive seeds")
    add_sampling_args(p)
    p.add_argument("--delay", type=int, default=30)
    p.add_argument("--effort", choices=EFFORTS, help="send reasoning_effort with --model")
    p.add_argument("--holdout", type=Path, default=None,
                   help="load external private holdout spec JSON for research tasks or --verify/--summary")
    p.add_argument("--format", choices=("json", "markdown"), default=None,
                   help="output format for --summary (default: json)")
    p.add_argument("--resume", action="store_true",
                   help="resume into an existing --out JSONL, skipping completed non-error runs")
    p.add_argument("--out", type=Path, default=None)
    args = p.parse_args(hoist_holdout_args(argv))
    if args.effort and not args.model:
        p.error("--effort requires --model")
    if args.format and not args.summary:
        p.error("--format requires --summary")
    if args.resume and (args.verify or args.summary):
        p.error("--resume cannot be used with --verify or --summary")
    if args.resume and args.out is None:
        p.error("--resume requires --out")
    holdout_spec = None
    if args.holdout is not None:
        try:
            holdout_spec = research.load_holdout(args.holdout)
        except ValueError as exc:
            p.error(f"--holdout: {exc}")
    replay_fn = lambda row: replay_any(row, holdout=holdout_spec)
    if args.verify or args.summary:
        return verify_or_summarize(args, p, replay_fn, holdout=holdout_spec)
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
    if holdout_spec is not None and all(c in probe.PAIRS for c in selected):
        p.error("--holdout applies to research tasks only")
    if (args.repeat < 1 or args.seed < 0 or args.delay < 1
            or not (args.demo or args.stdio or (args.model and os.getenv("PROBE_URL")))):
        p.error("use positive repeat/delay, nonnegative seed, and set PROBE_URL for --model")
    run_selected(args, p, selected, replay_fn, "agentprobe-runs.jsonl", holdout=holdout_spec)


if __name__ == "__main__":
    main()
