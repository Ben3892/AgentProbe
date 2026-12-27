"""Import, capture, or redact Codex exec JSONL streams for offline diagnostics."""
import argparse
import io
import json
from pathlib import Path
import sys

from .codex import read_codex
from .trace import METRICS, diagnose
from .trace_capture import (
    DEFAULT_MAX_FILE_BYTES,
    DEFAULT_MAX_FILES,
    build_codex_command,
    build_codex_env,
    capture_trace,
    redact_trace,
)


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


def _write_new_bytes(path: Path, data: bytes) -> None:
    with path.open("xb") as stream:
        stream.write(data)


def _validate_new_outputs(paths: list[Path], parser, *, workspace: Path | None = None) -> None:
    ws_resolved = workspace.resolve() if workspace is not None else None
    seen: set[Path] = set()
    for path in paths:
        try:
            resolved = path.resolve()
        except OSError:
            parser.error("输出路径无效")
        if resolved in seen:
            parser.error("多个输出参数不能指向同一文件")
        seen.add(resolved)
        if ws_resolved is not None and resolved.is_relative_to(ws_resolved):
            parser.error("输出文件必须位于受控工作区之外")
        if path.exists():
            parser.error("输出文件已存在，拒绝覆盖")
        if not path.parent.exists() or not path.parent.is_dir():
            parser.error("输出目录不存在")


def _emit_report(report, fmt: str, out: Path | None, parser) -> None:
    output = markdown(report) if fmt == "markdown" else json.dumps(report, ensure_ascii=False, indent=2)
    if out:
        try:
            with out.open("x", encoding="utf-8") as stream:
                print(output, file=stream)
        except OSError:
            parser.error("无法新建报告，请检查输出路径及文件是否已存在")
    else:
        print(output)


def _run_capture(option_args: list[str], cmd_args: list[str] | None) -> int:
    parser = argparse.ArgumentParser(
        prog="agentprobe trace --capture",
        description="Run Codex (or an injected JSONL command) in a controlled workspace with live sidecar evidence.",
    )
    parser.add_argument("--capture", action="store_true", required=True)
    parser.add_argument("--workspace", type=Path, required=True, help="controlled workspace directory")
    parser.add_argument("--trace-out", type=Path, required=True, help="new file for raw JSONL stream")
    parser.add_argument("--evidence-out", type=Path, required=True, help="new file for agentprobe.evidence.v1 JSON")
    parser.add_argument("--stderr-out", type=Path, help="optional new file for child stderr")
    parser.add_argument("--redact-trace", type=Path, help="optional new file for redacted JSONL stream")
    parser.add_argument("--redact-evidence", type=Path, help="optional new file for rebound redacted evidence")
    parser.add_argument("--prompt", help="run isolated codex exec --json with this prompt (mutually exclusive with -- CMD)")
    parser.add_argument("--codex-bin", default="codex", help="codex executable name or path (with --prompt)")
    parser.add_argument("--model", help="optional model override for codex exec (with --prompt)")
    parser.add_argument("--effort", help="optional reasoning effort for codex exec (with --prompt)")
    parser.add_argument("--max-files", type=int, default=DEFAULT_MAX_FILES)
    parser.add_argument("--max-file-bytes", type=int, default=DEFAULT_MAX_FILE_BYTES)
    parser.add_argument("--timeout", type=float, help="optional capture timeout in seconds")
    parser.add_argument("--format", choices=("json", "markdown"), default="json")
    parser.add_argument("--out", type=Path, help="create a new report file instead of stdout")
    args = parser.parse_args(option_args)

    if bool(args.prompt) == bool(cmd_args):
        parser.error("请提供 --prompt 或在 -- 后提供子进程命令（二者选一）")
    if cmd_args and (args.model or args.effort or args.codex_bin != "codex"):
        parser.error("--model、--effort、--codex-bin 仅可与 --prompt 一起使用")
    if bool(args.redact_trace) != bool(args.redact_evidence):
        parser.error("--redact-trace 与 --redact-evidence 必须同时提供")
    if args.max_files < 1 or args.max_file_bytes < 1:
        parser.error("--max-files 与 --max-file-bytes 必须为正整数")
    if args.timeout is not None and args.timeout <= 0:
        parser.error("--timeout 必须大于 0")
    if not args.workspace.exists() or not args.workspace.is_dir():
        parser.error("受控工作区目录不存在")

    outputs = [args.trace_out, args.evidence_out]
    for opt in (args.stderr_out, args.redact_trace, args.redact_evidence, args.out):
        if opt is not None:
            outputs.append(opt)
    _validate_new_outputs(outputs, parser, workspace=args.workspace)

    if args.prompt:
        command = build_codex_command(
            args.prompt, codex_bin=args.codex_bin, model=args.model, effort=args.effort
        )
        env = build_codex_env()
    else:
        command = list(cmd_args or [])
        env = None

    try:
        result = capture_trace(
            command,
            args.workspace,
            env=env,
            timeout=args.timeout,
            max_files=args.max_files,
            max_file_bytes=args.max_file_bytes,
        )
    except TimeoutError:
        parser.error("旁路采集子进程超时")
    except OSError:
        parser.error("无法启动旁路采集子进程")

    try:
        _write_new_bytes(args.trace_out, result.trace_bytes)
        _write_new_bytes(args.evidence_out, result.evidence_bytes)
        if args.stderr_out is not None:
            _write_new_bytes(args.stderr_out, result.stderr_bytes)
    except OSError:
        parser.error("无法写入采集输出文件，请检查路径是否已存在")

    try:
        events = read_codex(io.BytesIO(result.trace_bytes), result.evidence_bytes)
    except ValueError as error:
        parser.error(str(error))

    if args.redact_trace is not None and args.redact_evidence is not None:
        try:
            red_trace, red_ev = redact_trace(
                result.trace_bytes, result.evidence_bytes, workspace=args.workspace
            )
            _write_new_bytes(args.redact_trace, red_trace)
            assert red_ev is not None
            _write_new_bytes(args.redact_evidence, red_ev)
        except (OSError, ValueError) as error:
            parser.error(str(error) if isinstance(error, ValueError) else "无法写入脱敏输出文件")

    report = diagnose(events, "codex-exec-json")
    _emit_report(report, args.format, args.out, parser)
    if result.returncode != 0:
        sys.exit(result.returncode)
    return 0


def _run_redact(argv: list[str]) -> int:
    parser = argparse.ArgumentParser(
        prog="agentprobe trace --redact",
        description="Redact a raw Codex JSONL trace 1-to-1 and rebind optional agentprobe.evidence.v1.",
    )
    parser.add_argument("--redact", metavar="JSONL", required=True, help="raw codex exec JSONL file or - for stdin")
    parser.add_argument("--trace-out", type=Path, required=True, help="new file for redacted JSONL stream")
    parser.add_argument("--evidence", type=Path, help="optional raw agentprobe.evidence.v1 JSON file")
    parser.add_argument("--evidence-out", type=Path, help="new file for rebound redacted evidence")
    parser.add_argument("--workspace", type=Path, help="optional workspace root for clean relative paths")
    args = parser.parse_args(argv)

    if bool(args.evidence) != bool(args.evidence_out):
        parser.error("--evidence 与 --evidence-out 必须同时提供")
    outputs = [args.trace_out] + ([args.evidence_out] if args.evidence_out else [])
    _validate_new_outputs(outputs, parser)

    try:
        raw_bytes = sys.stdin.buffer.read() if args.redact == "-" else Path(args.redact).read_bytes()
        raw_evidence = args.evidence.read_bytes() if args.evidence else None
    except OSError:
        parser.error("无法读取输入文件或证据文件")

    try:
        red_trace, red_ev = redact_trace(raw_bytes, raw_evidence, workspace=args.workspace)
    except ValueError as error:
        parser.error(str(error))

    try:
        _write_new_bytes(args.trace_out, red_trace)
        if args.evidence_out is not None and red_ev is not None:
            _write_new_bytes(args.evidence_out, red_ev)
    except OSError:
        parser.error("无法写入脱敏输出文件，请检查路径是否已存在")
    return 0


def main(argv=None):
    argv = list(sys.argv[1:] if argv is None else argv)
    sep = argv.index("--") if "--" in argv else None
    head = argv[:sep] if sep is not None else argv
    tail = argv[sep + 1:] if sep is not None else None

    if "--capture" in head:
        return _run_capture(head, tail)
    if any(arg == "--redact" or arg.startswith("--redact=") for arg in head):
        return _run_redact(argv)

    parser = argparse.ArgumentParser(
        prog="agentprobe trace",
        description=__doc__,
        epilog="Additional modes: 'agentprobe trace --capture --help' and 'agentprobe trace --redact --help'.",
    )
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
    _emit_report(report, args.format, args.out, parser)
