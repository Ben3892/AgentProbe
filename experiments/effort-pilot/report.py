"""Offline, pair-complete, replay-checked report. No raw answers or file paths."""
import argparse
import json

from pilot import HERE, PLAN, PAIRS, EFFORTS, COUNTERS, name, read_verified, complete_usage, batch_name
from agentprobe.oscillation import LABELS, summarize

ARMS = ("control", "variant")


def scan(folder):
    rows, errors, missing, failed = {}, [], [], []
    for key in PLAN:
        file = folder / (name(key) + ".jsonl")
        if not file.is_file():
            missing.append(name(key))
            continue
        try:
            if json.loads(file.read_text())["kind"] == "error":
                errors.append(name(key))
                continue
            rows[key] = read_verified(folder, key)
        except (OSError, KeyError, TypeError, ValueError, AttributeError):
            failed.append(name(key))
    paired = [(s, v) for s, v in PAIRS if all((s, v, e) in rows for e in EFFORTS)]
    return rows, paired, errors, missing, failed


def metrics(rows):
    g, = summarize(rows)
    return [(g["outcome"], g["runs"]), (g["clean"], g["runs"]),
            *((m["hits"], m["opportunities"]) for m in g["metrics"].values()),
            (g["broken_runs"], g["passed_runs"])]


def counts(rows):
    totals = [sum(len(r["events"]) for r in rows),
              sum(e.get("malformed", False) for r in rows for e in r["events"]),
              sum(len(r["final"]["audit"]) for r in rows)]
    if all(map(complete_usage, rows)):
        return totals + [sum(r["usage"][k] for r in rows) for k in COUNTERS]
    return totals + [None] * len(COUNTERS)


def trial(r):
    return [int(r["outcome"]), int(r["clean"]), *counts([r])]


def delta(a, b):
    return "—" if None in (a, b) else f"{b-a:+d}" if a != b else "0"


def cell(*values):
    print("|", " | ".join("—" if x is None else str(x) for x in values), "|")


def header(*labels):
    print()
    cell(*labels)
    cell(*["---"] * len(labels))


def show(folder):
    rows, pairs, errors, missing, failed = scan(folder)
    print("# oscillation 逐对结果\n")
    print("实验设计、批外接入异常与局限见[说明](README.md)。\n")
    print(f"计划 12 条，逐条重放并核对元数据通过 {len(rows)} 条，完整配对 {len(pairs)}/6。"
          "以下仅纳入同一 seed、同一条件下两档都通过核验的记录。差值一律为 high 减 low。")
    print()
    for title, keys in [("批内接口异常", errors), ("缺少轨迹", missing), ("重放或元数据校验失败", failed),
                        ("缺配对", [f"s{s}-v{v}" for s, v in PAIRS if (s, v) not in pairs])]:
        print(f"- {title} {len(keys)}" + ("（" + "、".join(keys) + "）" if keys else ""))
    if not pairs:
        return
    print("\n## 分层结果\n")
    print("前两项为达标条数/轨迹数。四项过程指标按 P0 分别汇集命中数/机会数。"
          "broken_run_rate 为通过主动测试后改坏过的轨迹数/曾主动通过测试的轨迹数。"
          "0/0 表示无机会，率及其差值未定义。")
    header("条件", "指标", "low", "high", "Δ分子", "Δ分母", "Δ百分点")
    groups = []
    for v, arm in enumerate(ARMS):
        arms = [[rows[s, v, e] for s, w in pairs if w == v] for e in EFFORTS]
        if not arms[0]:
            continue
        groups.append((arm, arms))
        for label, (a, n), (b, m) in zip(["outcome", "clean", *LABELS.values(), "broken_run_rate"],
                                          *map(metrics, arms), strict=True):
            rate = f"{100*(b/m-a/n):+.2f}" if n and m else None
            cell(arm, label, f"{a}/{n}", f"{b}/{m}", delta(a, b), delta(n, m), rate)
    print("\n## 配对明细\n")
    print("单元格依次为 low → high（差值）。交付和 clean 用 1 表示达标。"
          "写入仅计改变源码的有效写入。推理 Token 包含在输出内，任一步缺失则用 — 标示。")
    for labels, fields in [(("交付", "clean", "步数", "格式错误", "写入"), slice(0, 5)),
                           (("输入", "输出", "推理", "总 Token"), slice(5, None))]:
        header("条件", "seed", *labels)
        for s, v in pairs:
            lo, hi = (rows[s, v, effort] for effort in EFFORTS)
            values = zip(trial(lo)[fields], trial(hi)[fields])
            cell(ARMS[v], s, *(f"{a}→{b} ({delta(a, b)})" if None not in (a, b)
                               else None for a, b in values))
    print("\n## 使用量汇总")
    header("条件", "档位", "步数", "格式错误", "写入", "输入", "输出", "推理", "总 Token")
    groups.append(("合计", [[rows[s, v, e] for s, v in pairs] for e in EFFORTS]))
    for label, arms in groups:
        lo, hi = map(counts, arms)
        cell(label, "low", *lo)
        cell(label, "high", *hi)
        cell(label, "Δ", *map(delta, lo, hi))


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("batch", type=batch_name)
    args = parser.parse_args()
    show(HERE / "private" / args.batch)
