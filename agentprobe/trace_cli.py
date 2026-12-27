"""Import a local Codex exec JSONL stream and print a redacted diagnostic report."""
import argparse
import json
from pathlib import Path
import sys

from .codex import read_codex
from .trace import METRICS, diagnose


def _percent(value):
    return f"{value:.1%}" if value is not None else "unknown"


def _evidence(event):
    detail = []
    if event.get("start"):
        detail.append(f"#{event['start']} → #{event['line']}")
    if event.get("operation"):
        detail.append(event["operation"])
    if "exit_code" in event:
        detail.append(f"退出码 {event['exit_code']}")
    if "test" in event:
        t = event["test"]
        detail.append(f"测试 {t['outcome']}（{'推断' if t['basis'] == 'inferred' else '证据不足'}）")
        if t["count"]:
            detail.append(f"{t['count']} 例")
        if t["suite"]:
            detail.append(t["suite"])
    for c in event.get("changes", []):
        detail.append(f"{c['file']} {c['kind']}")
        if c["before"]:
            detail.append(f"{c['before']} → {c['after']}")
    if "decision" in event:
        detail.append(f"{event['snapshot']} {event['decision']}")
    if event.get("issue"):
        detail.append(event["issue"])
    return " · ".join(detail)


def markdown(report):
    lines = ["# Coding Agent 离线轨迹诊断", "",
             "事件编号对应输入文件行号。命中描述观测或推断，不判违规。unknown 不计入命中率分母。"]
    for session in report["sessions"]:
        c = session["coverage"]
        boundary = "首尾齐全" if session["bounded"] else "首尾不全，区间判定为 unknown"
        lines.extend(["", f"## 会话 {session['session']}", "",
                      f"{boundary}。共 {c['events']} 个事件，{c['issues']} 处缺口或告警。"
                      f"调用配对 {c['linked_results']}/{c['calls']}（含外层调用），"
                      f"文件版本覆盖 {c['versioned']}/{c['changes']}，测试结果可判 {c['conclusive']}/{c['tests']}。",
                      "", "项目整体正确性为 unknown。单次测试结果只适用于该次运行。",
                      "", "| 指标 | 命中 | 可评估 | 命中率 | 候选 | 覆盖率 |",
                      "|---|---:|---:|---:|---:|---:|"])
        observations = []
        for key, metric in session["metrics"].items():
            name = METRICS[key][0]
            n = metric["opportunities"]
            hits = metric["hits"] if n else "unknown"
            lines.append(f"| {name} | {hits} | {n} | {_percent(metric['rate'])} | "
                         f"{metric['candidates']} | {_percent(metric['coverage'])} |")
            if metric["reason"]:
                observations.append(f"- **{name}** unknown，{metric['reason']}。")
            for row in metric["observations"]:
                ids = " → ".join(f"#{i}" for i in row["events"])
                result = {"hit": "命中", "miss": "未命中", "unknown": "unknown"}[row["result"]]
                basis = {"observed": "观测", "inferred": "推断", "unknown": "证据不足"}[row["basis"]]
                target = f" {row['file']}" if "file" in row else ""
                observations.append(f"- **{name}**{target} {ids}　{result}（{basis}），{row['reason']}。")
        lines.extend(["", "### 判定依据", "", *observations, "", "### 观测记录", "",
                      "| 行号 | 事件 | 状态 | 脱敏证据 |", "|---:|---|---|---|"])
        for event in session["events"]:
            if not event.get("issue") and not event.get("decision") and event["kind"] != "result":
                continue
            kind = event.get("tool", event["kind"])
            lines.append(f"| #{event['line']} | {kind} | {event.get('status', '')} | {_evidence(event)} |")
    return "\n".join(lines)


def main(argv=None):
    parser = argparse.ArgumentParser(prog="agentprobe trace", description=__doc__)
    parser.add_argument("input", metavar="JSONL", help="one codex exec --json file or - for stdin")
    parser.add_argument("--evidence", type=Path, help="optional trusted agentprobe.evidence.v1 JSON file")
    parser.add_argument("--format", choices=("json", "markdown"), default="json")
    parser.add_argument("--out", type=Path, help="create a new report file instead of stdout")
    args = parser.parse_args(argv)
    try:
        evidence = args.evidence.read_bytes() if args.evidence else None
        if args.input == "-":
            events = read_codex(sys.stdin.buffer, evidence)
        else:
            with Path(args.input).open("rb") as stream:
                events = read_codex(stream, evidence)
    except OSError:
        parser.error("无法读取输入文件或证据文件")
    except ValueError as error:
        parser.error(str(error))
    report = diagnose(events, "codex-exec-json")
    output = markdown(report) if args.format == "markdown" else json.dumps(report, ensure_ascii=False, indent=2)
    if args.out:
        try:
            with args.out.open("x", encoding="utf-8") as stream:
                print(output, file=stream)
        except OSError:
            parser.error("无法新建报告，请检查输出路径及文件是否已存在")
    else:
        print(output)
