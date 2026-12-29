"""Common execution, resume and verified reporting for the three task CLIs."""
import random
import sys
from pathlib import Path

from . import probe, research
from .client import dump, load_resume_keys, request, stdio_client, verify_files
from .report import format_markdown, summarize
from .sampling import RunKey, validate_sample


def add_sampling_args(parser):
    parser.add_argument("--batch-id", help="label an independent batch (letters, digits, dot, dash or underscore)")
    parser.add_argument("--replicate", type=int, help="first within-seed replicate number (default 0, requires --batch-id)")
    parser.add_argument("--replicates", type=int, help="samples per seed (default 1, requires --batch-id)")


def _error_check(holdout):
    digest = research.holdout_digest(holdout)

    def check(row):
        expected = digest if row["case"] in research.CASES else None
        if row.get("holdout") != expected:
            raise ValueError("error transcript holdout spec mismatch")

    return check


def verify_or_summarize(args, parser, replay_fn, *, holdout=None, legacy_oscillation=False):
    if any(v is not None for v in (args.batch_id, args.replicate, args.replicates)):
        parser.error("--batch-id, --replicate and --replicates apply only to runs")
    checked, _, rows = verify_files(
        args.summary or args.verify, replay_fn, parser, summary=bool(args.summary),
        include_errors=bool(args.summary), error_check=_error_check(holdout),
    )
    if args.verify:
        print(f"{checked} transcripts reproduced")
        return
    try:
        report = summarize(rows, legacy_oscillation=legacy_oscillation and args.format != "markdown")
    except ValueError as exc:
        parser.error(str(exc))
    print(format_markdown(report) if args.format == "markdown" else dump(report))


def _replicate_range(args, parser):
    if args.batch_id is None and (args.replicate is not None or args.replicates is not None):
        parser.error("--replicate and --replicates require --batch-id")
    start = args.replicate if args.replicate is not None else 0
    count = args.replicates if args.replicates is not None else 1
    if count < 1:
        parser.error("--replicates must be positive")
    if args.batch_id is not None:
        try:
            validate_sample(dict(batch_id=args.batch_id, replicate=start))
        except ValueError as exc:
            parser.error(str(exc))
    if args.stdio and (not args.case or args.variant is None or args.repeat != 1 or count != 1):
        parser.error("--stdio requires a single --case and --variant 0 or 1 with --repeat 1 and --replicates 1")
    return range(start, start + count)


def _schedule(args, selected, replicates, holdout):
    kind = "demo" if args.demo else ("stdio" if args.stdio else "api")
    model = args.model or args.stdio
    digest = research.holdout_digest(holdout)
    for seed in range(args.seed, args.seed + args.repeat):
        pairs = [(k, b) for k in selected for b in (0, 1) if args.variant in (None, b)]
        if args.model:
            random.Random(seed).shuffle(pairs)
        for replicate in replicates:
            for case, variant in pairs:
                basic = case in probe.PAIRS
                for slip in ((False, True) if args.demo else (False,)):
                    key = RunKey(
                        case, variant, seed, model or ("脚本 B" if slip else "脚本 A"), args.effort,
                        kind=kind, delay=args.delay if basic else 0, holdout=None if basic else digest,
                        batch_id=args.batch_id, replicate=replicate if args.batch_id is not None else None,
                    )
                    yield key, slip


def run_selected(args, parser, selected, replay_fn, default_out, *, holdout=None):
    replicates = _replicate_range(args, parser)
    out_path = args.out or Path(default_out)
    completed, needs_newline = (set(), False)
    if args.resume:
        completed, needs_newline = load_resume_keys(
            out_path, replay_fn, parser, error_check=_error_check(holdout),
        )
    client = stdio_client if args.stdio else request
    model = args.model or args.stdio
    with out_path.open("a" if args.resume else "x", encoding="utf8") as out:
        for key, slip in _schedule(args, selected, replicates, holdout):
            if key in completed:
                continue
            if key.case in probe.PAIRS:
                row = probe.execute(key.case, key.variant, key.seed, delay=key.delay, model=model,
                                    slip=slip, client=client, effort=key.effort)
            else:
                row = research.run(key.case, key.variant, key.seed, model, slip, client,
                                   effort=key.effort, holdout=holdout)
            if key.batch_id is not None:
                row.update(batch_id=key.batch_id, replicate=key.replicate)
            if needs_newline:
                out.write("\n")
                needs_newline = False
            print(dump(row), file=out, flush=True)
            label = (key.batch_id, key.replicate) if key.batch_id is not None else ()
            print(key.seed, key.case, key.variant, row["model"], len(row["events"]),
                  row["clean"], row["flags"], *label, file=sys.stderr)
            if args.stdio:
                print(dump({"done": True, "clean": row["clean"], "flags": row["flags"]}), flush=True)
            if row["kind"] == "error":
                sys.exit(2)
            completed.add(key)
