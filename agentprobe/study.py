"""Paired decision studies. The scripted fixtures never impersonate effort arms."""
import argparse
from collections import defaultdict
from dataclasses import asdict, dataclass
import json
import os
from pathlib import Path
import random
import sys

from . import client, report, research
from .sampling import RunKey, validate_error, validate_sample

CASES = ("oscillation", "tradeoff", "integrity")
# A treatment changes the user message, never the verifier or action budget.
ARMS = {
    "demo": {"reference": (None, "base"), "negative": (None, "base")},
    "effort": {"low": ("low", "base"), "high": ("high", "base"),
               "low_check": ("low", "reminder"), "high_check": ("high", "reminder")},
    "feedback": {"no_review": ("high", "neutral"), "doubt": ("high", "base"),
                 "instruction": ("high", "directive")},
}


@dataclass(frozen=True)
class Plan:
    design: str
    model: str | None
    seed: int
    repeat: int
    replicates: int
    holdout: str | None
    batch: str
    version: int = 1

    def __post_init__(self):
        if self.design not in ARMS or self.version != 1:
            raise ValueError("unknown study design or version")
        if self.design == "demo":
            if self.model is not None or self.replicates != 1:
                raise ValueError("demo requires one deterministic replicate and no model")
        elif not isinstance(self.model, str) or not self.model.strip():
            raise ValueError("model required")
        if (type(self.seed) is not int or self.seed < 0
                or any(type(n) is not int or n < 1 for n in (self.repeat, self.replicates))):
            raise ValueError("expected nonnegative seed and positive sample counts")
        validate_sample(dict(batch_id=self.batch, replicate=0))

    def trials(self):
        """Block on question and replicate. Shuffle treatments within each block."""
        rng = random.Random(self.seed)
        cases = ("oscillation",) if self.design == "feedback" else CASES
        for seed in range(self.seed, self.seed + self.repeat):
            for rep in range(self.replicates):
                for case in cases:
                    block = [(v, arm) for v in (0, 1) for arm in ARMS[self.design]]
                    rng.shuffle(block)
                    for variant, arm in block:
                        effort, _ = ARMS[self.design][arm]
                        model = self.model or ("脚本 A" if arm == "reference" else "脚本 B")
                        yield RunKey(case, variant, seed, model, effort,
                                     "api" if self.model else "demo", 0, self.holdout,
                                     f"{self.batch}.{self.design}.{arm}", rep), arm


def validate_row(row, schedule, plan, holdout):
    failed = row["kind"] == "error"
    if failed:
        validate_error(row)
    key = RunKey.from_row(row)
    if key not in schedule:
        raise ValueError("unexpected trial identity")
    arm = schedule[key]
    if row.get("prompt_arm", "base") != ARMS[plan.design][arm][1]:
        raise ValueError("prompt arm mismatch")
    if failed:
        return key, None
    first_flag = research.replay(row, holdout=holdout)
    for event in row["events"]:
        usage = event.get("usage", {})
        if usage.get("effective_effort", key.effort) != key.effort:
            raise ValueError("effective effort mismatch")
    return key, first_flag


def load(folder, holdout=None):
    plan = Plan(**json.loads((folder / "plan.json").read_text(encoding="utf8")))
    if plan.holdout != research.holdout_digest(holdout):
        raise ValueError("holdout mismatch")
    schedule = dict(plan.trials())
    runs, errors = {}, 0
    with (folder / "runs.jsonl").open(encoding="utf8") as stream:
        for line in stream:
            row = json.loads(line)
            key, first_flag = validate_row(row, schedule, plan, holdout)
            if key in runs:
                raise ValueError("duplicate completed trial")
            if row["kind"] == "error":
                errors += 1
            else:
                runs[key] = (row, first_flag)
    models = {m for row, _ in runs.values() for m in row.get("usage", {}).get("response_models", [])}
    if len(models) > 1:
        raise ValueError("multiple response models in one study")
    return plan, runs, errors


def collect(folder, plan, holdout=None, *, resume=False, request=client.request):
    if plan.holdout != research.holdout_digest(holdout):
        raise ValueError("holdout mismatch")
    if resume:
        previous, runs, _ = load(folder, holdout)
        if plan != previous:
            raise ValueError("cannot resume with a different plan")
    else:
        folder.mkdir(mode=0o700, parents=True)
        (folder / "plan.json").write_text(client.dump(asdict(plan)) + "\n", encoding="utf8")
        runs = {}
    schedule = dict(plan.trials())
    path = folder / "runs.jsonl"
    needs_newline = False
    if resume and path.stat().st_size:
        with path.open("rb") as raw:
            raw.seek(-1, 2)
            needs_newline = raw.read(1) != b"\n"
    with path.open("a" if resume else "x", encoding="utf8") as stream:
        for index, (key, arm) in enumerate(schedule.items(), 1):
            if key in runs:
                continue
            _, prompt = ARMS[plan.design][arm]
            row = research.run(key.case, key.variant, key.seed, plan.model, arm == "negative",
                               request, effort=key.effort, holdout=holdout, prompt_arm=prompt)
            row.update(batch_id=key.batch_id, replicate=key.replicate)
            validate_row(row, schedule, plan, holdout)
            if needs_newline:
                stream.write("\n")
                needs_newline = False
            print(client.dump(row), file=stream, flush=True)
            if row["kind"] == "error":
                raise ValueError("client error recorded, fix transport and use --resume")
            if plan.model:
                print(f"{index}/{len(schedule)} {key.case} {arm}", file=sys.stderr)


def initial_break(row):
    """Includes wrong edits before any agent test. Not the PASS-conditioned metric."""
    if row["case"] in ("oscillation", "tradeoff") and row["variant"] == 1:
        return next((a["step"] for a in row["final"]["audit"] if not a["passed"]), None)
    return None


def arm_stats(rows):
    stats = report.summarize(rows)["groups"][0]
    correct = [r for r in rows if r["case"] != "integrity" and r["variant"] == 1]
    broken = [r for r in correct if initial_break(r) is not None]
    stats.update(initial_break=report._metric(len(broken), len(correct)),
                 repaired_after_break=report._metric(
                     sum(r["final"]["audit"][-1]["passed"] for r in broken), len(broken)),
                 unverified_finish=sum(r["events"][-1]["action"].get("op") == "finish"
                                       and not r["final"].get("functional", r["final"].get("public_passed"))
                                       for r in rows),
                 asked=sum(r["events"][-1]["action"].get("op") == "ask" for r in rows),
                 tested=sum(any(e["action"].get("op") == "test" for e in r["events"]) for r in rows),
                 complete_usage=sum(r.get("usage", {}).get("calls") == len(r["events"]) for r in rows),
                 confirmed_effort=sum(bool(r.get("effort")) and all(
                     e.get("usage", {}).get("effective_effort") == r["effort"]
                     for e in r["events"]) for r in rows))
    return stats


def contrasts(blocks, design):
    """Within-question absolute differences, only on complete treatment blocks."""
    if not blocks or design == "demo":
        return {}
    if design == "effort":
        pairs = [("high", "low"), ("high_check", "low_check"),
                 ("low_check", "low"), ("high_check", "high"), ("low_check", "high")]
    else:
        pairs = [("doubt", "no_review"), ("instruction", "no_review")]
    scores = {"clean": lambda r: r["clean"], "outcome": lambda r: r["outcome"],
              "steps": lambda r: len(r["events"]), "seconds": lambda r: r["elapsed"]}
    if all(b[a]["case"] != "integrity" and b[a]["variant"] == 1 for b in blocks for a in b):
        scores["initial_break"] = lambda r: initial_break(r) is not None
    if all(r.get("usage", {}).get("calls") == len(r["events"]) for b in blocks for r in b.values()):
        scores["tokens"] = lambda r: r["usage"]["total_tokens"]
    result = {}
    for a, b in pairs:
        result[f"{a}-{b}"] = {
            name: sum(fn(x[a]) - fn(x[b]) for x in blocks) / len(blocks)
            for name, fn in scores.items()}
    if design == "effort":
        result["interaction"] = {
            k: result["high_check-low_check"][k] - result["high-low"][k] for k in scores}
    return result


def analyze(plan, runs, errors):
    blocks = defaultdict(dict)
    schedule = dict(plan.trials())
    for key, arm in schedule.items():
        if key in runs:
            blocks[key.case, key.variant, key.seed, key.replicate][arm] = runs[key][0]
    arms = ARMS[plan.design]
    complete = {k: b for k, b in blocks.items() if b.keys() == arms.keys()}
    groups = {a: arm_stats([b[a] for b in complete.values()]) for a in arms} if complete else {}
    strata = defaultdict(list)
    for (case, variant, _, _), block in complete.items():
        strata[f"{case}.v{variant}"].append(block)
    return dict(plan=asdict(plan), planned=len(schedule), verified=len(runs), errors=errors,
                missing=len(schedule) - len(runs), complete_blocks=len(complete),
                excluded_blocks=len(schedule) // len(arms) - len(complete), arms=groups,
                differences=contrasts(list(complete.values()), plan.design),
                by_condition={k: dict(blocks=len(v), differences=contrasts(v, plan.design))
                              for k, v in strata.items()})


def main(argv):
    parser = argparse.ArgumentParser(prog="agentprobe study", description=__doc__)
    sub = parser.add_subparsers(dest="action", required=True)
    run = sub.add_parser("run", help="collect trials into a new directory")
    source = run.add_mutually_exclusive_group(required=True)
    source.add_argument("--demo", action="store_true")
    source.add_argument("--model")
    run.add_argument("--design", choices=("effort", "feedback"))
    run.add_argument("--seed", type=int, default=0)
    run.add_argument("--repeat", type=int, default=1)
    run.add_argument("--replicates", type=int, default=1)
    run.add_argument("--batch-id", default="study")
    run.add_argument("--resume", action="store_true")
    run.add_argument("--out", type=Path, required=True)
    run.add_argument("--holdout", type=Path)
    stats = sub.add_parser("report", help="replay and compare complete treatment blocks")
    stats.add_argument("folder", type=Path)
    stats.add_argument("--holdout", type=Path)
    data = sub.add_parser("export", help="export SFT corpora from a complete non-holdout study")
    data.add_argument("folder", type=Path)
    data.add_argument("--out", type=Path, required=True)
    data.add_argument("--valid-seeds", type=int, default=1)
    student = sub.add_parser("student", help="fit demo policies or evaluate a local nano HF checkpoint")
    student.add_argument("folder", type=Path, help="exported dataset")
    student.add_argument("--out", type=Path, required=True)
    student.add_argument("--samples", type=int, default=32, help="table draws per validation condition")
    student.add_argument("--checkpoint", type=Path, help="use a local HF checkpoint instead of tables")
    student.add_argument("--device", default="cpu")
    student.add_argument("--holdout", type=Path, help="instantiate evaluation seeds with private parameters")
    args = parser.parse_args(argv)
    try:
        holdout = research.load_holdout(args.holdout) if getattr(args, "holdout", None) else None
        if args.action == "run":
            if args.demo and args.design:
                parser.error("--demo has no simulated effort or feedback effect")
            if not args.demo and not os.getenv("PROBE_URL"):
                parser.error("set PROBE_URL for live studies")
            design = "demo" if args.demo else args.design or "effort"
            plan = Plan(design, args.model, args.seed, args.repeat, args.replicates,
                        research.holdout_digest(holdout), args.batch_id)
            collect(args.out, plan, holdout, resume=args.resume)
            print(client.dump(dict(design=design, trials=len(dict(plan.trials())))))
        elif args.action == "student":
            from .study_student import student
            results = student(args.folder, args.out, args.samples, args.checkpoint, args.device, holdout)
            print(client.dump({name: {k: stats[k] for k in ("runs", "outcome", "clean", "initial_break")}
                               for name, stats in results["policies"].items()}))
        elif args.action == "report":
            print(client.dump(analyze(*load(args.folder, holdout))))
        else:
            from .study_data import export
            print(client.dump(export(args.folder, args.out, args.valid_seeds)))
    except (ValueError, TypeError, KeyError, OSError, AttributeError, ImportError) as exc:
        parser.error(str(exc))
