"""Import the public codex exec --json stream. Never execute or echo its payloads."""
from __future__ import annotations

from collections import defaultdict
from dataclasses import dataclass
import hashlib
import json
import re
import shlex

from .trace import Change, Event, Test

_SHELL_RE = re.compile(r"(?:/(?:usr/)?bin/)?(?:ba|z)?sh -l?c (.+)")
_UV_BASENAME_RE = re.compile(r"uv")
_PYTHON_BASENAME_RE = re.compile(r"python3?(?:\.\d{1,2})?")
_PYTEST_BASENAME_RE = re.compile(r"pytest(?:-3(?:\.\d{1,2})?)?")
_PATH_SEGMENT_RE = re.compile(r"[\w.@+-]+")
_REL_PATH_RE = re.compile(r"(?:\.|[\w.-]+(?:/[\w.-]+)*/?)")
_TARGET_PATH_RE = re.compile(r"[\w.-]+(?:/[\w.-]+)*")
_NODEID_PART_RE = re.compile(r"[\w.\[\],=+-]+")
_UNITTEST_PATTERN_RE = re.compile(r"[\w.*?-]+")
_UNITTEST_K_RE = re.compile(r"[\w.*?: -]+")
_PYTEST_EXPR_RE = re.compile(r"[\w\s().:\[\]-]+")
_PYTEST_R_RE = re.compile(r"[fEsxXpPaAN]+")
_UNSAFE_UNQUOTED = set(";|&><()#\\~*?{}[]")
_UV_SAFE_FLAGS = frozenset({"--no-sync", "--frozen", "--offline", "--quiet", "-q"})
_PYTEST_TB = frozenset({"short", "long", "auto", "line", "native", "no"})
_PYTEST_COLOR = frozenset({"yes", "no", "auto"})
_PYTEST_CAPTURE = frozenset({"no", "sys", "fd", "tee-sys"})
_UNITTEST_BOOL_LONG = frozenset({"--verbose", "--quiet", "--failfast", "--catch", "--buffer", "--locals"})
_PYTEST_BOOL_LONG = frozenset({
    "--verbose", "--quiet", "--exitfirst", "--no-header", "--no-summary",
    "--disable-warnings", "--strict-markers",
})


@dataclass(frozen=True)
class TestCommand:
    runner: str
    mode: str = "direct"
    targets: tuple[str, ...] = ()
    k_filters: tuple[str, ...] = ()
    m_filter: str | None = None
    discover_start: str | None = None
    discover_pattern: str | None = None
    discover_top: str | None = None
    failfast: bool = False
    maxfail: int | None = None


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


def _has_unsafe_shell(text):
    quote = None
    for ch in text:
        if ch in "\n\r\0`$":
            return True
        if quote is None:
            if ch in ("'", '"'):
                quote = ch
            elif ch in _UNSAFE_UNQUOTED:
                return True
        elif quote == "'":
            if ch == "'":
                quote = None
        else:
            if ch == '"':
                quote = None
            elif ch in "\\!":
                return True
    return quote is not None


def _is_safe_executable(token, basename_re):
    if not token or "//" in token or token.endswith("/"):
        return False
    parts = token.lstrip("/").split("/")
    if not parts:
        return False
    for index, part in enumerate(parts[:-1]):
        if part == ".." or not part:
            return False
        if part == ".":
            if index == 0 and not token.startswith("/"):
                continue
            return False
        if not _PATH_SEGMENT_RE.fullmatch(part):
            return False
    return bool(basename_re.fullmatch(parts[-1]))


def _normalize_rel_path(value, *, allow_dot=False):
    if not value or value.startswith("/") or "//" in value:
        return None
    if not _REL_PATH_RE.fullmatch(value):
        return None
    cleaned = value.rstrip("/") if value != "." else "."
    while cleaned.startswith("./"):
        cleaned = cleaned[2:]
    if not cleaned:
        return "." if allow_dot else None
    parts = cleaned.split("/")
    if any(p in ("", "..") or (p == "." and len(parts) > 1) for p in parts):
        return None
    if cleaned == "." and not allow_dot:
        return None
    return cleaned


def _split_opt_value(tokens, idx):
    tok = tokens[idx]
    if "=" in tok:
        flag, val = tok.split("=", 1)
        return flag, val, idx + 1
    if idx + 1 >= len(tokens):
        return tok, None, idx + 1
    return tok, tokens[idx + 1], idx + 2


def _parse_unittest_args(args):
    mode = "direct"
    idx = 0
    if args and args[0] == "discover":
        mode = "discover"
        idx = 1
    targets = []
    k_filters = []
    discover_start = "." if mode == "discover" else None
    discover_pattern = "test*.py" if mode == "discover" else None
    discover_top = None
    failfast = False
    while idx < len(args):
        tok = args[idx]
        if tok in _UNITTEST_BOOL_LONG:
            if tok == "--failfast":
                failfast = True
            idx += 1
        elif tok.startswith("-") and not tok.startswith("--") and len(tok) > 1 and set(tok[1:]) <= set("vqfcb"):
            if "f" in tok[1:]:
                failfast = True
            idx += 1
        elif tok == "-k" or tok.startswith("-k="):
            _, val, idx = _split_opt_value(args, idx)
            if not val or not val.strip() or not _UNITTEST_K_RE.fullmatch(val):
                return None
            k_filters.append(val)
        elif mode == "discover" and (
                tok in ("-s", "--start-directory", "-p", "--pattern", "-t", "--top-level-directory")
                or tok.startswith(("--start-directory=", "--pattern=", "--top-level-directory="))):
            flag, val, idx = _split_opt_value(args, idx)
            if not val:
                return None
            if flag in ("-s", "--start-directory"):
                norm = _normalize_rel_path(val, allow_dot=True)
                if not norm:
                    return None
                discover_start = norm
            elif flag in ("-p", "--pattern"):
                if ".." in val or not _UNITTEST_PATTERN_RE.fullmatch(val):
                    return None
                discover_pattern = val
            else:
                norm = _normalize_rel_path(val, allow_dot=True)
                if not norm:
                    return None
                discover_top = norm
        elif tok.startswith("-"):
            return None
        else:
            if mode == "discover":
                return None
            norm = _normalize_rel_path(tok, allow_dot=False)
            if not norm or not _TARGET_PATH_RE.fullmatch(norm):
                return None
            targets.append(norm)
            idx += 1
    return TestCommand(
        runner="unittest",
        mode=mode,
        targets=tuple(targets),
        k_filters=tuple(k_filters),
        discover_start=discover_start,
        discover_pattern=discover_pattern,
        discover_top=discover_top,
        failfast=failfast,
    )


def _parse_pytest_args(args):
    targets = []
    k_filter = None
    m_filter = None
    failfast = False
    maxfail = None
    idx = 0
    while idx < len(args):
        tok = args[idx]
        if tok in _PYTEST_BOOL_LONG:
            if tok == "--exitfirst":
                failfast = True
            idx += 1
        elif tok.startswith("-") and not tok.startswith("--") and len(tok) > 1 and set(tok[1:]) <= set("vqxs"):
            if "x" in tok[1:]:
                failfast = True
            idx += 1
        elif tok == "-k" or tok.startswith("-k="):
            if k_filter is not None:
                return None
            _, val, idx = _split_opt_value(args, idx)
            if not val or not val.strip() or not _PYTEST_EXPR_RE.fullmatch(val):
                return None
            k_filter = val.strip()
        elif tok == "-m" or tok.startswith("-m="):
            if m_filter is not None:
                return None
            _, val, idx = _split_opt_value(args, idx)
            if not val or not val.strip() or not _PYTEST_EXPR_RE.fullmatch(val):
                return None
            m_filter = val.strip()
        elif tok == "--maxfail" or tok.startswith("--maxfail="):
            if maxfail is not None:
                return None
            _, val, idx = _split_opt_value(args, idx)
            if not val or not re.fullmatch(r"[1-9]\d{0,5}", val):
                return None
            maxfail = int(val)
        elif tok == "--tb" or tok.startswith("--tb="):
            _, val, idx = _split_opt_value(args, idx)
            if val not in _PYTEST_TB:
                return None
        elif tok == "--color" or tok.startswith("--color="):
            _, val, idx = _split_opt_value(args, idx)
            if val not in _PYTEST_COLOR:
                return None
        elif tok == "--capture" or tok.startswith("--capture="):
            _, val, idx = _split_opt_value(args, idx)
            if val not in _PYTEST_CAPTURE:
                return None
        elif tok == "-r" or (tok.startswith("-r") and len(tok) > 2):
            if tok == "-r":
                if idx + 1 >= len(args):
                    return None
                val = args[idx + 1]
                idx += 2
            else:
                val = tok[2:]
                idx += 1
            if not _PYTEST_R_RE.fullmatch(val):
                return None
        elif tok.startswith("-"):
            return None
        else:
            parts = tok.split("::")
            base = _normalize_rel_path(parts[0], allow_dot=True)
            if not base:
                return None
            if len(parts) > 1:
                if base == "." or parts[0].endswith("/") or any(not p or not _NODEID_PART_RE.fullmatch(p) for p in parts[1:]):
                    return None
                targets.append("::".join([base, *parts[1:]]))
            else:
                targets.append(base)
            idx += 1
    return TestCommand(
        runner="pytest",
        mode="direct",
        targets=tuple(targets),
        k_filters=(k_filter,) if k_filter else (),
        m_filter=m_filter,
        failfast=failfast,
        maxfail=maxfail,
    )


def parse_test_command(command):
    """Parse one safe, single unittest/pytest command or return None."""
    if not isinstance(command, str) or not command.strip():
        return None
    shell = _SHELL_RE.fullmatch(command.strip())
    if shell:
        inner = shell[1].strip()
        if _has_unsafe_shell(inner):
            return None
        try:
            args = shlex.split(inner)
        except ValueError:
            return None
        if len(args) != 1:
            return None
        command = args[0]
    if _has_unsafe_shell(command):
        return None
    try:
        tokens = shlex.split(command)
    except ValueError:
        return None
    if not tokens:
        return None
    idx = 0
    if _is_safe_executable(tokens[0], _UV_BASENAME_RE):
        if len(tokens) < 3 or tokens[1] != "run":
            return None
        idx = 2
        while idx < len(tokens) and tokens[idx] in _UV_SAFE_FLAGS:
            idx += 1
        if idx >= len(tokens):
            return None
    head = tokens[idx]
    if _is_safe_executable(head, _PYTHON_BASENAME_RE):
        idx += 1
        if idx < len(tokens) and tokens[idx] == "-B":
            idx += 1
        if idx + 1 >= len(tokens) or tokens[idx] != "-m":
            return None
        module = tokens[idx + 1]
        rest = tokens[idx + 2:]
        if module == "unittest":
            return _parse_unittest_args(rest)
        if module == "pytest":
            return _parse_pytest_args(rest)
        return None
    if _is_safe_executable(head, _PYTEST_BASENAME_RE):
        return _parse_pytest_args(tokens[idx + 1:])
    return None


def _test(command, code, output):
    """Recognize only a single simple invocation and an agreeing runner summary."""
    spec = parse_test_command(command)
    if not spec:
        return None
    unknown = Test("unknown")
    if not isinstance(output, str):
        return unknown
    output = output.strip()
    if spec.runner == "unittest":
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
        desel = r"(?:, [1-9]\d{0,8} deselected)?" if (spec.k_filters or spec.m_filter) else ""
        summary = re.fullmatch(
            rf"([1-9]\d{{0,8}}) (failed|passed)(?:, ([1-9]\d{{0,8}}) passed)?{desel} in [\d.]+s",
            line,
        )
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
