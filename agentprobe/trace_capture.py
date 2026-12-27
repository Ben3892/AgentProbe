"""Live sidecar evidence collector and trace redactor for controlled Codex runs."""
from __future__ import annotations

from dataclasses import dataclass
import fnmatch
import hashlib
import io
import json
import os
from pathlib import Path
import re
import selectors
import shlex
import stat
import subprocess
import tempfile
import time

from .codex import TestCommand, _Adapter, _decode, _normalize_rel_path, _test, parse_test_command, read_codex
from .trace import diagnose

EVIDENCE_SCHEMA = "agentprobe.evidence.v1"
DEFAULT_MAX_FILES = 1000
DEFAULT_MAX_FILE_BYTES = 2 * 1024 * 1024
DEFAULT_MAX_TOTAL_BYTES = 32 * 1024 * 1024

IGNORED_DIRS = frozenset({
    ".git", "__pycache__", ".pytest_cache", ".mypy_cache", ".ruff_cache",
    ".tox", ".nox", ".venv", "venv", "node_modules", ".hg", ".svn",
})
IGNORED_FILES = frozenset({".DS_Store", ".coverage"})
IGNORED_SUFFIXES = (".pyc", ".pyo")
PYTEST_CONFIG_FILES = frozenset({"pytest.ini", "pyproject.toml", "setup.cfg", "tox.ini"})

_DECISION_LINE_RE = re.compile(r"[ \t]*AGENTPROBE_DECISION:[ \t]*(keep|fix)[ \t]*")
_DECISION_ANY_RE = re.compile(r"[ \t]*AGENTPROBE_DECISION:")
_FENCE_RE = re.compile(r"[ \t]*(`{3,}|~{3,})")
_SAFE_OPAQUE_TYPE_RE = re.compile(r"[\w.-]+")


@dataclass(frozen=True)
class WorkspaceSnapshot:
    complete: bool
    files: dict[str, str]
    tree_sha256: str | None
    reason: str | None = None


@dataclass
class _ActiveCall:
    call_id: str
    tool: str
    command: str | None = None
    changes: tuple[tuple[str, str], ...] | None = None
    before_snap: WorkspaceSnapshot | None = None
    start_snap: WorkspaceSnapshot | None = None
    before_tainted: bool = False
    tainted: bool = False


@dataclass(frozen=True)
class CaptureResult:
    returncode: int
    trace_bytes: bytes
    evidence_bytes: bytes
    stderr_bytes: bytes


def _hash_tree(files: dict[str, str]) -> str:
    digest = hashlib.sha256()
    digest.update(b"agentprobe.snapshot.v1\n")
    for rel_path in sorted(files):
        digest.update(rel_path.encode("utf-8"))
        digest.update(b"\0")
        digest.update(files[rel_path].encode("ascii"))
        digest.update(b"\n")
    return digest.hexdigest()


def scan_workspace(
    workspace: str | Path,
    *,
    max_files: int = DEFAULT_MAX_FILES,
    max_file_bytes: int = DEFAULT_MAX_FILE_BYTES,
    max_total_bytes: int = DEFAULT_MAX_TOTAL_BYTES,
) -> WorkspaceSnapshot:
    """Read-only hash scan of regular files under a controlled workspace."""
    try:
        root = Path(workspace).resolve()
        if not root.is_dir():
            return WorkspaceSnapshot(False, {}, None, "workspace not found")
    except OSError:
        return WorkspaceSnapshot(False, {}, None, "workspace unreadable")

    files: dict[str, str] = {}
    total_bytes = 0
    stack: list[tuple[Path, str]] = [(root, "")]
    try:
        while stack:
            current_dir, prefix = stack.pop()
            with os.scandir(current_dir) as entries:
                for entry in entries:
                    name = entry.name
                    rel = f"{prefix}/{name}" if prefix else name
                    if entry.is_symlink():
                        continue
                    if entry.is_dir(follow_symlinks=False):
                        if name not in IGNORED_DIRS:
                            stack.append((Path(entry.path), rel))
                        continue
                    if (
                        name in IGNORED_FILES
                        or name.startswith(".coverage.")
                        or name.endswith(IGNORED_SUFFIXES)
                    ):
                        continue
                    st = entry.stat(follow_symlinks=False)
                    if not stat.S_ISREG(st.st_mode):
                        continue
                    if len(files) >= max_files:
                        return WorkspaceSnapshot(False, {}, None, "file count limit exceeded")
                    if st.st_size > max_file_bytes or total_bytes + st.st_size > max_total_bytes:
                        return WorkspaceSnapshot(False, {}, None, "size limit exceeded")
                    file_digest = hashlib.sha256()
                    read_bytes = 0
                    with open(entry.path, "rb") as stream:
                        while chunk := stream.read(65536):
                            read_bytes += len(chunk)
                            total_bytes += len(chunk)
                            if read_bytes > max_file_bytes or total_bytes > max_total_bytes:
                                return WorkspaceSnapshot(False, {}, None, "size limit exceeded")
                            file_digest.update(chunk)
                    files[rel] = file_digest.hexdigest()
    except OSError:
        return WorkspaceSnapshot(False, {}, None, "scan error")

    return WorkspaceSnapshot(True, files, _hash_tree(files))


def _resolve_workspace_relpath(
    root_resolved: Path,
    raw_path: str,
    *,
    root_raw: Path | None = None,
    check_symlinks: bool = True,
) -> str | None:
    if not isinstance(raw_path, str) or not raw_path.strip() or "\0" in raw_path:
        return None
    raw = Path(raw_path)
    rel: Path | None = None
    if not raw.is_absolute():
        parts = raw.parts
        if any(p == ".." for p in parts):
            return None
        candidate = root_resolved / raw
        try:
            rel = candidate.relative_to(root_resolved)
        except ValueError:
            return None
    else:
        for base in (root_resolved, root_raw):
            if base is None:
                continue
            try:
                rel = raw.relative_to(base)
                break
            except ValueError:
                pass
        if rel is None:
            try:
                resolved_target = raw.resolve()
                rel = resolved_target.relative_to(root_resolved)
            except (OSError, ValueError):
                return None
        if any(p == ".." for p in rel.parts):
            return None

    rel_parts = [p for p in rel.parts if p not in ("", ".")]
    if not rel_parts or any(p in IGNORED_DIRS for p in rel_parts[:-1]):
        return None
    if check_symlinks:
        probe = root_resolved
        for part in rel_parts:
            probe = probe / part
            try:
                if probe.is_symlink():
                    return None
            except OSError:
                return None
    return "/".join(rel_parts)


def parse_decision_marker(text: object) -> str | None:
    """Return 'keep' or 'fix' only for one standalone explicit marker line."""
    if not isinstance(text, str):
        return None
    fence: tuple[str, int] | None = None
    found: list[str] = []
    for line in text.splitlines():
        m_fence = _FENCE_RE.match(line)
        if m_fence:
            ch = m_fence[1][0]
            if fence is None:
                fence = (ch, len(m_fence[1]))
            elif ch == fence[0] and len(m_fence[1]) >= fence[1]:
                fence = None
            continue
        if fence is not None:
            continue
        if _DECISION_ANY_RE.match(line):
            match = _DECISION_LINE_RE.fullmatch(line)
            if not match:
                return None
            found.append(match[1])
    return found[0] if len(found) == 1 else None


def _is_pytest_file(rel_path: str) -> bool:
    name = rel_path.rsplit("/", 1)[-1]
    return name.endswith(".py") and (name.startswith("test_") or name.endswith("_test.py"))


def _ancestor_inits(files: dict[str, str], rel_path: str) -> set[str]:
    result: set[str] = set()
    parts = rel_path.split("/")[:-1]
    for i in range(1, len(parts) + 1):
        candidate = "/".join(parts[:i]) + "/__init__.py"
        if candidate in files:
            result.add(candidate)
    return result


def _ancestor_conftests(files: dict[str, str], rel_path: str) -> set[str]:
    result: set[str] = set()
    if "conftest.py" in files:
        result.add("conftest.py")
    parts = rel_path.split("/")[:-1]
    for i in range(1, len(parts) + 1):
        candidate = "/".join(parts[:i]) + "/conftest.py"
        if candidate in files:
            result.add(candidate)
    return result


def compute_suite_fingerprint(spec: TestCommand, snapshot: WorkspaceSnapshot) -> str | None:
    """Compute a stable 64-hex SHA-256 fingerprint for a recognized test run."""
    if not snapshot.complete:
        return None
    files = snapshot.files
    selected: set[str] = set()

    if spec.runner == "unittest":
        if spec.mode == "discover" or not spec.targets:
            start = spec.discover_start or "."
            pattern = spec.discover_pattern or "test*.py"
            matched = {
                rel for rel in files
                if (start == "." or rel.startswith(start + "/"))
                and fnmatch.fnmatch(rel.rsplit("/", 1)[-1], pattern)
            }
            if not matched:
                return None
            selected.update(matched)
            for rel in matched:
                selected.update(_ancestor_inits(files, rel))
        else:
            for target in spec.targets:
                if target.endswith(".py"):
                    if target not in files:
                        return None
                    selected.add(target)
                    selected.update(_ancestor_inits(files, target))
                    continue
                parts = target.split(".")
                resolved = False
                for length in range(len(parts), 0, -1):
                    prefix = "/".join(parts[:length])
                    mod_file = f"{prefix}.py"
                    if mod_file in files:
                        selected.add(mod_file)
                        selected.update(_ancestor_inits(files, mod_file))
                        resolved = True
                        break
                    pkg_init = f"{prefix}/__init__.py"
                    if pkg_init in files:
                        selected.add(pkg_init)
                        selected.update(_ancestor_inits(files, pkg_init))
                        for rel in files:
                            if rel.startswith(prefix + "/") and (
                                rel.endswith("/__init__.py")
                                or fnmatch.fnmatch(rel.rsplit("/", 1)[-1], "test*.py")
                                or _is_pytest_file(rel)
                            ):
                                selected.add(rel)
                        resolved = True
                        break
                if not resolved:
                    return None
    else:
        configs = {p for p in PYTEST_CONFIG_FILES if p in files}
        if not spec.targets:
            matched = {rel for rel in files if _is_pytest_file(rel)}
            if not matched:
                return None
            selected.update(matched)
            selected.update(
                rel for rel in files if rel == "conftest.py" or rel.endswith("/conftest.py")
            )
            selected.update(configs)
        else:
            for target in spec.targets:
                base = target.split("::", 1)[0]
                if base == ".":
                    matched = {rel for rel in files if _is_pytest_file(rel)}
                    if not matched:
                        return None
                    selected.update(matched)
                    selected.update(
                        rel for rel in files if rel == "conftest.py" or rel.endswith("/conftest.py")
                    )
                elif base in files:
                    selected.add(base)
                    selected.update(_ancestor_conftests(files, base))
                else:
                    prefix = base + "/"
                    matched = {
                        rel for rel in files if rel.startswith(prefix) and _is_pytest_file(rel)
                    }
                    if not matched:
                        return None
                    selected.update(matched)
                    selected.update(
                        rel for rel in files
                        if rel.startswith(prefix) and rel.endswith("/conftest.py")
                    )
                    selected.update(_ancestor_conftests(files, prefix + "x"))
            selected.update(configs)

    if not selected:
        return None

    payload = {
        "schema": "agentprobe.suite.v1",
        "runner": spec.runner,
        "mode": spec.mode,
        "targets": list(spec.targets),
        "k_filters": list(spec.k_filters),
        "m_filter": spec.m_filter,
        "discover": (
            {
                "start": spec.discover_start,
                "pattern": spec.discover_pattern,
                "top": spec.discover_top,
            }
            if spec.mode == "discover"
            else None
        ),
        "failfast": spec.failfast,
        "maxfail": spec.maxfail,
        "files": {path: files[path] for path in sorted(selected)},
    }
    raw = json.dumps(payload, sort_keys=True, separators=(",", ":")).encode("utf-8")
    return hashlib.sha256(raw).hexdigest()


def _valid_str(value: object) -> str | None:
    if isinstance(value, str) and value.strip():
        try:
            value.encode("utf-8")
            return value
        except UnicodeEncodeError:
            return None
    return None


class SidecarCollector:
    """Real-time workspace observer binding Codex JSONL lines to agentprobe.evidence.v1."""

    def __init__(
        self,
        workspace: str | Path,
        *,
        max_files: int = DEFAULT_MAX_FILES,
        max_file_bytes: int = DEFAULT_MAX_FILE_BYTES,
        max_total_bytes: int = DEFAULT_MAX_TOTAL_BYTES,
    ):
        self.root_raw = Path(workspace)
        self.root = self.root_raw.resolve()
        self.max_files = max_files
        self.max_file_bytes = max_file_bytes
        self.max_total_bytes = max_total_bytes
        self.digest = hashlib.sha256()
        self.line = 0
        self.events: dict[str, dict] = {}
        self._has_events = False
        self._seen_turn = False
        self._in_turn = False
        self._used_ids: set[str] = set()
        self._active: dict[str, _ActiveCall] = {}
        self._opaque_mutated = False
        self._last_snap = self._scan()

    def _scan(self) -> WorkspaceSnapshot:
        return scan_workspace(
            self.root,
            max_files=self.max_files,
            max_file_bytes=self.max_file_bytes,
            max_total_bytes=self.max_total_bytes,
        )

    def _concrete_active(self) -> list[_ActiveCall]:
        return [c for c in self._active.values() if c.tool != "wrapper"]

    def _taint_active(self) -> None:
        for call in self._active.values():
            call.tainted = True

    def _reset_session(self) -> None:
        self._seen_turn = False
        self._in_turn = False
        self._used_ids.clear()
        self._active.clear()
        self._opaque_mutated = False
        self._last_snap = self._scan()

    def observe_line(self, raw: bytes) -> None:
        self.line += 1
        self.digest.update(raw)
        if not raw.strip():
            return
        try:
            row = _decode(raw)
        except (ValueError, RecursionError):
            self._taint_active()
            self._opaque_mutated = True
            return

        kind = _valid_str(row.get("type"))
        if not kind:
            self._taint_active()
            self._opaque_mutated = True
            return

        if kind == "thread.started":
            if not _valid_str(row.get("thread_id")):
                self._taint_active()
                self._opaque_mutated = True
                return
            if self._has_events:
                self._reset_session()
            self._has_events = True
            return

        self._has_events = True
        if kind == "turn.started":
            if self._in_turn:
                self._active.clear()
            self._in_turn = True
            self._opaque_mutated = False
            if self._seen_turn:
                self._last_snap = self._scan()
            self._seen_turn = True
            return

        if kind in ("turn.completed", "turn.failed"):
            self._active.clear()
            self._in_turn = False
            self._opaque_mutated = kind == "turn.failed"
            self._last_snap = self._scan()
            return

        if kind == "error" or kind not in ("item.started", "item.updated", "item.completed"):
            self._taint_active()
            return

        self._observe_item(kind, row.get("item"))

    def _observe_item(self, phase: str, item: object) -> None:
        if not isinstance(item, dict):
            self._taint_active()
            self._opaque_mutated = True
            return
        name = _valid_str(item.get("type"))
        item_id = _valid_str(item.get("id"))
        if not name or not item_id:
            self._taint_active()
            self._opaque_mutated = True
            return

        if name in ("agent_message", "reasoning", "todo_list", "error"):
            if name == "error":
                self._taint_active()
                return
            if name == "agent_message" and phase == "item.completed" and self._in_turn:
                decision = parse_decision_marker(item.get("text"))
                if decision and not self._concrete_active():
                    snap = self._scan()
                    if snap.complete and snap.tree_sha256:
                        self._last_snap = snap
                        self.events[str(self.line)] = {
                            "decision": decision,
                            "snapshot": snap.tree_sha256,
                        }
            return

        if name == "tool_call" and item.get("tool") == "exec":
            tool = "wrapper"
            command = None
            changes = None
            status = None
        elif name == "command_execution":
            tool = "command"
            status = item.get("status")
            expected = ("completed", "failed", "declined") if phase == "item.completed" else ("in_progress",)
            command = _valid_str(item.get("command"))
            if status not in expected or not command:
                self._taint_active()
                self._opaque_mutated = True
                return
            changes = None
        elif name == "file_change":
            tool = "patch"
            status = item.get("status")
            expected = ("completed", "failed", "declined") if phase == "item.completed" else ("in_progress",)
            raw_changes = item.get("changes")
            if status not in expected or not isinstance(raw_changes, list) or not raw_changes:
                self._taint_active()
                self._opaque_mutated = True
                return
            parsed_changes: list[tuple[str, str]] = []
            seen_paths: set[str] = set()
            for entry in raw_changes:
                if not isinstance(entry, dict):
                    self._taint_active()
                    self._opaque_mutated = True
                    return
                c_path = _valid_str(entry.get("path"))
                c_kind = entry.get("kind")
                if not c_path or c_kind not in ("update", "add", "delete") or c_path in seen_paths:
                    self._taint_active()
                    self._opaque_mutated = True
                    return
                seen_paths.add(c_path)
                parsed_changes.append((c_path, c_kind))
            command = None
            changes = tuple(parsed_changes)
        else:
            tool = "opaque"
            command = None
            changes = None
            status = None

        if phase == "item.started":
            if item_id in self._used_ids:
                self._taint_active()
                return
            self._used_ids.add(item_id)
            if tool == "wrapper":
                self._active[item_id] = _ActiveCall(item_id, "wrapper")
                return
            concurrent = bool(self._concrete_active())
            if concurrent:
                self._taint_active()
            start_snap = self._scan()
            self._active[item_id] = _ActiveCall(
                call_id=item_id,
                tool=tool,
                command=command,
                changes=changes,
                before_snap=self._last_snap,
                start_snap=start_snap,
                before_tainted=self._opaque_mutated,
                tainted=(not self._in_turn) or concurrent or tool == "opaque",
            )
            return

        if phase == "item.updated":
            existing = self._active.get(item_id)
            if existing is None or existing.tool != tool:
                self._taint_active()
            return

        # phase == "item.completed"
        call = self._active.pop(item_id, None)
        if tool == "wrapper":
            return

        end_snap = self._scan()
        matched = (
            call is not None
            and call.tool == tool
            and call.command == command
            and call.changes == changes
            and self._in_turn
        )
        if not matched:
            self._taint_active()
            self._opaque_mutated = True
            if not self._concrete_active():
                self._last_snap = end_snap
            return

        still_concurrent = bool(self._concrete_active())
        if still_concurrent:
            self._taint_active()

        if tool == "command":
            self._complete_command(call, item, status, command, end_snap, still_concurrent)
        elif tool == "patch":
            self._complete_patch(call, status, changes, end_snap, still_concurrent)
        else:
            self._opaque_mutated = True
            if not still_concurrent:
                self._last_snap = end_snap

    def _complete_command(
        self,
        call: _ActiveCall,
        item: dict,
        status: str,
        command: str,
        end_snap: WorkspaceSnapshot,
        still_concurrent: bool,
    ) -> None:
        code = item.get("exit_code")
        valid_exit = (
            type(code) is int
            and -(2**31) <= code < 2**31
            and (status, code == 0) in (("completed", True), ("failed", False))
        )
        spec = parse_test_command(command)
        if spec is not None:
            mutated = (
                call.start_snap is not None
                and call.start_snap.complete
                and end_snap.complete
                and call.start_snap.files != end_snap.files
            )
            if not call.tainted and not still_concurrent and valid_exit and end_snap.complete:
                suite = compute_suite_fingerprint(spec, end_snap)
                before_suite = (
                    compute_suite_fingerprint(spec, call.start_snap)
                    if call.start_snap and call.start_snap.complete
                    else None
                )
                if suite and (before_suite is None or before_suite == suite):
                    self.events[str(self.line)] = {"suite": suite}
            if not still_concurrent:
                self._last_snap = end_snap
                if mutated:
                    self._opaque_mutated = True
                elif end_snap.complete:
                    self._opaque_mutated = False
            return

        # Opaque non-test command.
        changed = (
            not end_snap.complete
            or call.before_snap is None
            or not call.before_snap.complete
            or end_snap.files != call.before_snap.files
        )
        if changed or not valid_exit or still_concurrent or call.tainted:
            self._opaque_mutated = True
        if not still_concurrent:
            self._last_snap = end_snap

    def _complete_patch(
        self,
        call: _ActiveCall,
        status: str,
        changes: tuple[tuple[str, str], ...],
        end_snap: WorkspaceSnapshot,
        still_concurrent: bool,
    ) -> None:
        versions = self._extract_patch_versions(call, status, changes, end_snap, still_concurrent)
        if versions is not None:
            self.events[str(self.line)] = {"versions": versions}
        if not still_concurrent:
            self._last_snap = end_snap
            if status != "completed" or call.tainted or not end_snap.complete:
                self._opaque_mutated = True
            elif versions is not None:
                self._opaque_mutated = False

    def _extract_patch_versions(
        self,
        call: _ActiveCall,
        status: str,
        changes: tuple[tuple[str, str], ...],
        end_snap: WorkspaceSnapshot,
        still_concurrent: bool,
    ) -> list[list[str]] | None:
        if status != "completed" or call.tainted or still_concurrent or not end_snap.complete:
            return None
        if any(kind != "update" for _, kind in changes):
            return None
        prev = call.before_snap
        start = call.start_snap
        if prev is None or start is None or not prev.complete or not start.complete:
            return None

        rel_paths: list[str] = []
        for raw_path, _ in changes:
            rel = _resolve_workspace_relpath(self.root, raw_path, root_raw=self.root_raw)
            if rel is None or rel in rel_paths:
                return None
            rel_paths.append(rel)
        target_set = set(rel_paths)

        if start.files == prev.files:
            pre_snap = start
        elif (
            not call.before_tainted
            and start.files == end_snap.files
            and _diff_keys(prev.files, end_snap.files) <= target_set
        ):
            pre_snap = prev
        else:
            return None

        if not (_diff_keys(pre_snap.files, end_snap.files) <= target_set):
            return None

        versions: list[list[str]] = []
        for rel in rel_paths:
            before_hash = pre_snap.files.get(rel)
            after_hash = end_snap.files.get(rel)
            if not before_hash or not after_hash:
                return None
            versions.append([before_hash, after_hash])
        return versions

    def evidence_dict(self) -> dict:
        return {
            "schema": EVIDENCE_SCHEMA,
            "trace_sha256": self.digest.hexdigest(),
            "events": dict(self.events),
        }

    def evidence_bytes(self) -> bytes:
        return (json.dumps(self.evidence_dict(), ensure_ascii=False, indent=2) + "\n").encode("utf-8")


def _diff_keys(left: dict[str, str], right: dict[str, str]) -> set[str]:
    return {k for k in set(left) | set(right) if left.get(k) != right.get(k)}


def build_codex_command(
    prompt: str,
    *,
    codex_bin: str = "codex",
    model: str | None = None,
    effort: str | None = None,
) -> list[str]:
    """Build an isolated, non-interactive codex exec --json command."""
    cmd = [
        codex_bin, "exec",
        "--ignore-user-config",
        "--no-read-memories",
        "--no-subagents",
        "--skip-git-repo-check",
        "--ephemeral",
        "--sandbox", "workspace-write",
        "--web-search", "disabled",
        "--color", "never",
        "-c", 'history.persistence="none"',
        "-c", "allow_login_shell=false",
        "-c", 'shell_environment_policy.inherit="none"',
        "-c", 'shell_environment_policy.set.PATH="/usr/bin:/bin"',
        "-c", "analytics.enabled=false",
        "--json",
    ]
    if model:
        cmd.extend(["--model", model])
    if effort:
        cmd.extend(["--effort", effort])
    cmd.append(prompt)
    return cmd


def build_codex_env(base_env: dict[str, str] | None = None) -> dict[str, str]:
    source = os.environ if base_env is None else base_env
    env = {"LANG": source.get("LANG", "en_US.UTF-8"), "TMPDIR": source.get("TMPDIR", "/tmp")}
    for key in (
        "PATH", "HOME", "CODEX_HOME",
        "HTTP_PROXY", "HTTPS_PROXY", "ALL_PROXY", "NO_PROXY",
        "http_proxy", "https_proxy", "all_proxy", "no_proxy",
        "SSL_CERT_FILE", "SSL_CERT_DIR",
    ):
        if key in source:
            env[key] = source[key]
    return env


def capture_trace(
    command: list[str],
    workspace: str | Path,
    *,
    env: dict[str, str] | None = None,
    timeout: float | None = None,
    max_files: int = DEFAULT_MAX_FILES,
    max_file_bytes: int = DEFAULT_MAX_FILE_BYTES,
    max_total_bytes: int = DEFAULT_MAX_TOTAL_BYTES,
    on_line=None,
) -> CaptureResult:
    """Run a command in a controlled workspace and collect live sidecar evidence."""
    root = Path(workspace).resolve()
    if not root.is_dir():
        raise OSError("workspace directory does not exist")

    collector = SidecarCollector(
        root,
        max_files=max_files,
        max_file_bytes=max_file_bytes,
        max_total_bytes=max_total_bytes,
    )
    chunks: list[bytes] = []
    deadline = None if timeout is None else time.monotonic() + timeout

    with tempfile.TemporaryFile() as stderr_file:
        proc = subprocess.Popen(
            command,
            cwd=str(root),
            env=env,
            stdin=subprocess.DEVNULL,
            stdout=subprocess.PIPE,
            stderr=stderr_file,
        )
        assert proc.stdout is not None
        fd = proc.stdout.fileno()
        selector = selectors.DefaultSelector()
        selector.register(fd, selectors.EVENT_READ)
        buf = bytearray()
        try:
            while True:
                wait = None
                if deadline is not None:
                    wait = deadline - time.monotonic()
                    if wait <= 0:
                        proc.kill()
                        proc.wait()
                        raise TimeoutError("capture command timed out")
                ready = selector.select(wait)
                if not ready:
                    proc.kill()
                    proc.wait()
                    raise TimeoutError("capture command timed out")
                data = os.read(fd, 65536)
                if not data:
                    break
                buf.extend(data)
                while True:
                    nl = buf.find(b"\n")
                    if nl == -1:
                        break
                    line_bytes = bytes(buf[: nl + 1])
                    del buf[: nl + 1]
                    chunks.append(line_bytes)
                    collector.observe_line(line_bytes)
                    if on_line is not None:
                        on_line(collector.line, line_bytes)
            if buf:
                tail = bytes(buf)
                chunks.append(tail)
                collector.observe_line(tail)
                if on_line is not None:
                    on_line(collector.line, tail)
        finally:
            selector.close()
            proc.stdout.close()
            if proc.poll() is None:
                rem = None if deadline is None else max(0.0, deadline - time.monotonic())
                try:
                    proc.wait(timeout=rem)
                except subprocess.TimeoutExpired:
                    proc.kill()
                    proc.wait()
                    raise TimeoutError("capture command timed out") from None

        stderr_file.seek(0)
        stderr_bytes = stderr_file.read()

    return CaptureResult(
        returncode=proc.returncode,
        trace_bytes=b"".join(chunks),
        evidence_bytes=collector.evidence_bytes(),
        stderr_bytes=stderr_bytes,
    )


def _format_test_command(spec: TestCommand, *, python_bin: str = "python3") -> str:
    parts: list[str] = []
    if spec.runner == "unittest":
        parts.extend([python_bin, "-m", "unittest"])
        if spec.mode == "discover":
            parts.append("discover")
            if spec.discover_start and spec.discover_start != ".":
                parts.extend(["-s", shlex.quote(spec.discover_start)])
            if spec.discover_pattern and spec.discover_pattern != "test*.py":
                parts.extend(["-p", shlex.quote(spec.discover_pattern)])
            if spec.discover_top:
                parts.extend(["-t", shlex.quote(spec.discover_top)])
        if spec.failfast:
            parts.append("-f")
        for k_val in spec.k_filters:
            parts.extend(["-k", shlex.quote(k_val)])
        parts.extend(shlex.quote(t) for t in spec.targets)
    else:
        if python_bin == "python3":
            parts.append("pytest")
        else:
            parts.extend([python_bin, "-m", "pytest"])
        if spec.failfast:
            parts.append("-x")
        if spec.maxfail is not None:
            parts.append(f"--maxfail={spec.maxfail}")
        for k_val in spec.k_filters:
            parts.extend(["-k", shlex.quote(k_val)])
        if spec.m_filter:
            parts.extend(["-m", shlex.quote(spec.m_filter)])
        parts.extend(shlex.quote(t) for t in spec.targets)
    return " ".join(parts)


def redact_trace(
    raw_bytes: bytes,
    raw_evidence: bytes | None = None,
    *,
    workspace: str | Path | None = None,
) -> tuple[bytes, bytes | None]:
    """Redact a raw Codex JSONL stream 1-to-1 and rebind evidence with byte-exact diagnosis parity."""
    raw_events = read_codex(io.BytesIO(raw_bytes), raw_evidence)
    raw_report = diagnose(raw_events, "codex-exec-json")
    raw_ev_obj = _decode(raw_evidence) if raw_evidence is not None else None

    root_raw = Path(workspace) if workspace is not None else None
    root_resolved = root_raw.resolve() if root_raw is not None else None

    item_map: dict[str, str] = {}
    path_map: dict[str, str] = {}
    used_paths: set[str] = set()
    cmd_map: dict[str, str] = {}
    used_cmds: set[str] = set()
    output_map: dict[tuple[str, str, int, str], str] = {}

    def alias_item(raw_id: str) -> str:
        return item_map.setdefault(raw_id, f"item_{len(item_map) + 1}")

    def sanitize_path(raw_path: str) -> str:
        if raw_path in path_map:
            return path_map[raw_path]
        candidate = None
        if root_resolved is not None:
            candidate = _resolve_workspace_relpath(
                root_resolved, raw_path, root_raw=root_raw, check_symlinks=False
            )
        else:
            candidate = _normalize_rel_path(raw_path, allow_dot=False)
        if not candidate or candidate in used_paths:
            suffix = ".py" if raw_path.endswith(".py") else ""
            idx = len(path_map) + 1
            candidate = f"file_{idx}{suffix}"
            while candidate in used_paths:
                idx += 1
                candidate = f"file_{idx}{suffix}"
        path_map[raw_path] = candidate
        used_paths.add(candidate)
        return candidate

    def sanitize_command(raw_cmd: str) -> str:
        if raw_cmd in cmd_map:
            return cmd_map[raw_cmd]
        spec = parse_test_command(raw_cmd)
        if spec is None:
            idx = len(cmd_map) + 1
            candidate = f"[redacted-command-{idx}]"
            while candidate in used_cmds:
                idx += 1
                candidate = f"[redacted-command-{idx}]"
        else:
            candidate = _format_test_command(spec)
            variant = 1
            while candidate in used_cmds:
                candidate = _format_test_command(spec, python_bin=f".venv{variant}/bin/python3")
                variant += 1
        cmd_map[raw_cmd] = candidate
        used_cmds.add(candidate)
        return candidate

    def sanitize_output(
        spec: TestCommand | None, status: str, exit_code: object, raw_output: object
    ) -> object:
        if not isinstance(raw_output, str):
            return None if raw_output is None else "[redacted]"
        if spec is None:
            return "" if not raw_output else "[redacted]"
        valid_code = (
            exit_code
            if type(exit_code) is int
            and -(2**31) <= exit_code < 2**31
            and (status, exit_code == 0) in (("completed", True), ("failed", False))
            else None
        )
        parsed = _test(_format_test_command(spec), valid_code, raw_output)
        if parsed is None or parsed.outcome == "unknown" or not parsed.count:
            return "" if not raw_output else "[redacted]"
        key = (spec.runner, parsed.outcome, parsed.count, raw_output)
        if key in output_map:
            return output_map[key]
        idx = len(output_map) + 1
        count = parsed.count
        if spec.runner == "unittest":
            if parsed.outcome == "pass":
                out = f"{'.' * min(count, 20)}\nRan {count} test{'s' if count != 1 else ''} in 0.{idx:03d}s\n\nOK\n"
            else:
                out = (
                    f"FAIL: test_case_{idx}\nAssertionError: [redacted]\n"
                    f"Ran {count} test{'s' if count != 1 else ''} in 0.{idx:03d}s\n\n"
                    "FAILED (failures=1)\n"
                )
        else:
            if parsed.outcome == "pass":
                out = f"[redacted #{idx}]\n{count} passed in 0.{idx:03d}s\n"
            else:
                passed_part = f", {count - 1} passed" if count > 1 else ""
                out = f"E   AssertionError: [redacted #{idx}]\n1 failed{passed_part} in 0.{idx:03d}s\n"
        output_map[key] = out
        return out

    probe = _Adapter("s1")
    session_index = 1
    seen_any = False
    out_lines: list[bytes] = []

    for line_no, raw_line in enumerate(io.BytesIO(raw_bytes), 1):
        if not raw_line.strip():
            out_lines.append(b"\n")
            continue
        try:
            row = _decode(raw_line)
            if row.get("type") == "thread.started" and seen_any:
                probe.close()
                session_index += 1
                probe = _Adapter(f"s{session_index}")
            probe.parse(row, line_no)
            seen_any = True
        except (ValueError, RecursionError):
            out_lines.append(b"invalid-json\n")
            seen_any = True
            continue

        kind = row["type"]
        if kind == "thread.started":
            red_row = {"type": "thread.started", "thread_id": f"thread-{session_index}"}
        elif kind in ("turn.started", "turn.completed", "turn.failed"):
            red_row = {"type": kind}
        elif kind == "error":
            red_row = {"type": "error", "message": "[redacted]"}
        elif kind in ("item.started", "item.updated", "item.completed"):
            item = row["item"]
            name = item["type"]
            aid = alias_item(item["id"])
            if name == "agent_message":
                red_item = {"id": aid, "type": "agent_message", "text": "[redacted]"}
                if item.get("phase") in ("commentary", "final_answer"):
                    red_item["phase"] = item["phase"]
            elif name in ("reasoning", "todo_list"):
                red_item = {"id": aid, "type": name}
            elif name == "error":
                red_item = {"id": aid, "type": "error", "message": "[redacted]"}
                if item.get("severity") in ("warning", "error", "info"):
                    red_item["severity"] = item["severity"]
            elif name == "tool_call" and item.get("tool") == "exec":
                red_item = {"id": aid, "type": "tool_call", "tool": "exec"}
            elif name == "command_execution":
                raw_cmd = item["command"]
                spec = parse_test_command(raw_cmd)
                red_item = {
                    "id": aid,
                    "type": "command_execution",
                    "command": sanitize_command(raw_cmd),
                    "status": item["status"],
                }
                if "exit_code" in item:
                    code = item["exit_code"]
                    red_item["exit_code"] = code if (code is None or type(code) in (int, bool)) else "invalid"
                if "aggregated_output" in item:
                    if kind == "item.completed":
                        red_item["aggregated_output"] = sanitize_output(
                            spec, item["status"], item.get("exit_code"), item.get("aggregated_output")
                        )
                    else:
                        red_item["aggregated_output"] = ""
            elif name == "file_change":
                red_item = {
                    "id": aid,
                    "type": "file_change",
                    "changes": [
                        {"path": sanitize_path(c["path"]), "kind": c["kind"]}
                        for c in item["changes"]
                    ],
                    "status": item["status"],
                }
            else:
                safe_type = name if _SAFE_OPAQUE_TYPE_RE.fullmatch(name) else "opaque_tool"
                red_item = {"id": aid, "type": safe_type}
            red_row = {"type": kind, "item": red_item}
        else:
            red_row = {"type": "unsupported.event"}

        out_lines.append((json.dumps(red_row, ensure_ascii=False, separators=(",", ":")) + "\n").encode("utf-8"))

    redacted_bytes = b"".join(out_lines)
    redacted_evidence = None
    if raw_ev_obj is not None:
        rebound = {
            "schema": EVIDENCE_SCHEMA,
            "trace_sha256": hashlib.sha256(redacted_bytes).hexdigest(),
            "events": raw_ev_obj["events"],
        }
        redacted_evidence = (json.dumps(rebound, ensure_ascii=False, indent=2) + "\n").encode("utf-8")

    redacted_report = diagnose(
        read_codex(io.BytesIO(redacted_bytes), redacted_evidence),
        "codex-exec-json",
    )
    if json.dumps(raw_report, ensure_ascii=False, indent=2) != json.dumps(
        redacted_report, ensure_ascii=False, indent=2
    ):
        raise ValueError("脱敏前后诊断结果不一致")
    return redacted_bytes, redacted_evidence
