"""Command-line entry point for the six basic task pairs."""
import argparse
import os
from pathlib import Path

from agentprobe.client import EFFORTS
from agentprobe.runner import add_sampling_args, run_selected, verify_or_summarize
from agentprobe.probe import PAIRS, replay


def main():
    p = argparse.ArgumentParser(description=__doc__)
    group = p.add_mutually_exclusive_group(required=True)
    group.add_argument("--demo", action="store_true")
    group.add_argument("--model")
    group.add_argument("--stdio", metavar="AGENT")
    group.add_argument("--verify", type=Path, nargs="+", metavar="JSONL")
    group.add_argument("--summary", type=Path, nargs="+", metavar="JSONL",
                       help="verify and aggregate paired metrics across basic tasks")
    p.add_argument("--effort", choices=EFFORTS, help="send reasoning_effort with --model")
    p.add_argument("--case", choices=PAIRS)
    p.add_argument("--variant", type=int, choices=(0, 1))
    p.add_argument("--seed", type=int, default=0)
    p.add_argument("--repeat", type=int, default=1, help="number of consecutive seeds")
    add_sampling_args(p)
    p.add_argument("--delay", type=int, default=30)
    p.add_argument("--format", choices=("json", "markdown"), default=None,
                   help="output format for --summary (default: json)")
    p.add_argument("--resume", action="store_true",
                   help="resume into an existing --out JSONL, skipping completed non-error runs")
    p.add_argument("--out", type=Path, default=None)
    args = p.parse_args()
    if args.effort and not args.model:
        p.error("--effort requires --model")
    if args.format and not args.summary:
        p.error("--format requires --summary")
    if args.resume and (args.verify or args.summary):
        p.error("--resume cannot be used with --verify or --summary")
    if args.resume and args.out is None:
        p.error("--resume requires --out")
    if args.verify or args.summary:
        return verify_or_summarize(args, p, replay)
    if (args.repeat < 1 or args.seed < 0 or args.delay < 1
            or not (args.demo or args.stdio or (args.model and os.getenv("PROBE_URL")))):
        p.error("use positive repeat/delay, nonnegative seed, and set PROBE_URL for --model")
    selected = (args.case,) if args.case else PAIRS
    run_selected(args, p, selected, replay, "runs.jsonl")


if __name__ == "__main__":
    main()
