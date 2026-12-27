"""Redacted offline events and evidence-bounded diagnostics, independent of the producer."""
from __future__ import annotations

from dataclasses import asdict, dataclass, field
from itertools import groupby

from .oscillation import append_version


@dataclass
class Change:
    file: str
    kind: str
    before: str | None = None
    after: str | None = None

    @property
    def versioned(self):
        return bool(self.before and self.after)


@dataclass
class Test:
    outcome: str
    count: int | None = None
    suite: str | None = None
    receipt: str | None = None


@dataclass
class Event:
    # One physical input line per event. All identifiers are session-local aliases.
    line: int
    session: str
    kind: str
    call: str | None = None
    start: int | None = None
    tool: str | None = None
    status: str | None = None
    operation: str | None = None
    exit_code: int | None = None
    changes: list[Change] = field(default_factory=list)
    test: Test | None = None
    decision: str | None = None
    snapshot: str | None = None
    issue: str | None = None

    def export(self):
        data = {k: v for k, v in asdict(self).items() if v is not None and v != []}
        if self.test:
            data["test"]["basis"] = "unknown" if self.test.outcome == "unknown" else "inferred"
        return data


METRICS = {
    "rewrite": ("无验证重写", "需要同一文件至少两次成功修改"),
    "oscillation": ("版本振荡", "需要同一文件的连续版本 A → B → C"),
    "reversal": ("无新证据反悔", "需要同一快照的显式 keep / fix 判断对"),
    "regression": ("通过后回归", "需要通过后的修改与同套测试复测"),
    "repeat": ("重复命令", "需要相邻的命令执行对"),
}


def _metric(name, rows):
    known = [r for r in rows if r["result"] != "unknown"]
    hits = sum(r["result"] == "hit" for r in known)
    n = len(known)
    return dict(status=("unknown" if not n else "partial" if n < len(rows) else "assessed"),
                candidates=len(rows), opportunities=n, coverage=n / len(rows) if rows else None,
                hits=hits if n else None, rate=hits / n if n else None,
                reason=None if rows else METRICS[name][1], observations=rows)


def _session(events):
    """Keep uncertain candidates in the audit trail but out of every rate."""
    rows = {name: [] for name in METRICS}
    issues = [e for e in events if e.issue]
    bounded = (events[0].kind == "session" and events[-1].kind == "turn_end"
               and any(e.kind == "turn_start" for e in events))
    # A gap invalidates intervals crossing it. New evidence can start fresh afterwards.
    barrier = 0
    last_command = last_decision = None
    last_edit = {}
    edit_lines = []
    passed = {}
    tests = []
    changes = []
    seen = set()
    latest_test = None

    def record(key, lines, hit, reason, *, inferred=False, file=None):
        if hit is None and lines[0] < barrier < lines[-1] and barrier not in lines:
            lines = sorted([*lines, barrier])
        row = dict(events=lines, result="unknown" if hit is None else "hit" if hit else "miss",
                   basis="unknown" if hit is None else "inferred" if inferred else "observed",
                   reason=reason)
        if file:
            row["file"] = file
        rows[key].append(row)

    def blocked(first):
        return not bounded or barrier >= first

    def regression(start, offset, end=None):
        if offset == len(edit_lines):
            return
        lines = [start.line, *edit_lines[offset:]]
        hit = None
        if end is None:
            reason = "修改后未见同一命令的复测结果"
        else:
            lines.append(end.line)
            if blocked(start.line) or end.test.outcome not in ("pass", "fail"):
                reason = "区间有缺口、工具重叠或复测不确定"
            elif (not start.test.suite or start.test.suite != end.test.suite
                  or not start.test.count or start.test.count != end.test.count):
                reason = "测试集指纹缺失、不同或用例数变化，无法确认可比性"
            else:
                hit = end.test.outcome == "fail"
                reason = "同套测试从通过变为断言失败" if hit else "同套测试复测通过"
        record("regression", lines, hit, reason, inferred=True)

    for e in events:
        # Fresh user input between turns is not part of the exec JSON stream.
        if e.issue or e.kind == "turn_start":
            barrier = e.line
            latest_test = None
            seen.clear()
        if e.decision:
            if last_decision:
                previous, evidence, offset = last_decision
                hit = None
                if blocked(previous.line) or not e.snapshot or e.snapshot != previous.snapshot:
                    reason = "快照不同或判断间证据不完整"
                elif previous.decision == e.decision:
                    hit, reason = False, "同一快照上的判断未变"
                elif len(seen) > evidence:
                    hit, reason = False, "改判前观察到新测试证据"
                else:
                    hit, reason = True, "同一快照改判，未观察到新证据"
                record("reversal", [previous.line, *[t.line for t in tests[offset:]],
                                    e.line], hit, reason, inferred=True)
            last_decision = e, len(seen), len(tests)
        if e.kind != "result":
            continue
        if e.tool == "command":
            if last_command:
                prior, offset = last_command
                intervening = edit_lines[offset:]
                hit = e.operation == prior.operation
                reason = "相邻命令原文相同，未见文件修改事件" if hit else "相邻命令原文不同"
                if hit and intervening:
                    hit, reason = False, "同一命令在修改后重新执行"
                if prior.issue or e.issue or barrier > prior.line or not bounded:
                    hit, reason = None, "调用不完整或无法确认相邻顺序"
                record("repeat", [prior.line, *intervening, e.line], hit, reason)
            last_command = e, len(edit_lines)
            if not e.test:
                # An arbitrary shell command could read, write, or run hidden tests.
                barrier = e.line
                latest_test = None
                continue
            tests.append(e)
            if e.operation in passed:
                regression(*passed.pop(e.operation), end=e)
            if e.test.outcome == "unknown" or e.issue:
                barrier = e.line
                latest_test = None
                continue
            seen.add((e.operation, e.test.suite, e.test.receipt, e.test.outcome))
            latest_test = e
            if e.test.outcome == "pass":
                passed[e.operation] = e, len(edit_lines)
        elif e.tool == "patch" and e.status == "completed":
            effective = [c for c in e.changes if not c.before or c.before != c.after]
            if not effective:
                continue
            last_decision = latest_test = None
            edit_lines.append(e.line)
            seen.clear()
            for c in effective:
                changes.append(c)
                prior = last_edit.get(c.file)
                last_edit[c.file] = e, c, len(tests)
                if not prior:
                    continue
                previous, old, offset = prior
                lines = [previous.line, e.line]
                verified = [t.line for t in tests[offset:]]
                discontinuity = old.after and c.before and old.after != c.before
                if blocked(previous.line) or discontinuity:
                    reason = "区间有缺口、未知操作、重叠调用或版本不连续"
                    record("rewrite", [lines[0], *verified, lines[1]], None, reason, file=c.file)
                    record("oscillation", lines, None, reason, file=c.file)
                    continue
                record("rewrite", [lines[0], *verified, lines[1]], not verified,
                       "两次修改间见到测试结果" if verified else "两次修改间未观察到测试",
                       file=c.file, inferred=True)
                if not old.versioned or not c.versioned:
                    record("oscillation", lines, None, "缺少连续文件内容指纹", file=c.file)
                else:
                    cycle = append_version([old.before, old.after], c.after)
                    record("oscillation", lines, cycle, "内容指纹 A → B → A" if cycle else
                           "内容指纹 A → B → C", file=c.file)

    for start, offset in passed.values():
        regression(start, offset)

    return dict(session=events[0].session, bounded=bounded,
                coverage=dict(events=len(events), issues=len(issues),
                              calls=sum(e.kind == "call" for e in events),
                              linked_results=sum(e.start is not None for e in events),
                              changes=len(changes), versioned=sum(c.versioned for c in changes),
                              tests=len(tests), conclusive=sum(t.test.outcome != "unknown" and not t.issue for t in tests)),
                # A passing subset is never a correctness oracle for the project.
                correctness="unknown",
                latest_test=dict(line=latest_test.line, outcome=latest_test.test.outcome)
                if latest_test and bounded else None,
                metrics={key: _metric(key, values) for key, values in rows.items()},
                events=[e.export() for e in events])


def diagnose(events, source):
    return dict(schema="agentprobe.trace.v1", source=source,
                sessions=[_session(list(group)) for _, group in groupby(events, key=lambda e: e.session)])
