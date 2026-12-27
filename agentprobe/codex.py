"""Import the public codex exec --json stream. Never execute or echo its payloads."""
from __future__ import annotations

from collections import defaultdict
import hashlib
import json
import re
import shlex

from .trace import Change, Event, Test


def _require(condition):
    if not condition:
        raise ValueError("invalid structure")


def _object(pairs):
    obj = dict(pairs)
    _require(len(pairs) == len(obj))
    return obj


def _decode(raw):
    obj = json.loads(raw.decode("utf-8"), object_pairs_hook=_object,
                     parse_constant=lambda _: _require(False))
    _require(isinstance(obj, dict))
    return obj


def _string(value):
    _require(isinstance(value, str) and value.strip())
    value.encode("utf-8")
    return value


def _test(command, code, output):
    """Recognize only a single simple invocation and an agreeing runner summary."""
    shell = re.fullmatch(r"(?:/(?:usr/)?bin/)?(?:ba|z)?sh -l?c (.+)", command)
    if shell:
        try:
            args = shlex.split(shell[1])
        except ValueError:
            return None
        if len(args) != 1:
            return None
        command = args[0]
    match = re.fullmatch(r"(?:(python3?(?:\.\d+)?) -m )?(unittest|pytest)(?: +[\w./:=+-]+)* *", command)
    if not match or (match[2] == "unittest" and not match[1]):
        return None
    unknown = Test("unknown")
    if not isinstance(output, str):
        return unknown
    output = output.strip()
    if match[2] == "unittest":
        summary = re.search(r"(?m)^Ran ([1-9]\d{0,8}) tests? in [\d.]+s\s+"
                            r"(OK|FAILED \(failures=([1-9]\d{0,8})\))\Z", output)
        if summary:
            count = int(summary[1])
            if code == 0 and summary[2] == "OK":
                return Test("pass", count)
            if code == 1 and summary[3] and int(summary[3]) <= count and "\nFAIL: " in "\n" + output:
                return Test("fail", count)
    else:
        line = output.splitlines()[-1].strip("= ") if output else ""
        summary = re.fullmatch(r"([1-9]\d{0,8}) (failed|passed)(?:, ([1-9]\d{0,8}) passed)? in [\d.]+s", line)
        if summary:
            if code == 0 and summary[2] == "passed" and not summary[3]:
                return Test("pass", int(summary[1]))
            if code == 1 and summary[2] == "failed" and re.search(r"(?m)^E +(?:assert\b|AssertionError)", output):
                return Test("fail", int(summary[1]) + int(summary[3] or 0))
    return unknown


class _Adapter:
    def __init__(self, session):
        self.session = session
        self.aliases = defaultdict(dict)
        self.pending = {}
        self.used = set()
        self.in_turn = False
        self.wrapped = set()

    def alias(self, prefix, value):
        table = self.aliases[prefix]
        return table.setdefault(_string(value), f"{prefix}{len(table) + 1}")

    def fingerprint(self, prefix, value):
        _require(re.fullmatch("[a-f0-9]{64}", _string(value)))
        return self.alias(prefix, value)

    def annotate(self, e, facts):
        _require(isinstance(facts, dict))
        if e.kind == "message":
            _require(set(facts) == {"decision", "snapshot"} and facts["decision"] in ("keep", "fix"))
            e.decision = facts["decision"]
            e.snapshot = self.fingerprint("snapshot", facts["snapshot"])
        elif e.kind == "result" and e.test:
            _require(set(facts) == {"suite"})
            e.test.suite = self.fingerprint("suite", facts["suite"])
        else:
            _require(e.kind == "result" and e.tool == "patch" and e.status == "completed")
            _require(set(facts) == {"versions"} and isinstance(facts["versions"], list)
                     and len(facts["versions"]) == len(e.changes))
            for change, pair in zip(e.changes, facts["versions"]):
                _require(isinstance(pair, list) and len(pair) == 2)
                change.before, change.after = (self.fingerprint("v", part) for part in pair)

    def parse(self, row, line):
        kind = _string(row.get("type"))
        e = Event(line, self.session, "gap")
        if kind == "thread.started":
            _string(row.get("thread_id"))
            e.kind = "session"
        elif kind == "turn.started":
            e.kind = "turn_start"
            if self.in_turn:
                e.issue = "上一轮未闭合"
                self.close()
            self.in_turn = True
        elif kind in ("turn.completed", "turn.failed"):
            e.kind = "turn_end" if kind == "turn.completed" else "turn_failed"
            if not self.in_turn or kind == "turn.failed":
                e.issue = "缺少轮次开始或轮次失败"
            self.close()
        elif kind == "error":
            e.issue = "流报告错误"
        elif kind in ("item.started", "item.updated", "item.completed"):
            self.item(e, kind, row.get("item"))
            if not self.in_turn:
                e.issue = "事件在轮次之外"
        else:
            e.issue = "不支持的事件类型"
        return e

    def item(self, e, phase, item):
        _require(isinstance(item, dict))
        name = _string(item.get("type"))
        item_id = _string(item.get("id"))
        if name in ("agent_message", "reasoning", "todo_list", "error"):
            e.kind = "message" if name == "agent_message" and phase == "item.completed" else "note"
            if name == "error":
                e.issue = "工具流警告或错误"
            return
        e.kind = {"item.started": "call", "item.completed": "result", "item.updated": "update"}[phase]
        e.call = self.alias("c", item_id)
        if name == "tool_call" and item.get("tool") == "exec":
            e.tool = "wrapper"
        elif name in ("command_execution", "file_change"):
            e.tool = "command" if name == "command_execution" else "patch"
            status = item.get("status")
            _require(status in (("completed", "failed", "declined") if e.kind == "result" else ("in_progress",)))
            e.status = status
            if e.tool == "command":
                command = _string(item.get("command"))
                e.operation = self.alias("op", command)
                if e.kind == "result":
                    code = item.get("exit_code")
                    if type(code) is int and -2**31 <= code < 2**31 and (status, code == 0) in (
                            ("completed", True), ("failed", False)):
                        e.exit_code = code
                    else:
                        e.issue = "退出码缺失或状态矛盾"
                    output = item.get("aggregated_output")
                    e.test = _test(command, e.exit_code, output)
                    if e.test and e.test.outcome != "unknown":
                        # Compare receipts locally without storing the underlying output.
                        e.test.receipt = self.alias("r", hashlib.sha256(output.encode()).hexdigest())
            else:
                changes = item.get("changes")
                _require(isinstance(changes, list) and changes)
                for c in changes:
                    _require(isinstance(c, dict) and c.get("kind") in ("update", "add", "delete"))
                    e.changes.append(Change(self.alias("f", c.get("path")), c["kind"]))
                _require(len({c.file for c in e.changes}) == len(changes))
                if status in ("failed", "declined"):
                    e.issue = "补丁未成功"
        else:
            e.tool = "opaque"
            e.issue = "未解析的工具"
        self.link(e)

    def link(self, e):
        if e.kind == "call":
            if e.call in self.used:
                e.issue = "重复调用编号"
                if e.call in self.pending:
                    self.pending[e.call].issue = e.issue
                return
            self.used.add(e.call)
            for active in self.pending.values():
                if active.tool == "wrapper" and e.tool in ("command", "patch"):
                    self.wrapped.add(active.call)
                elif active.tool != "wrapper" and e.tool != "wrapper":
                    active.issue = e.issue = "并发工具的顺序不确定"
            self.pending[e.call] = e
        elif e.kind == "update":
            if e.call not in self.pending or self.pending[e.call].tool != e.tool:
                e.issue = "缺少匹配的工具开始事件"
        else:
            start = self.pending.pop(e.call, None)
            if not start or (start.tool, start.operation, start.changes) != (e.tool, e.operation, e.changes):
                e.issue = "缺少匹配的工具开始事件"
            else:
                e.start = start.line
                e.issue = e.issue or start.issue
            if e.tool == "wrapper" and e.call not in self.wrapped:
                e.issue = "缺少具体工具事件"

    def close(self):
        for start in self.pending.values():
            start.issue = "缺少工具结果"
        self.pending.clear()
        self.in_turn = False


def read_codex(lines, evidence=None):
    """Read bytes from one JSONL file. Sidecar facts must bind to its exact bytes."""
    annotations = {}
    digest = hashlib.sha256()
    if evidence is not None:
        try:
            facts = _decode(evidence)
            _require(set(facts) == {"schema", "trace_sha256", "events"} and
                     facts["schema"] == "agentprobe.evidence.v1" and isinstance(facts["events"], dict))
            annotations = facts["events"]
        except (ValueError, RecursionError):
            raise ValueError("证据文件格式错误") from None
    events = []
    adapter = _Adapter("s1")
    session = 1
    for line, raw in enumerate(lines, 1):
        digest.update(raw)
        if not raw.strip():
            continue
        try:
            row = _decode(raw)
            if row.get("type") == "thread.started" and events:
                adapter.close()
                session += 1
                adapter = _Adapter(f"s{session}")
            e = adapter.parse(row, line)
        except (ValueError, RecursionError):
            e = Event(line, adapter.session, "gap", issue="损坏的 JSON 或事件结构")
        if e.issue:
            for active in adapter.pending.values():
                active.issue = active.issue or "调用期间观测不完整"
        if str(line) in annotations:
            try:
                adapter.annotate(e, annotations.pop(str(line)))
            except ValueError:
                raise ValueError(f"证据与第 {line} 行不匹配") from None
        events.append(e)
    adapter.close()
    if evidence is not None and (annotations or facts["trace_sha256"] != digest.hexdigest()):
        raise ValueError("证据行号或轨迹摘要不匹配")
    if not any(e.kind != "gap" for e in events):
        raise ValueError("没有可识别的 Codex 事件")
    return events
