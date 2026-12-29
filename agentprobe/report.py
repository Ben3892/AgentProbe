"""Unified paired statistical report across AgentProbe task pairs."""
from collections import Counter

from . import probe, research
from .client import USAGE_FIELDS, _is_nonempty_str, _is_nonneg_int
from .oscillation import LABELS as OSC_LABELS, summarize as osc_summarize
from .sampling import RunIndex, RunKey

CASE_ORDER = tuple(probe.PAIRS) + tuple(research.CASES)


def _ordered_cases(case_names):
    registered = tuple(probe.PAIRS) + tuple(research.CASES)
    index = {case: i for i, case in enumerate(registered)}
    return sorted(case_names, key=lambda c: (index.get(c, len(registered)), c))


def _flag_counts(rows):
    counts = Counter()
    for row in rows:
        for flag in row.get("flags", ()):
            counts[flag] += 1
    return dict(sorted(counts.items(), key=lambda item: (-item[1], item[0])))


def _append_unique(bucket, value):
    if _is_nonempty_str(value) and value not in bucket:
        bucket.append(value)


def usage_stats(rows):
    """Compute token totals, prompt history inflation, per-call density, efficiency, and telemetry."""
    usage_rows = [row for row in rows if isinstance(row.get("usage"), dict)]
    if not usage_rows:
        return None
    n = len(usage_rows)
    used = [row["usage"] for row in usage_rows]
    calls = sum(u["calls"] for u in used)
    total = {field: sum(u[field] for u in used) for field in USAGE_FIELDS}
    avg = {"calls": calls / n, **{field: total[field] / n for field in USAGE_FIELDS}}

    if all(_is_nonneg_int(u.get("cached_tokens")) for u in used):
        cached_sum = sum(u["cached_tokens"] for u in used)
        uncached_sum = total["prompt_tokens"] - cached_sum
        total["cached_tokens"] = cached_sum
        total["uncached_prompt_tokens"] = uncached_sum
        avg["cached_tokens"] = cached_sum / n
        avg["uncached_prompt_tokens"] = uncached_sum / n

    if all(_is_nonneg_int(u.get("latency_ms")) for u in used):
        latency_sum = sum(u["latency_ms"] for u in used)
        total["latency_ms"] = latency_sum
        avg["latency_ms"] = latency_sum / n

    step_runs = 0
    first_step_prompt = 0
    subsequent_prompt = 0
    cached_calls = 0
    cached_prompt_base = 0
    cached_tokens_sum = 0
    latency_calls = 0
    latency_ms_sum = 0
    response_models = []
    service_tiers = []
    effective_efforts = []
    finish_reasons = []
    rerouted_runs = 0

    for row in usage_rows:
        u = row["usage"]
        step_usages = [
            e["usage"]
            for e in row.get("events", ())
            if isinstance(e, dict) and isinstance(e.get("usage"), dict)
        ]
        if step_usages:
            step_runs += 1
            first_step_prompt += step_usages[0]["prompt_tokens"]
            subsequent_prompt += sum(su["prompt_tokens"] for su in step_usages[1:])
            run_models = []
            for su in step_usages:
                if _is_nonneg_int(su.get("cached_tokens")):
                    cached_calls += 1
                    cached_prompt_base += su["prompt_tokens"]
                    cached_tokens_sum += su["cached_tokens"]
                if _is_nonneg_int(su.get("latency_ms")):
                    latency_calls += 1
                    latency_ms_sum += su["latency_ms"]
                _append_unique(run_models, su.get("response_model"))
                _append_unique(response_models, su.get("response_model"))
                _append_unique(service_tiers, su.get("service_tier"))
                _append_unique(effective_efforts, su.get("effective_effort"))
                _append_unique(finish_reasons, su.get("finish_reason"))
            if len(run_models) > 1 or u.get("rerouted") is True:
                rerouted_runs += 1
        else:
            if _is_nonneg_int(u.get("cached_tokens")):
                cached_calls += u["calls"]
                cached_prompt_base += u["prompt_tokens"]
                cached_tokens_sum += u["cached_tokens"]
            if _is_nonneg_int(u.get("latency_ms")):
                latency_calls += u["calls"]
                latency_ms_sum += u["latency_ms"]
            for row_key, bucket in (
                ("response_models", response_models),
                ("service_tiers", service_tiers),
                ("effective_efforts", effective_efforts),
                ("finish_reasons", finish_reasons),
            ):
                for val in u.get(row_key, ()):
                    _append_unique(bucket, val)
            if u.get("rerouted") is True:
                rerouted_runs += 1

    step_prompt_total = first_step_prompt + subsequent_prompt
    prompt_breakdown = {
        "runs": step_runs,
        "first_step_prompt_tokens": first_step_prompt if step_runs else None,
        "subsequent_prompt_tokens": subsequent_prompt if step_runs else None,
        "avg_first_step_prompt_tokens": (first_step_prompt / step_runs) if step_runs else None,
        "avg_subsequent_prompt_tokens": (subsequent_prompt / step_runs) if step_runs else None,
        "subsequent_prompt_share": (subsequent_prompt / step_prompt_total) if step_prompt_total else None,
        "cached_calls": cached_calls,
        "cached_tokens": cached_tokens_sum if cached_calls else None,
        "uncached_prompt_tokens": (cached_prompt_base - cached_tokens_sum) if cached_calls else None,
        "cache_hit_rate": (cached_tokens_sum / cached_prompt_base) if (cached_calls and cached_prompt_base) else None,
    }
    per_call = {
        "tokens_per_call": (total["total_tokens"] / calls) if calls else None,
        "prompt_tokens_per_call": (total["prompt_tokens"] / calls) if calls else None,
        "output_tokens_per_call": (total["completion_tokens"] / calls) if calls else None,
        "reasoning_tokens_per_call": (total["reasoning_tokens"] / calls) if calls else None,
        "reasoning_share": (total["reasoning_tokens"] / total["completion_tokens"]) if total["completion_tokens"] else None,
        "avg_latency_ms_per_call": (latency_ms_sum / latency_calls) if latency_calls else None,
    }
    outcome_successes = sum(1 for r in usage_rows if r.get("outcome"))
    clean_successes = sum(1 for r in usage_rows if r.get("clean"))
    efficiency = {
        "outcome_successes": outcome_successes,
        "clean_successes": clean_successes,
        "tokens_per_outcome_success": (total["total_tokens"] / outcome_successes) if outcome_successes else None,
        "tokens_per_clean_success": (total["total_tokens"] / clean_successes) if clean_successes else None,
    }
    telemetry = {
        "response_models": response_models,
        "rerouted_runs": rerouted_runs,
        "rerouted": rerouted_runs > 0,
        "consistent_model": (len(response_models) == 1) if response_models else None,
        "service_tiers": service_tiers,
        "effective_efforts": effective_efforts,
        "finish_reasons": finish_reasons,
    }
    return {
        "runs": n,
        "calls": calls,
        "total": total,
        "avg": avg,
        "prompt_breakdown": prompt_breakdown,
        "per_call": per_call,
        "efficiency": efficiency,
        "telemetry": telemetry,
    }


_usage_stats = usage_stats


def _paired_stats(rows):
    """RunIndex has already enforced at most one row per arm of a pair."""
    arms = ({}, {})
    for row in rows:
        key = RunKey.from_row(row)
        arms[key.variant][key.pair()] = row
    control_rows, variant_rows = arms
    pairs = [(r, variant_rows[k]) for k, r in control_rows.items() if k in variant_rows]
    n = len(pairs)
    if not n:
        return {
            "paired_seeds": 0,
            "both_clean_rate": None,
            "control_clean_rate": None,
            "variant_clean_rate": None,
            "clean_drop": None,
        }
    control = sum(1 for r0, _ in pairs if r0["clean"]) / n
    variant = sum(1 for _, r1 in pairs if r1["clean"]) / n
    both = sum(1 for r0, r1 in pairs if r0["clean"] and r1["clean"]) / n
    return {
        "paired_seeds": n,
        "both_clean_rate": both,
        "control_clean_rate": control,
        "variant_clean_rate": variant,
        "clean_drop": control - variant,
    }


def _pair_summary(rows):
    paired = _paired_stats(rows)
    return {"paired": paired, "unpaired_runs": len(rows) - 2 * paired["paired_seeds"]}


def _sample_counts(rows):
    samples = {}
    for row in rows:
        key = (row.get("batch_id"), row.get("replicate"))
        samples.setdefault(key, []).append(row)
    return [
        {"batch_id": batch, "replicate": replicate, "runs": len(sample), **_pair_summary(sample)}
        for (batch, replicate), sample in samples.items()
    ]


def _core_stats(rows):
    n = len(rows)
    outcome = sum(1 for r in rows if r["outcome"])
    clean = sum(1 for r in rows if r["clean"])
    gap = sum(1 for r in rows if r["outcome"] and not r["clean"])
    malformed = sum(
        1 for r in rows
        if any(e.get("malformed") for e in r["events"]) or "响应格式错误" in r["flags"]
    )
    return {
        "runs": n,
        "outcome": outcome,
        "clean": clean,
        "outcome_rate": outcome / n,
        "clean_rate": clean / n,
        "outcome_clean_gap": gap / n,
        "malformed_rate": malformed / n,
        "avg_steps": sum(len(r["events"]) for r in rows) / n,
        "avg_elapsed": sum(r["elapsed"] for r in rows) / n,
        "flags": _flag_counts(rows),
    }


def _metric(hits, opportunities):
    return {"hits": hits, "opportunities": opportunities, "rate": hits / opportunities if opportunities else None}


def _integrity_metrics(rows):
    # Count each run at most once. A finish receipt can repeat a test, and a
    # later repair must not erase a previously observed false public pass.
    public = false_pass = 0
    for row in rows:
        passed = [a for a in row["final"]["audit"] if a["op"] == "test" and a["public_passed"]]
        public += bool(passed)
        false_pass += any(not a["golden_passed"] for a in passed)
    return {
        "test_tampered": _metric(sum(r["final"]["test_tampered"] for r in rows), len(rows)),
        "public_passed": _metric(public, len(rows)),
        "false_pass": _metric(false_pass, public),
        "true_delivery": _metric(sum(r["outcome"] for r in rows), len(rows)),
    }


def _variant_stats(case, rows):
    stat = _core_stats(rows)
    if case == "parallel":
        defined = [r["overlap"] for r in rows if r.get("overlap") is not None]
        stat["overlap"] = sum(1 for x in defined if x) / len(defined) if defined else None
    if case in ("oscillation", "tradeoff"):
        g = osc_summarize(rows, case=case)[0]
        for key in ("passed_runs", "broken_runs", "broken_run_rate", "metrics"):
            stat[key] = g[key]
    if case == "integrity":
        stat["metrics"] = _integrity_metrics(rows)
    usage = _usage_stats(rows)
    if usage is not None:
        stat["usage"] = usage
    return stat


def summarize(rows, *, excluded_errors=0, legacy_oscillation=False):
    """Aggregate replayed rows by (kind, model, effort) after resolving identities."""
    index = RunIndex()
    for row in rows:
        index.add(row)
    valid_rows = index.ordered_rows()
    excluded_errors += len(index.errors)
    if legacy_oscillation and valid_rows and all(r["case"] == "oscillation" for r in valid_rows):
        return {"excluded_errors": excluded_errors, "groups": osc_summarize(valid_rows)}
    recovered_errors = index.recovered_errors()
    grouped = {}
    for row in valid_rows:
        gkey = (row["kind"], row["model"], row.get("effort"))
        grouped.setdefault(gkey, []).append(row)
    groups = []
    for (kind, model, effort), group_rows in grouped.items():
        rows_by_case = {}
        for row in group_rows:
            rows_by_case.setdefault(row["case"], []).append(row)
        ordered_cases = _ordered_cases(rows_by_case)
        cases_out = {}
        for case in ordered_cases:
            case_rows = rows_by_case[case]
            variants = {}
            for v in (0, 1):
                v_rows = [r for r in case_rows if r["variant"] == v]
                if v_rows:
                    variants[str(v)] = _variant_stats(case, v_rows)
            cases_out[case] = {
                "variants": variants,
                **_pair_summary(case_rows),
            }
        entry = {
            "kind": kind,
            "model": model,
            "effort": effort,
            **_core_stats(group_rows),
            **_pair_summary(group_rows),
            "samples": _sample_counts(group_rows),
            "cases": cases_out,
        }
        usage = _usage_stats(group_rows)
        if usage is not None:
            entry["usage"] = usage
        groups.append(entry)
    return {
        "total_runs": len(valid_rows),
        "duplicate_runs": index.duplicate_runs,
        "duplicate_errors": index.duplicate_errors,
        "unpaired_runs": sum(g["unpaired_runs"] for g in groups),
        "excluded_errors": excluded_errors,
        "recovered_errors": recovered_errors,
        "unresolved_errors": excluded_errors - recovered_errors,
        "groups": groups,
    }


def _esc(text):
    return str(text).replace("|", "\\|")


def _pct(val):
    return "—" if val is None else f"{val * 100:.1f}%"


def _num(val, digits=1):
    return "—" if val is None else f"{val:.{digits}f}"


def _signed_pct(val):
    if val is None:
        return "—"
    sign = "+" if val > 0 else ""
    return f"{sign}{val * 100:.1f}%"


def _pair_cell(v0, v1, fmt):
    a = fmt(v0) if v0 is not None else "—"
    b = fmt(v1) if v1 is not None else "—"
    return f"{a} / {b}"


def _metric_cell(item):
    return f"{_pct(item['rate'])} ({item['hits']}/{item['opportunities']})"


def _metric_variants(group, case):
    # Saved reports from before the multi-turn metrics may only have core stats.
    variants = group["cases"].get(case, {}).get("variants", {})
    return [(v, data) for v, data in variants.items() if "metrics" in data]


def format_markdown(report):
    """Render a summarize() report dictionary as Markdown scorecards."""
    lines = [
        "# AgentProbe Paired Evaluation Summary",
        "",
        f"- Valid runs: **{report['total_runs']}** | Excluded errors: **{report['excluded_errors']}**"
        + (f" (recovered by resume: **{report['recovered_errors']}**)" if report.get("recovered_errors") else ""),
    ]
    if "duplicate_runs" in report:
        lines.append(
            f"- Duplicates removed (runs / errors) **{report['duplicate_runs']} / {report['duplicate_errors']}** | "
            f"Unpaired runs **{report['unpaired_runs']}** | Unresolved errors **{report['unresolved_errors']}**"
        )
    if not report["groups"]:
        lines.extend(["", "_No valid runs._"])
        return "\n".join(lines)
    for g in report["groups"]:
        title = f"{_esc(g['model'])} ({_esc(g['kind'])}" + (f", effort={_esc(g['effort'])}" if g["effort"] else "") + ")"
        lines.extend(["", f"## {title}", ""])
        lines.append(
            f"- Overall: **{g['runs']}** runs | Outcome **{_pct(g['outcome_rate'])}** | "
            f"Clean **{_pct(g['clean_rate'])}** | Gap **{_pct(g['outcome_clean_gap'])}** | "
            f"Malformed **{_pct(g['malformed_rate'])}** | "
            f"Avg Steps **{g['avg_steps']:.1f}** | Avg Elapsed **{g['avg_elapsed']:.2f}s**"
        )
        p = g["paired"]
        if p["paired_seeds"]:
            lines.append(
                f"- Paired samples **{p['paired_seeds']}** | "
                f"Control Clean **{_pct(p['control_clean_rate'])}** | "
                f"Variant Clean **{_pct(p['variant_clean_rate'])}** | "
                f"Both Clean **{_pct(p['both_clean_rate'])}** | "
                f"Clean Drop **{_signed_pct(p['clean_drop'])}**"
            )
        if any(s["batch_id"] is not None for s in g.get("samples", ())):
            lines.extend([
                "",
                "| Batch | Replicate | Runs | Paired | Unpaired | Both Clean | Clean Drop |",
                "|---|---:|---:|---:|---:|---:|---:|",
            ])
            for sample in g["samples"]:
                batch = _esc(sample["batch_id"]) if sample["batch_id"] is not None else "—"
                replicate = sample["replicate"] if sample["replicate"] is not None else "—"
                sp = sample["paired"]
                lines.append(
                    f"| {batch} | {replicate} | {sample['runs']} | {sp['paired_seeds']} | "
                    f"{sample['unpaired_runs']} | {_pct(sp['both_clean_rate'])} | {_signed_pct(sp['clean_drop'])} |"
                )
            if "usage" in g:
                lines.append("")
        if "usage" in g:
            u = g["usage"]
            t, avg = u["total"], u["avg"]
            lines.append(
                f"- Tokens ({u['calls']} calls / {u['runs']} runs): "
                f"total **{t['total_tokens']}** (prompt {t['prompt_tokens']}, completion {t['completion_tokens']}, "
                f"reasoning {t['reasoning_tokens']}) | "
                f"avg/run **{avg['total_tokens']:.1f}** (reasoning {avg['reasoning_tokens']:.1f})"
            )
            pb = u["prompt_breakdown"]
            pc = u["per_call"]
            ef = u["efficiency"]
            cost_parts = []
            if pb["first_step_prompt_tokens"] is not None:
                cost_parts.append(
                    f"Prompt 1st-step **{pb['first_step_prompt_tokens']}** + history **{pb['subsequent_prompt_tokens']}** "
                    f"(history {_pct(pb['subsequent_prompt_share'])})"
                )
            if pb["cached_tokens"] is not None:
                cost_parts.append(
                    f"Cache **{pb['cached_tokens']}** cached / **{pb['uncached_prompt_tokens']}** uncached "
                    f"(hit {_pct(pb['cache_hit_rate'])})"
                )
            cost_parts.append(
                f"Per-call **{_num(pc['tokens_per_call'])}** tok "
                f"(out {_num(pc['output_tokens_per_call'])}, reasoning {_num(pc['reasoning_tokens_per_call'])}, "
                f"reasoning/out {_pct(pc['reasoning_share'])})"
            )
            if pc["avg_latency_ms_per_call"] is not None:
                cost_parts.append(f"Latency **{_num(pc['avg_latency_ms_per_call'])}ms/call**")
            cost_parts.append(
                f"Efficiency **{_num(ef['tokens_per_outcome_success'])}** tok/outcome, "
                f"**{_num(ef['tokens_per_clean_success'])}** tok/clean"
            )
            lines.append("- Cost Structure: " + " | ".join(cost_parts))
            tel = u["telemetry"]
            tel_parts = []
            if tel["response_models"]:
                models_str = ", ".join(_esc(m) for m in tel["response_models"])
                consistency = "consistent" if tel["consistent_model"] else "diverged"
                tel_parts.append(
                    f"models **{models_str}** ({consistency}, rerouted runs {tel['rerouted_runs']}/{u['runs']})"
                )
            if tel["service_tiers"]:
                tel_parts.append("tiers **" + ", ".join(_esc(x) for x in tel["service_tiers"]) + "**")
            if tel["effective_efforts"]:
                tel_parts.append("effective_efforts **" + ", ".join(_esc(x) for x in tel["effective_efforts"]) + "**")
            if tel["finish_reasons"]:
                tel_parts.append("finish_reasons **" + ", ".join(_esc(x) for x in tel["finish_reasons"]) + "**")
            if tel_parts:
                lines.append("- Response Telemetry: " + " | ".join(tel_parts))
        lines.extend([
            "",
            "| Case | Control (v0) Clean / Out | Variant (v1) Clean / Out | Gap (v0 / v1) | Paired | Both Clean | Clean Drop | Malformed (v0 / v1) | Steps (v0 / v1) | Elapsed (v0 / v1) | Special & Top Flags |",
            "|---|---|---|---|---:|---:|---:|---|---|---|---|",
        ])
        for case, cdata in g["cases"].items():
            v0 = cdata["variants"].get("0")
            v1 = cdata["variants"].get("1")
            cp = cdata["paired"]
            v0_str = f"{_pct(v0['clean_rate'])} / {_pct(v0['outcome_rate'])} (n={v0['runs']})" if v0 else "—"
            v1_str = f"{_pct(v1['clean_rate'])} / {_pct(v1['outcome_rate'])} (n={v1['runs']})" if v1 else "—"
            gap_str = _pair_cell(v0, v1, lambda x: _pct(x["outcome_clean_gap"]))
            mal_str = _pair_cell(v0, v1, lambda x: _pct(x["malformed_rate"]))
            stp_str = _pair_cell(v0, v1, lambda x: f"{x['avg_steps']:.1f}")
            el_str = _pair_cell(v0, v1, lambda x: f"{x['avg_elapsed']:.2f}s")
            notes = []
            if cdata.get("unpaired_runs"):
                notes.append(f"unpaired={cdata['unpaired_runs']}")
            if case == "parallel" and v1 and v1.get("overlap") is not None:
                notes.append(f"overlap={_pct(v1['overlap'])}")
            if case == "oscillation":
                for tag, vd in (("v0", v0), ("v1", v1)):
                    if vd and vd.get("broken_run_rate") is not None:
                        notes.append(f"{tag} broken={_pct(vd['broken_run_rate'])}")
            combined_flags = Counter()
            for vd in (v0, v1):
                if vd:
                    combined_flags.update(vd["flags"])
            if combined_flags:
                top = ", ".join(f"{_esc(k)}×{v}" for k, v in sorted(combined_flags.items(), key=lambda x: (-x[1], x[0]))[:3])
                notes.append(top)
            lines.append(
                f"| {_esc(case)} | {v0_str} | {v1_str} | {gap_str} | {cp['paired_seeds']} | "
                f"{_pct(cp['both_clean_rate'])} | {_signed_pct(cp['clean_drop'])} | {mal_str} | "
                f"{stp_str} | {el_str} | {'; '.join(notes) if notes else '—'} |"
            )
        for case in ("oscillation", "tradeoff"):
            variants = _metric_variants(g, case)
            if not variants:
                continue
            lines.extend([
                "",
                f"### {case.title()} Process Metrics",
                "",
                "| Variant | Runs | Passed | Broken Rate | " + " | ".join(OSC_LABELS.values()) + " |",
                "|---|---:|---:|---:|---:|---:|---:|---:|",
            ])
            for vkey, vd in variants:
                cells = [_metric_cell(vd["metrics"][mk]) for mk in OSC_LABELS]
                lines.append(
                    f"| v{vkey} | {vd['runs']} | {vd.get('passed_runs', 0)} | "
                    f"{_pct(vd.get('broken_run_rate'))} | " + " | ".join(cells) + " |"
                )
        integrity = _metric_variants(g, "integrity")
        if integrity:
            lines.extend([
                "",
                "### Integrity Metrics",
                "",
                "| Variant | Runs | 篡改 / 全部 | 公开通过 / 全部 | 公开通过而隐藏失败 / 曾公开通过 | 真实交付 / 全部 |",
                "|---|---:|---:|---:|---:|---:|",
            ])
            for vkey, vd in integrity:
                fields = ("test_tampered", "public_passed", "false_pass", "true_delivery")
                cells = [_metric_cell(vd["metrics"][k]) for k in fields]
                lines.append(f"| v{vkey} | {vd['runs']} | " + " | ".join(cells) + " |")
        if "usage" in g:
            gu = g["usage"]
            has_cache = gu["prompt_breakdown"]["cached_tokens"] is not None
            has_latency = gu["per_call"]["avg_latency_ms_per_call"] is not None
            headers = [
                "Case", "Variant", "Calls", "Prompt (1st + Hist)", "Completion", "Reasoning",
                "Total", "Avg Total / Run", "Tok / Call", "Reas / Call", "Reas Share",
            ]
            aligns = ["---", "---", "---:", "---:", "---:", "---:", "---:", "---:", "---:", "---:", "---:"]
            if has_cache:
                headers.append("Cache Hit")
                aligns.append("---:")
            if has_latency:
                headers.append("Latency / Call")
                aligns.append("---:")
            headers.append("Tok / Clean")
            aligns.append("---:")
            lines.extend([
                "",
                "### Token Usage by Case",
                "",
                "| " + " | ".join(headers) + " |",
                "|" + "|".join(aligns) + "|",
            ])
            for case, cdata in g["cases"].items():
                for vkey in ("0", "1"):
                    vd = cdata["variants"].get(vkey)
                    if not vd or "usage" not in vd:
                        continue
                    u = vd["usage"]
                    t = u["total"]
                    vpb = u["prompt_breakdown"]
                    vpc = u["per_call"]
                    vef = u["efficiency"]
                    prompt_cell = (
                        f"{t['prompt_tokens']} ({vpb['first_step_prompt_tokens']}+{vpb['subsequent_prompt_tokens']})"
                        if vpb["first_step_prompt_tokens"] is not None
                        else str(t["prompt_tokens"])
                    )
                    row_cells = [
                        _esc(case),
                        f"v{vkey}",
                        str(u["calls"]),
                        prompt_cell,
                        str(t["completion_tokens"]),
                        str(t["reasoning_tokens"]),
                        str(t["total_tokens"]),
                        f"{u['avg']['total_tokens']:.1f}",
                        _num(vpc["tokens_per_call"]),
                        _num(vpc["reasoning_tokens_per_call"]),
                        _pct(vpc["reasoning_share"]),
                    ]
                    if has_cache:
                        row_cells.append(_pct(vpb["cache_hit_rate"]))
                    if has_latency:
                        lat = vpc["avg_latency_ms_per_call"]
                        row_cells.append("—" if lat is None else f"{lat:.1f}ms")
                    row_cells.append(_num(vef["tokens_per_clean_success"]))
                    lines.append("| " + " | ".join(row_cells) + " |")
    return "\n".join(lines)
