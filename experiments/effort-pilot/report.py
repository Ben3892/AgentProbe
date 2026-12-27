"""Offline, pair-complete, replay-checked report. No raw answers or file paths."""
import argparse
import json

from pilot import HERE, PLAN, PAIRS, EFFORTS, COUNTERS, name, read_verified, complete_usage, batch_name
from transport import require
from agentprobe.oscillation import LABELS, summarize
from agentprobe.report import usage_stats

ARMS = ("control", "variant")


def verify_extended_audit(folder, key, row):
    """Cross-check optional extended telemetry fields between sidecar audit JSON and transcript."""
    audit = json.loads((folder / (name(key) + ".json")).read_text())
    cached_running = 0
    for turn, action in zip(audit["turns"], row["events"], strict=True):
        usage = action.get("usage")
        if "latency_ms" in turn:
            require(type(turn["latency_ms"]) is int and turn["latency_ms"] >= 0, "invalid turn latency")
            if isinstance(usage, dict) and "latency_ms" in usage:
                require(turn["latency_ms"] == usage["latency_ms"], "latency mismatch")
        if "cached_tokens" in turn:
            require(type(turn["cached_tokens"]) is int and turn["cached_tokens"] >= 0, "invalid turn cached")
            require(isinstance(usage, dict) and turn["cached_tokens"] == usage.get("cached_tokens"),
                    "cached mismatch")
            if "uncached_prompt_tokens" in turn:
                require(turn["uncached_prompt_tokens"] == usage.get("uncached_prompt_tokens"),
                        "uncached mismatch")
            if cached_running is not None:
                cached_running += turn["cached_tokens"]
        else:
            cached_running = None
        if "total_cached_tokens" in turn:
            require(type(turn["total_cached_tokens"]) is int and turn["total_cached_tokens"] >= 0,
                    "invalid total_cached_tokens")
            if cached_running is not None:
                require(turn["total_cached_tokens"] == cached_running, "cached total mismatch")
        for field in ("response_model", "service_tier", "effective_effort", "finish_reason"):
            if field in turn:
                val = turn[field]
                require(isinstance(val, str) and bool(val.strip()), f"invalid turn {field}")
                if isinstance(usage, dict) and field in usage:
                    require(val == usage[field], f"{field} mismatch")
        if "effective_effort" in turn:
            require(turn["effective_effort"] == audit["effort"], "effective effort mismatch")
        if "service_tier" in turn:
            require(turn["service_tier"] == audit["tier"], "service tier mismatch")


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
            row = read_verified(folder, key)
            verify_extended_audit(folder, key, row)
            rows[key] = row
        except (OSError, KeyError, TypeError, ValueError, AttributeError):
            failed.append(name(key))
    paired = [(s, v) for s, v in PAIRS if all((s, v, e) in rows for e in EFFORTS)]
    return rows, paired, errors, missing, failed


def cost_breakdown(rows):
    """Return AgentProbe usage breakdown when every step in every row has complete usage."""
    if not rows or not all(map(complete_usage, rows)):
        return None
    return usage_stats(rows)


def _fmt_num(val, digits=1):
    return "—" if val is None else f"{val:.{digits}f}"


def _fmt_pct(val):
    return "—" if val is None else f"{100 * val:.1f}%"


def _delta_float(a, b, digits=1):
    if None in (a, b):
        return "—"
    diff = b - a
    return f"{diff:+.{digits}f}" if diff != 0 else f"{0:.{digits}f}"


def _delta_pp(a, b):
    if None in (a, b):
        return "—"
    return f"{100 * (b - a):+.1f}pp"


def _breakdown_values(u, *, show_cache, show_latency):
    if u is None:
        n_cols = 9 + (2 if show_cache else 0) + (1 if show_latency else 0)
        return [None] * n_cols
    pb, pc, ef = u["prompt_breakdown"], u["per_call"], u["efficiency"]
    vals = [
        pb["first_step_prompt_tokens"],
        pb["subsequent_prompt_tokens"],
        pb["subsequent_prompt_share"],
        pc["tokens_per_call"],
        pc["output_tokens_per_call"],
        pc["reasoning_tokens_per_call"],
        pc["reasoning_share"],
    ]
    if show_cache:
        vals.extend([pb["cache_hit_rate"], pb["uncached_prompt_tokens"]])
    if show_latency:
        vals.append(pc["avg_latency_ms_per_call"])
    vals.extend([ef["tokens_per_outcome_success"], ef["tokens_per_clean_success"]])
    return vals


def _format_breakdown_row(vals, *, show_cache, show_latency):
    idx = 0
    out = [
        vals[idx],
        vals[idx + 1],
        _fmt_pct(vals[idx + 2]),
        _fmt_num(vals[idx + 3]),
        _fmt_num(vals[idx + 4]),
        _fmt_num(vals[idx + 5]),
        _fmt_pct(vals[idx + 6]),
    ]
    idx += 7
    if show_cache:
        out.extend([_fmt_pct(vals[idx]), vals[idx + 1]])
        idx += 2
    if show_latency:
        out.append(_fmt_num(vals[idx]))
        idx += 1
    out.extend([_fmt_num(vals[idx]), _fmt_num(vals[idx + 1])])
    return out


def _format_breakdown_delta(lo_vals, hi_vals, *, show_cache, show_latency):
    idx = 0
    out = [
        delta(lo_vals[idx], hi_vals[idx]),
        delta(lo_vals[idx + 1], hi_vals[idx + 1]),
        _delta_pp(lo_vals[idx + 2], hi_vals[idx + 2]),
        _delta_float(lo_vals[idx + 3], hi_vals[idx + 3]),
        _delta_float(lo_vals[idx + 4], hi_vals[idx + 4]),
        _delta_float(lo_vals[idx + 5], hi_vals[idx + 5]),
        _delta_pp(lo_vals[idx + 6], hi_vals[idx + 6]),
    ]
    idx += 7
    if show_cache:
        out.extend([_delta_pp(lo_vals[idx], hi_vals[idx]), delta(lo_vals[idx + 1], hi_vals[idx + 1])])
        idx += 2
    if show_latency:
        out.append(_delta_float(lo_vals[idx], hi_vals[idx]))
        idx += 1
    out.extend([
        _delta_float(lo_vals[idx], hi_vals[idx]),
        _delta_float(lo_vals[idx + 1], hi_vals[idx + 1]),
    ])
    return out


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


def show(folder, *, include_cost_breakdown=False):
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
    if not include_cost_breakdown:
        return
    breakdowns = [(label, tuple(map(cost_breakdown, arms))) for label, arms in groups]
    show_cache = any(
        u is not None and u["prompt_breakdown"]["cached_tokens"] is not None
        for _, pair in breakdowns
        for u in pair
    )
    show_latency = any(
        u is not None and u["per_call"]["avg_latency_ms_per_call"] is not None
        for _, pair in breakdowns
        for u in pair
    )
    print("\n## 成本结构拆解\n")
    print("区分首轮基线输入、多步历史累积输入、单步推理密度与单位质量成本。"
          "clean 或 outcome 为 0 时单位成本记为 —，任一步缺失用量时整行记为 —。")
    cols = ["条件", "档位", "首步输入", "多步累积输入", "累积占比", "步均 Token", "步均输出", "步均推理", "推理/输出"]
    if show_cache:
        cols.extend(["缓存命中率", "净未缓存输入"])
    if show_latency:
        cols.append("步均耗时(ms)")
    cols.extend(["单位交付成本", "单位 clean 成本"])
    header(*cols)
    for label, (lo_u, hi_u) in breakdowns:
        lo_vals = _breakdown_values(lo_u, show_cache=show_cache, show_latency=show_latency)
        hi_vals = _breakdown_values(hi_u, show_cache=show_cache, show_latency=show_latency)
        cell(label, "low", *_format_breakdown_row(lo_vals, show_cache=show_cache, show_latency=show_latency))
        cell(label, "high", *_format_breakdown_row(hi_vals, show_cache=show_cache, show_latency=show_latency))
        cell(label, "Δ", *_format_breakdown_delta(lo_vals, hi_vals, show_cache=show_cache, show_latency=show_latency))
    has_telemetry = any(
        u is not None and any(u["telemetry"][k] for k in ("response_models", "service_tiers", "effective_efforts", "finish_reasons"))
        for _, pair in breakdowns
        for u in pair
    )
    if has_telemetry:
        print("\n## 服务端响应元数据")
        header("条件", "档位", "响应模型", "跨步重路由", "服务档", "生效强度", "结束原因")
        for label, (lo_u, hi_u) in breakdowns:
            for eff, u in zip(EFFORTS, (lo_u, hi_u)):
                if u is None:
                    cell(label, eff, None, None, None, None, None)
                    continue
                tel = u["telemetry"]
                cell(
                    label,
                    eff,
                    ", ".join(tel["response_models"]) if tel["response_models"] else None,
                    f"{tel['rerouted_runs']}/{u['runs']}" if tel["response_models"] else None,
                    ", ".join(tel["service_tiers"]) if tel["service_tiers"] else None,
                    ", ".join(tel["effective_efforts"]) if tel["effective_efforts"] else None,
                    ", ".join(tel["finish_reasons"]) if tel["finish_reasons"] else None,
                )


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("batch", type=batch_name)
    parser.add_argument(
        "--cost-breakdown",
        action="store_true",
        help="append cost structure breakdown and server metadata audit tables",
    )
    args = parser.parse_args()
    show(HERE / "private" / args.batch, include_cost_breakdown=args.cost_breakdown)
