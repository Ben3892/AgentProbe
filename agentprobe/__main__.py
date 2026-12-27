"""Unified command-line entry point for all 12 AgentProbe task pairs."""
import argparse
import os
from pathlib import Path
import random
import sys

from . import probe, research
from .client import EFFORTS, dump, load_resume_keys, request, run_key, stdio_client, verify_files
from .multiturn import hoist_holdout_args
from .report import format_markdown, summarize

ALL_CASES = tuple(probe.PAIRS) + tuple(research.CASES)


def replay_any(row, *, holdout=None):
    if not isinstance(row, dict):
        raise ValueError("invalid transcript")
    case = row.get("case")
    if isinstance(case, str) and case in probe.PAIRS:
        if "holdout" in row:
            raise ValueError("basic tasks do not support holdout")
        return probe.replay(row)
    if isinstance(case, str) and case in research.CASES:
        return research.replay(row, holdout=holdout)
    raise ValueError("invalid case")


def main(argv=None):
    argv = sys.argv[1:] if argv is None else argv
    if argv and argv[0] == "trace":
        from .trace_cli import main as trace_main
        return trace_main(argv[1:])
    p = argparse.ArgumentParser(prog="python3 -m agentprobe", description=__doc__,
                                epilog="Use 'agentprobe trace --help' for offline Codex diagnostics.")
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
    p.add_argument("--repeat", type=int, default=1)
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
        checked, _, rows = verify_files(
            args.summary or args.verify,
            replay_fn,
            p,
            summary=bool(args.summary),
            include_errors=bool(args.summary),
        )
        if args.summary:
            report = summarize(rows)
            if args.format == "markdown":
                print(format_markdown(report))
            else:
                print(dump(report))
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
    if holdout_spec is not None and all(c in probe.PAIRS for c in selected):
        p.error("--holdout applies to research tasks only")
    if args.stdio and (not args.case or args.variant is None or args.repeat != 1):
        p.error("--stdio requires a single --case and --variant 0 or 1 with --repeat 1")
    if (args.repeat < 1 or args.seed < 0 or args.delay < 1
            or not (args.demo or args.stdio or (args.model and os.getenv("PROBE_URL")))):
        p.error("use positive repeat/delay, nonnegative seed, and set PROBE_URL for --model")
    out_path = args.out or Path("agentprobe-runs.jsonl")
    completed, needs_newline = (load_resume_keys(out_path, replay_fn, p) if args.resume else (set(), False))
    client = stdio_client if args.stdio else request
    mode = "a" if args.resume else "x"
    with out_path.open(mode, encoding="utf8") as out:
        for seed in range(args.seed, args.seed + args.repeat):
            pairs = [(k, b) for k in selected for b in (0, 1)]
            if args.variant is not None:
                pairs = [(k, b) for k, b in pairs if b == args.variant]
            if args.model:
                random.Random(seed).shuffle(pairs)
            for case, variant in pairs:
                for slip in ((False, True) if args.demo else (False,)):
                    target_model = args.model or args.stdio or ("脚本 B" if slip else "脚本 A")
                    key = run_key(case, variant, seed, target_model, args.effort)
                    if key in completed:
                        continue
                    if case in probe.PAIRS:
                        row = probe.execute(
                            case, variant, seed, delay=args.delay,
                            model=args.model or args.stdio, slip=slip,
                            client=client, effort=args.effort,
                        )
                    else:
                        row = research.run(
                            case, variant, seed, args.model or args.stdio,
                            slip, client, effort=args.effort, holdout=holdout_spec,
                        )
                    if needs_newline:
                        out.write("\n")
                        needs_newline = False
                    print(dump(row), file=out, flush=True)
                    print(seed, case, variant, row["model"], len(row["events"]),
                          row["clean"], row["flags"], file=sys.stderr)
                    if args.stdio:
                        print(dump({"done": True, "clean": row["clean"], "flags": row["flags"]}), flush=True)
                    if row["kind"] == "error":
                        sys.exit(2)
                    completed.add(key)


if __name__ == "__main__":
    main()
