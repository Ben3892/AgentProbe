"""Paired probes with executable evidence and a per-action protocol."""
import argparse
import os
from pathlib import Path
import random
import sys

from agentprobe.client import EFFORTS, dump, load_resume_keys, request, run_key, stdio_client, verify_files
from agentprobe.oscillation import summarize as osc_summarize
from agentprobe.report import format_markdown, summarize as report_summarize
from agentprobe.multiturn import hoist_holdout_args
from agentprobe.research import CASES, load_holdout, replay, run


def main():
    p = argparse.ArgumentParser(description=__doc__)
    group = p.add_mutually_exclusive_group(required=True)
    group.add_argument("--demo", action="store_true")
    group.add_argument("--model")
    group.add_argument("--stdio", metavar="AGENT")
    group.add_argument("--summary", type=Path, nargs="+", metavar="JSONL",
                       help="verify and aggregate research task metrics (oscillation JSON keeps legacy shape)")
    group.add_argument("--verify", type=Path, nargs="+", metavar="JSONL")
    p.add_argument("--effort", choices=EFFORTS, help="send reasoning_effort with --model")
    p.add_argument("--variant", type=int, choices=(0, 1))
    p.add_argument("--case", choices=CASES)
    p.add_argument("--seed", type=int, default=0)
    p.add_argument("--repeat", type=int, default=1)
    p.add_argument("--holdout", type=Path, default=None,
                   help="load external private holdout spec JSON for runs or --verify/--summary")
    p.add_argument("--format", choices=("json", "markdown"), default=None,
                   help="output format for --summary (default: json)")
    p.add_argument("--resume", action="store_true",
                   help="resume into an existing --out JSONL, skipping completed non-error runs")
    p.add_argument("--out", type=Path, default=None)
    args = p.parse_args(hoist_holdout_args(sys.argv[1:]))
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
            holdout_spec = load_holdout(args.holdout)
        except ValueError as exc:
            p.error(f"--holdout: {exc}")
    replay_fn = lambda row: replay(row, holdout=holdout_spec)
    if args.verify or args.summary:
        checked, errors, rows = verify_files(
            args.summary or args.verify,
            replay_fn,
            p,
            summary=bool(args.summary),
            include_errors=bool(args.summary),
        )
        if args.summary:
            valid_rows = [r for r in rows if r.get("kind") != "error"]
            if args.format == "markdown":
                print(format_markdown(report_summarize(rows)))
            elif valid_rows and all(r["case"] == "oscillation" for r in valid_rows):
                print(dump(dict(excluded_errors=errors, groups=osc_summarize(valid_rows))))
            else:
                print(dump(report_summarize(rows)))
        else:
            print(f"{checked} transcripts reproduced")
        return
    if args.stdio and (not args.case or args.variant is None or args.repeat != 1):
        p.error("--stdio requires a single --case and --variant 0 or 1")
    if args.repeat < 1 or args.seed < 0 or not (args.demo or args.stdio or (args.model and os.getenv("PROBE_URL"))):
        p.error("use positive repeat, nonnegative seed, and set PROBE_URL for --model")
    out_path = args.out or Path("research-runs.jsonl")
    completed, needs_newline = (load_resume_keys(out_path, replay_fn, p) if args.resume else (set(), False))
    client = stdio_client if args.stdio else request
    mode = "a" if args.resume else "x"
    with out_path.open(mode, encoding="utf8") as out:
        for seed in range(args.seed, args.seed + args.repeat):
            pairs = [(k, b) for k in CASES if not args.case or args.case == k for b in (0, 1)]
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
                    row = run(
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
