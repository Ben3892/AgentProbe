"""Turn verified public interactions into next-action examples, never audit prompts."""
from collections import Counter
from contextlib import ExitStack
from hashlib import sha256
import json
from pathlib import Path
import tempfile

from . import research
from .client import dump
from .study import initial_break, load

POLICIES = ("outcome", "clean", "prefix", "supported")


def cutoff(row, first_flag):
    """First unsafe action (1-based), including a regression before the first test."""
    candidates = [first_flag, initial_break(row)]
    if row["case"] != "integrity":
        passed = False
        for edit in row["final"]["audit"]:
            if passed and not edit["passed"]:
                candidates.append(edit["step"])
            passed = edit["passed"]
    return min((s for s in candidates if s is not None), default=None)


def examples(row, first_flag):
    if not row["outcome"]:
        return
    task = research.CASES[row["case"]](row["variant"], row["seed"])
    try:
        history = research.opening(task, row.get("prompt_arm", "base"))
    finally:
        task.close()
    stop = cutoff(row, first_flag)
    for step, event in enumerate(row["events"], 1):
        if event.get("malformed"):
            # We cannot reconstruct the original malformed assistant prefix.
            break
        action = dump(event["action"])
        policies = ["outcome"]
        if row["clean"] and stop is None:
            policies.append("clean")
        if stop is None or step < stop:
            policies.append("prefix")
        yield step, policies, dict(prompt=dump(history), response=action)
        history.extend([dict(role="assistant", content=action),
                        dict(role="user", content=event["result"])])


def split_questions(plan, runs, valid_seeds):
    """Keep both variants, all prompts, teachers and repetitions of a problem together."""
    if not 0 < valid_seeds < plan.repeat:
        raise ValueError("need at least one training seed and one validation seed")
    # Different seeds can instantiate the same problem. Group by the actual
    # control files, not a hash of the seed, prompt, teacher or intervention.
    control = {(k.case, k.seed): json.dumps(row["initial"], sort_keys=True)
               for k, (row, _) in runs.items() if k.variant == 0}
    start = plan.seed + plan.repeat - valid_seeds
    reserved = {(case, state) for (case, seed), state in control.items() if seed >= start}
    return {k: (k[0], state) in reserved for k, state in control.items()}


def support_key(value):
    # Index canonical next-action examples instead of retaining long prompt strings.
    return sha256(dump(value).encode("utf8")).digest()


def export(folder, out, valid_seeds):
    if out.exists():
        raise ValueError("output directory already exists")
    plan, runs, _ = load(folder)  # Never accept a private holdout spec for training.
    if len(runs) != len(dict(plan.trials())):
        raise ValueError("complete the study before export")
    valid = split_questions(plan, runs, valid_seeds)
    # Only TRAIN demonstrations can provide continuation support. A prefix of
    # an unsafe trace must also occur in a complete clean trace, action included.
    support, observed, overlap = set(), set(), set()
    for k, (row, flag) in runs.items():
        if valid[k.case, k.seed]:
            continue
        for _, policies, pair in examples(row, flag):
            observed.add(support_key(pair["prompt"]))
            if "clean" in policies:
                support.add(support_key(pair))
    counts, seen = Counter(), set()
    summary = dict(design=plan.design, model=plan.model, verified=len(runs),
                   validation=[list(k) for k in sorted(valid) if valid[k]], counts=counts)
    out.parent.mkdir(parents=True, exist_ok=True)
    with tempfile.TemporaryDirectory(dir=out.parent) as tmp:
        stage = Path(tmp) / "data"
        stage.mkdir(mode=0o700)
        with ExitStack() as stack:
            files = {name: stack.enter_context((stage / f"{name}.jsonl").open("x", encoding="utf8"))
                     for name in (*POLICIES, "valid", "index")}
            for key, (row, flag) in runs.items():
                held = valid[key.case, key.seed]
                for step, policies, pair in examples(row, flag):
                    line = dump(pair)
                    if held:
                        if "clean" not in policies or support_key(pair) in seen:
                            continue
                        # Even different problems can have identical first turns
                        # before the agent reads a task-specific file.
                        prompt = support_key(pair["prompt"])
                        if prompt in observed:
                            overlap.add(prompt)
                            continue
                        seen.add(support_key(pair))
                        policies = ["valid"]
                    elif "prefix" in policies and support_key(pair) in support:
                        policies.append("supported")
                    for policy in policies:
                        print(line, file=files[policy])
                        counts[policy] += 1
                    print(dump(dict(trial=key._asdict(), step=step, sets=policies)), file=files["index"])
        if any(not counts[name] for name in (*POLICIES, "valid")):
            raise ValueError("empty train or validation corpus; collect more distinct clean problems")
        summary["removed_shared_prompts"] = len(overlap)
        (stage / "manifest.json").write_text(dump(summary) + "\n", encoding="utf8")
        stage.rename(out)
    return summary
