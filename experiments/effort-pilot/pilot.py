"""Fixed paired plan. P0 is imported unchanged from this checkout."""
import argparse
import json
import os
from pathlib import Path
import re
import subprocess
import sys

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
sys.path.insert(0, str(ROOT))

from agentprobe import research
from transport import CLI, COUNTERS, EFFORTS, MODEL, Transport, require

PAIRS = [(0, 0), (0, 1), (1, 1), (1, 0), (2, 0), (2, 1)]  # (seed, variant)
PLAN = [(s, v, e) for i, (s, v) in enumerate(PAIRS)
        for e in (EFFORTS if i % 2 == 0 else EFFORTS[::-1])]
MAX_CALLS = 108
MAX_TOKENS = 120_000


def check_tasks():
    for seed, variant in PAIRS:
        t = research.Oscillation(variant, seed)
        try:
            require(t.cap == (11, 14, 6)[seed] and t.limit == 18, "unexpected task")
            require(f"min({t.cap + 1 - variant}," in t.source, "wrong initial bound")
        finally:
            t.close()


def batch_name(value):
    if not re.fullmatch(r"[A-Za-z0-9_-]+", value):
        raise argparse.ArgumentTypeError("invalid batch name")
    return value


def name(key):
    return "s%d-v%d-%s" % key


def read_verified(folder, key):
    file = folder / (name(key) + ".jsonl")
    row = json.loads(file.read_text())
    require(row["kind"] != "error", "error")
    require(row["kind"] == "stdio" and row["model"] == MODEL and row["case"] == "oscillation"
            and (row["seed"], row["variant"], row["effort"]) == key, "wrong record")
    research.replay(row)
    audit = json.loads(file.with_suffix(".json").read_text())
    require((audit["model"], audit["effort"], audit["tier"], audit["cli"])
            == (MODEL, key[-1], "default", CLI) and audit["isolated"] is True
            and set(EFFORTS) <= set(audit["levels"]) and "failure" not in audit,
            "audit mismatch")
    total = dict.fromkeys(COUNTERS, 0)
    for turn, action in zip(audit["turns"], row["events"], strict=True):
        require((turn["model"], turn["effort"]) == (MODEL, key[-1]), "turn mismatch")
        require(turn.get("last") == action.get("usage"), "usage mismatch")
        if total is not None and turn.get("last") is not None:
            total = {k: total[k] + turn["last"][k] for k in COUNTERS}
            require(total == turn["total"], "usage total mismatch")
        else:
            total = None
    return row


def complete_usage(row):
    return row.get("usage", {}).get("calls") == len(row["events"])


def run(folder, stage):
    check_tasks()
    cli = subprocess.check_output(["codex", "--version"], cwd=HERE, text=True).strip()
    require(cli == CLI, "wrong CLI version")
    if stage == "preflight":
        folder.mkdir(parents=True, exist_ok=False)
        rows, todo = [], PLAN[:2]
    else:
        rows = [read_verified(folder, k) for k in PLAN[:2]]
        require(all(map(complete_usage, rows)) and sum(len(r["events"]) for r in rows) <= 22
                and sum(r["usage"]["total_tokens"] for r in rows) <= 20_000, "preflight budget")
        todo = PLAN[2:]
    # Exclusive stage markers prevent concurrent acquisition and implicit resumption.
    (folder / stage).touch(exist_ok=False)
    for key in todo:
        file = folder / (name(key) + ".jsonl")
        require(not file.exists() and not file.with_suffix(".json").exists(), "duplicate trial")
        used_calls = sum(len(r["events"]) for r in rows)
        used_tokens = sum(r["usage"]["total_tokens"] for r in rows)

        def budget():
            turns = client.audit["turns"]
            require(used_calls + len(turns) < MAX_CALLS, "turn budget")
            require(all(t.get("last") is not None for t in turns), "unknown usage")
            require(used_tokens + sum(t["last"]["total_tokens"] for t in turns) < MAX_TOKENS,
                    "token budget")

        s, v, e = key
        with Transport(e, budget) as client:
            row = research.run("oscillation", v, s, model=MODEL, effort=e, client=client)
        if row["kind"] == "api":  # P0 labels every custom callable api, even stdio.
            row["kind"] = "stdio"
        with file.open("x") as f:
            print(json.dumps(row, ensure_ascii=False), file=f)
        with file.with_suffix(".json").open("x") as f:
            print(json.dumps(client.audit, ensure_ascii=False), file=f)
        print(name(key), row["kind"], len(row["events"]), row.get("usage"),
              client.audit.get("failure", ""), flush=True)
        rows.append(read_verified(folder, key))
        require(complete_usage(row), "unknown usage")


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("stage", choices=("preflight", "remaining"))
    ap.add_argument("batch", type=batch_name)
    args = ap.parse_args()
    os.umask(0o077)
    run(HERE / "private" / args.batch, args.stage)
