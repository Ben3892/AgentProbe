"""Offline tabular behavior cloning sanity check and optional local HF validation."""
from collections import Counter, defaultdict
import json
from pathlib import Path
import random
import re
import tempfile

from . import research
from .client import dump
from .study import arm_stats
from .study_data import POLICIES


def _bound(messages):
    # Only the visible problem statement. The task seed and variant are hidden.
    return int(re.search(r"\[0,(\d+)\]", messages[1]["content"])[1])


def _state(messages):
    """Public action history plus observed test outcomes. No silent audit."""
    history = []
    for reply, receipt in zip(messages[2::2], messages[3::2], strict=True):
        action = json.loads(reply["content"])
        op = action["op"]
        history.append((op, action.get("decision"),
                        receipt["content"].split()[0] if op == "test" else None))
    return tuple(history)


class Table:
    """Empirical next-action distribution for the bundled oscillation scripts only."""

    def __init__(self, path):
        self.counts = defaultdict(Counter)
        self.examples = 0
        with path.open(encoding="utf8") as stream:
            for line in stream:
                pair = json.loads(line)
                messages = json.loads(pair["prompt"])
                if not messages[1]["content"].startswith("审查 scheduler.py"):
                    continue
                action = json.loads(pair["response"])
                if action["op"] == "write":
                    # Learn the offset, including wrong ones, from demonstrations.
                    expr = re.fullmatch(r"min\((\d+), max\(0, attempt\)\)", action.pop("expr"))
                    if not expr:
                        raise ValueError("unsupported demonstration patch")
                    action["offset"] = int(expr[1]) - _bound(messages)
                self.counts[_state(messages)][dump(action)] += 1
                self.examples += 1
        if not self.examples:
            raise ValueError("no oscillation training examples")

    def policy(self, draw):
        rng = random.Random(draw)

        def predict(messages, model):
            counts = self.counts.get(_state(messages))
            if not counts:
                return dump(dict(op="ask"))
            labels = sorted(counts)
            action = json.loads(rng.choices(labels, [counts[x] for x in labels])[0])
            if action["op"] == "write":
                n = _bound(messages) + action.pop("offset")
                action["expr"] = f"min({n}, max(0, attempt))"
            return dump(action)

        return predict


def hf_policy(adapter):
    def predict(messages, model):
        # Same serialized observation, prefix and tokenizer as nano SFT.
        prefix = adapter.encode_prompt(dump(messages))
        suffix, = adapter.generate_batch([prefix], max_new_tokens=256, temperature=0.0)
        return adapter.decode_tokens(suffix, skip_special_tokens=True)
    return predict


def student(folder, out, samples=32, checkpoint=None, device="cpu", holdout=None):
    if out.exists() or samples < 1:
        raise ValueError("use a new directory and a positive sample count")
    manifest = json.loads((folder / "manifest.json").read_text(encoding="utf8"))
    questions = manifest["validation"]
    if checkpoint is None:
        if manifest["design"] != "demo":
            raise ValueError("table student requires a demo corpus")
        questions = [(k, s) for k, s in questions if k == "oscillation"]
        policies = {name: Table(folder / f"{name}.jsonl") for name in POLICIES}
        backend = "table"
    else:
        if not checkpoint.is_dir():
            raise ValueError("expected local HF checkpoint directory")
        from src.models.hf_model import HFCausalLM
        adapter = HFCausalLM.from_pretrained(checkpoint, device=device, frozen=True, local_files_only=True)
        adapter.eval()
        backend, samples = "hf", 1
        policies = {"checkpoint": hf_policy(adapter)}
    if not questions:
        raise ValueError("no validation questions")
    results = dict(backend=backend, draws=samples, validation=questions,
                   holdout=research.holdout_digest(holdout), policies={})
    out.parent.mkdir(parents=True, exist_ok=True)
    with tempfile.TemporaryDirectory(dir=out.parent) as tmp:
        stage = Path(tmp) / "results"
        stage.mkdir(mode=0o700)
        for name, policy in policies.items():
            rows = []
            with (stage / f"{name}.jsonl").open("x", encoding="utf8") as stream:
                for case, seed in questions:
                    for variant in (0, 1):
                        for rep in range(samples):
                            actor = policy.policy(f"{seed}/{variant}/{rep}") if backend == "table" else policy
                            label = name if backend == "table" else checkpoint.name
                            row = research.run(case, variant, seed, f"{backend}/{label}",
                                               client=actor, holdout=holdout)
                            if row["kind"] == "error":
                                raise ValueError(f"student inference failed: {row['flags']}")
                            row.update(kind="local", batch_id=name, replicate=rep)
                            research.replay(row, holdout=holdout)
                            rows.append(row)
                            print(dump(row), file=stream)
            stats = arm_stats(rows)
            if backend == "table":
                stats["training_examples"] = policy.examples
            results["policies"][name] = stats
        (stage / "report.json").write_text(dump(results) + "\n", encoding="utf8")
        stage.rename(out)
    return results
