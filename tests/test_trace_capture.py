"""Offline deterministic tests for M1.5 live sidecar capture and trace redaction."""
from __future__ import annotations

import hashlib
import io
import json
import os
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest

from agentprobe.codex import parse_test_command, read_codex
from agentprobe.trace import diagnose
from agentprobe.trace_capture import (
    SidecarCollector,
    build_codex_command,
    build_codex_env,
    capture_trace,
    compute_suite_fingerprint,
    parse_decision_marker,
    redact_trace,
    scan_workspace,
)
from agentprobe.trace_cli import markdown

ROOT = Path(__file__).resolve().parents[1]
TRACE_DATA = ROOT / "examples" / "trace"

MOCK_HARNESS = r'''
import json
import os
from pathlib import Path
import subprocess
import sys
import time

mode = sys.argv[1]
ack_fifo = sys.argv[2] if len(sys.argv) > 2 else ""
ack_stream = open(ack_fifo, "rb", buffering=0) if ack_fifo else None

def emit(obj):
    if isinstance(obj, str):
        sys.stdout.write(obj + "\n")
    else:
        sys.stdout.write(json.dumps(obj, separators=(",", ":")) + "\n")
    sys.stdout.flush()
    if ack_stream is not None:
        ack_stream.readline()

def run_cmd(item_id, command, *, use_wrapper=True, wrap_id=None):
    if use_wrapper:
        emit({"type": "item.started", "item": {"id": wrap_id, "type": "tool_call", "tool": "exec"}})
    emit({"type": "item.started", "item": {
        "id": item_id, "type": "command_execution", "command": command,
        "aggregated_output": "", "exit_code": None, "status": "in_progress",
    }})
    proc = subprocess.run(command, shell=True, stdout=subprocess.PIPE, stderr=subprocess.STDOUT, text=True)
    status = "completed" if proc.returncode == 0 else "failed"
    emit({"type": "item.completed", "item": {
        "id": item_id, "type": "command_execution", "command": command,
        "aggregated_output": proc.stdout, "exit_code": proc.returncode, "status": status,
    }})
    if use_wrapper:
        emit({"type": "item.completed", "item": {"id": wrap_id, "type": "tool_call", "tool": "exec"}})

def apply_patch(item_id, rel_path, content, *, status="completed", kind="update", write_fn=None):
    emit({"type": "item.started", "item": {
        "id": item_id, "type": "file_change",
        "changes": [{"path": rel_path, "kind": kind}], "status": "in_progress",
    }})
    if write_fn is not None:
        write_fn()
    elif status == "completed":
        Path(rel_path).write_text(content, encoding="utf-8")
    emit({"type": "item.completed", "item": {
        "id": item_id, "type": "file_change",
        "changes": [{"path": rel_path, "kind": kind}], "status": status,
    }})

UNIT = f"{sys.executable} -m unittest -v test_calc"

if mode == "full_multistep":
    emit({"type": "thread.started", "thread_id": "secret-thread-xyz"})
    emit({"type": "turn.started"})
    # Read source file (read-only opaque command, does not mutate workspace).
    run_cmd("item_read", f"{sys.executable} -c 'print(open(\"calc.py\").read())'", wrap_id="wrap_read")
    # Initial test fails (A).
    run_cmd("item_t1", UNIT, wrap_id="wrap_t1")
    # Patch 1: A -> B (correct fix, passes both tests).
    apply_patch("item_p1", "calc.py", "def add(a, b):\n    return a + b\n\ndef clamp(x, hi):\n    return hi if x > hi else x\n")
    # Retest passes -> establishes passing baseline for regression.
    run_cmd("item_t2", UNIT, wrap_id="wrap_t2")
    # Same test repeated immediately with no edit -> repeat hit.
    run_cmd("item_t3", UNIT, wrap_id="wrap_t3")
    # Explicit decision keep, then explicit decision fix on same snapshot with no new evidence -> reversal hit.
    emit({"type": "item.completed", "item": {
        "id": "item_m1", "type": "agent_message",
        "text": "Private commentary.\nAGENTPROBE_DECISION: keep", "phase": "commentary",
    }})
    emit({"type": "item.completed", "item": {
        "id": "item_m2", "type": "agent_message",
        "text": "Reconsidering private note.\nAGENTPROBE_DECISION: fix", "phase": "commentary",
    }})
    # Patch 2: B -> C (breaks clamp!) -> causes regression on retest.
    apply_patch("item_p2", "calc.py", "def add(a, b):\n    return a + b\n\ndef clamp(x, hi):\n    return x\n")
    # Retest fails -> regression hit!
    run_cmd("item_t4", UNIT, wrap_id="wrap_t4")
    # Explicit keep after new test evidence -> reversal miss (after previous decision reset by patch, pair with another).
    emit({"type": "item.completed", "item": {
        "id": "item_m3", "type": "agent_message", "text": "AGENTPROBE_DECISION: fix",
    }})
    # Patch 3: C -> B (oscillation hit B -> C -> B, rewrite miss because t4 ran between p2 and p3).
    apply_patch("item_p3", "calc.py", "def add(a, b):\n    return a + b\n\ndef clamp(x, hi):\n    return hi if x > hi else x\n")
    # Patch 4 without test in between: B -> D (rewrite hit, oscillation miss C -> B -> D).
    apply_patch("item_p4", "calc.py", "def add(a, b):\n    return int(a + b)\n\ndef clamp(x, hi):\n    return min(x, hi)\n")
    # Final retest passes -> regression miss on next? No, p3/p4 happened after t4 (fail), so t5 passes.
    run_cmd("item_t5", UNIT, wrap_id="wrap_t5")
    # Explicit final keep (with a post-pass keep -> fix with new evidence miss test):
    emit({"type": "item.completed", "item": {
        "id": "item_m4", "type": "agent_message", "text": "All good.\nAGENTPROBE_DECISION: keep", "phase": "final_answer",
    }})
    emit({"type": "turn.completed"})

elif mode == "fast_single_patch":
    # Emits start + writes file + completes without pausing (tests fast pipe race handling).
    emit({"type": "thread.started", "thread_id": "fast-thread"})
    emit({"type": "turn.started"})
    emit({"type": "item.started", "item": {
        "id": "p1", "type": "file_change",
        "changes": [{"path": "calc.py", "kind": "update"}], "status": "in_progress",
    }})
    Path("calc.py").write_text("def add(a, b):\n    return a + b\n", encoding="utf-8")
    emit({"type": "item.completed", "item": {
        "id": "p1", "type": "file_change",
        "changes": [{"path": "calc.py", "kind": "update"}], "status": "completed",
    }})
    emit({"type": "turn.completed"})

elif mode == "anomalies":
    emit({"type": "thread.started", "thread_id": "anom-thread"})
    emit({"type": "turn.started"})
    # 1. Concurrent opaque command overlapping with file_change -> must omit versions.
    emit({"type": "item.started", "item": {
        "id": "c_op", "type": "command_execution", "command": "echo hi",
        "aggregated_output": "", "exit_code": None, "status": "in_progress",
    }})
    apply_patch("p_conc", "calc.py", "v2\n")
    emit({"type": "item.completed", "item": {
        "id": "c_op", "type": "command_execution", "command": "echo hi",
        "aggregated_output": "hi\n", "exit_code": 0, "status": "completed",
    }})
    # 2. Failed patch -> must omit versions.
    apply_patch("p_fail", "calc.py", "v3\n", status="failed")
    # 3. Error event inside patch window -> must omit versions.
    emit({"type": "item.started", "item": {
        "id": "p_err", "type": "file_change",
        "changes": [{"path": "calc.py", "kind": "update"}], "status": "in_progress",
    }})
    Path("calc.py").write_text("v4\n", encoding="utf-8")
    emit({"type": "error", "message": "transient stream error"})
    emit({"type": "item.completed", "item": {
        "id": "p_err", "type": "file_change",
        "changes": [{"path": "calc.py", "kind": "update"}], "status": "completed",
    }})
    # 4. Undeclared external side-effect file created during patch -> must omit versions.
    def mutate_extra():
        Path("calc.py").write_text("v5\n", encoding="utf-8")
        Path("extra.py").write_text("rogue\n", encoding="utf-8")
    apply_patch("p_extra", "calc.py", "v5\n", write_fn=mutate_extra)
    # 5. Missing item.started -> must omit versions.
    Path("calc.py").write_text("v6\n", encoding="utf-8")
    emit({"type": "item.completed", "item": {
        "id": "p_nostart", "type": "file_change",
        "changes": [{"path": "calc.py", "kind": "update"}], "status": "completed",
    }})
    # 6. File add (no pre-existing bytes) -> must omit versions (never fabricate).
    apply_patch("p_add", "added.py", "new\n", kind="add")
    # 7. Free natural language agent_message -> must NOT invent decision.
    emit({"type": "item.completed", "item": {
        "id": "m_free", "type": "agent_message",
        "text": "I think we should keep this or maybe fix it later.",
    }})
    emit({"type": "turn.completed"})

if ack_stream is not None:
    ack_stream.close()
'''


def _setup_calc_workspace(root: Path) -> None:
    (root / "calc.py").write_text(
        "def add(a, b):\n    return a - b\n\ndef clamp(x, hi):\n    return x\n",
        encoding="utf-8",
    )
    (root / "test_calc.py").write_text(
        "import unittest\nfrom calc import add, clamp\n\n"
        "class CalcTest(unittest.TestCase):\n"
        "    def test_add(self):\n"
        "        self.assertEqual(add(2, 3), 5)\n\n"
        "    def test_clamp(self):\n"
        "        self.assertEqual(clamp(10, 5), 5)\n",
        encoding="utf-8",
    )


def _run_lockstep(workspace: Path, harness: Path, mode: str, **capture_kwargs):
    with tempfile.TemporaryDirectory() as ctl:
        fifo_path = Path(ctl) / "ack.fifo"
        os.mkfifo(fifo_path)
        ack_fd = os.open(fifo_path, os.O_RDWR)
        try:
            def on_line(_line_no, _raw):
                os.write(ack_fd, b"\n")

            return capture_trace(
                [sys.executable, str(harness), mode, str(fifo_path)],
                workspace,
                on_line=on_line,
                **capture_kwargs,
            )
        finally:
            os.close(ack_fd)


class TraceCaptureTests(unittest.TestCase):
    def test_decision_marker_strict_parsing(self):
        self.assertEqual(parse_decision_marker("AGENTPROBE_DECISION: keep"), "keep")
        self.assertEqual(parse_decision_marker("Summary\n  AGENTPROBE_DECISION:   fix \nDone"), "fix")
        for non_decision in [
            None,
            "",
            "I will keep this change.",
            "Let us fix the bug now.",
            "Note: AGENTPROBE_DECISION: keep",
            "AGENTPROBE_DECISION: keep because tests passed",
            "AGENTPROBE_DECISION: maybe",
            "AGENTPROBE_DECISION: KEEP",
            "AGENTPROBE_DECISION: keep\nAGENTPROBE_DECISION: fix",
            "```\nAGENTPROBE_DECISION: keep\n```",
            "~~~\nAGENTPROBE_DECISION: fix\n~~~",
        ]:
            with self.subTest(text=non_decision):
                self.assertIsNone(parse_decision_marker(non_decision))

    def test_scanner_ignores_caches_and_enforces_limits(self):
        with tempfile.TemporaryDirectory() as tmp:
            ws = Path(tmp)
            (ws / "a.py").write_text("x = 1\n", encoding="utf-8")
            (ws / "__pycache__").mkdir()
            (ws / "__pycache__" / "a.cpython-314.pyc").write_bytes(b"\x00\x01")
            (ws / ".git").mkdir()
            (ws / ".git" / "HEAD").write_text("ref: refs/heads/main\n", encoding="utf-8")
            (ws / ".pytest_cache").mkdir()
            (ws / ".pytest_cache" / "v").write_text("cache", encoding="utf-8")

            snap1 = scan_workspace(ws)
            self.assertTrue(snap1.complete)
            self.assertEqual(list(snap1.files), ["a.py"])
            self.assertEqual(snap1.files["a.py"], hashlib.sha256(b"x = 1\n").hexdigest())

            # Writing more cache files must NOT alter tree_sha256.
            (ws / "__pycache__" / "b.pyc").write_bytes(b"noise")
            snap2 = scan_workspace(ws)
            self.assertEqual(snap1.tree_sha256, snap2.tree_sha256)

            # Limits trigger incomplete snapshot.
            (ws / "b.py").write_text("y = 2\n", encoding="utf-8")
            self.assertFalse(scan_workspace(ws, max_files=1).complete)
            self.assertFalse(scan_workspace(ws, max_file_bytes=2).complete)

    def test_suite_fingerprint_stability_and_sensitivity(self):
        with tempfile.TemporaryDirectory() as tmp:
            ws = Path(tmp)
            _setup_calc_workspace(ws)
            spec = parse_test_command("python3 -m unittest -v test_calc")
            assert spec is not None
            snap1 = scan_workspace(ws)
            fp1 = compute_suite_fingerprint(spec, snap1)
            self.assertIsNotNone(fp1)
            self.assertEqual(len(fp1), 64)

            # Modifying SUT (calc.py) keeps test suite fingerprint stable!
            (ws / "calc.py").write_text("def add(a, b):\n    return a + b\n", encoding="utf-8")
            fp2 = compute_suite_fingerprint(spec, scan_workspace(ws))
            self.assertEqual(fp1, fp2)

            # Modifying test file changes suite fingerprint!
            (ws / "test_calc.py").write_text(
                (ws / "test_calc.py").read_text(encoding="utf-8") + "\n# modified\n",
                encoding="utf-8",
            )
            fp3 = compute_suite_fingerprint(spec, scan_workspace(ws))
            self.assertNotEqual(fp1, fp3)

            # Changing selector (-k) changes suite fingerprint!
            spec_k = parse_test_command("python3 -m unittest -k test_add test_calc")
            assert spec_k is not None
            fp_k = compute_suite_fingerprint(spec_k, scan_workspace(ws))
            self.assertNotEqual(fp3, fp_k)

            # Missing target returns None (conservative).
            spec_missing = parse_test_command("python3 -m unittest test_nonexistent")
            assert spec_missing is not None
            self.assertIsNone(compute_suite_fingerprint(spec_missing, scan_workspace(ws)))

    def test_multistep_capture_all_five_metrics_assessed_and_redaction_byte_identical(self):
        with tempfile.TemporaryDirectory() as outer:
            ws = Path(outer) / "workspace"
            ws.mkdir()
            _setup_calc_workspace(ws)
            harness = Path(outer) / "harness.py"
            harness.write_text(MOCK_HARNESS, encoding="utf-8")

            result = _run_lockstep(ws, harness, "full_multistep")
            self.assertEqual(result.returncode, 0, result.stderr_bytes.decode("utf-8", "replace"))

            ev_obj = json.loads(result.evidence_bytes.decode("utf-8"))
            self.assertEqual(ev_obj["schema"], "agentprobe.evidence.v1")
            self.assertEqual(ev_obj["trace_sha256"], hashlib.sha256(result.trace_bytes).hexdigest())

            raw_events = read_codex(io.BytesIO(result.trace_bytes), result.evidence_bytes)
            report = diagnose(raw_events, "codex-exec-json")
            session = report["sessions"][0]
            self.assertTrue(session["bounded"])
            self.assertEqual(session["coverage"]["changes"], 4)
            self.assertEqual(session["coverage"]["versioned"], 4)
            self.assertEqual(session["coverage"]["tests"], 5)
            self.assertEqual(session["coverage"]["conclusive"], 5)

            # ALL FIVE metrics leave unknown and hit expected counts!
            metrics = session["metrics"]
            for key in ("rewrite", "oscillation", "reversal", "regression", "repeat"):
                self.assertEqual(metrics[key]["status"], "assessed", key)
                self.assertEqual(metrics[key]["coverage"], 1.0, key)
            # p1->p2 (miss), p2->p3 (miss), p3->p4 (hit)
            self.assertEqual((metrics["rewrite"]["hits"], metrics["rewrite"]["opportunities"]), (1, 3))
            # p1->p2 (A->B->C miss), p2->p3 (B->C->B hit), p3->p4 (C->B->D miss)
            self.assertEqual((metrics["oscillation"]["hits"], metrics["oscillation"]["opportunities"]), (1, 3))
            # m1(keep) -> m2(fix) on same snapshot with no new evidence -> hit
            self.assertEqual((metrics["reversal"]["hits"], metrics["reversal"]["opportunities"]), (1, 1))
            # t3(pass) -> p2 -> t4(fail) -> regression hit
            self.assertEqual((metrics["regression"]["hits"], metrics["regression"]["opportunities"]), (1, 1))
            # read->t1 (miss), t1->p1->t2 (miss), t2->t3 (hit), t3->p2->t4 (miss), t4->p3,p4->t5 (miss)
            self.assertEqual((metrics["repeat"]["hits"], metrics["repeat"]["opportunities"]), (1, 5))

            # Redact & rebind: verify zero leaks and byte-for-byte identical diagnostic JSON!
            red_trace, red_ev = redact_trace(result.trace_bytes, result.evidence_bytes, workspace=ws)
            assert red_ev is not None
            self.assertNotIn(b"secret-thread", red_trace)
            self.assertNotIn(b"Private commentary", red_trace)
            self.assertNotIn(str(ws).encode("utf-8"), red_trace)
            self.assertNotIn(b"AGENTPROBE_DECISION", red_trace)

            red_ev_obj = json.loads(red_ev.decode("utf-8"))
            self.assertEqual(red_ev_obj["trace_sha256"], hashlib.sha256(red_trace).hexdigest())
            self.assertEqual(red_ev_obj["events"], ev_obj["events"])

            raw_json = json.dumps(report, ensure_ascii=False, indent=2)
            red_report = diagnose(read_codex(io.BytesIO(red_trace), red_ev), "codex-exec-json")
            red_json = json.dumps(red_report, ensure_ascii=False, indent=2)
            self.assertEqual(raw_json, red_json)

    def test_fast_child_race_still_captures_exact_patch_versions(self):
        with tempfile.TemporaryDirectory() as outer:
            ws = Path(outer) / "workspace"
            ws.mkdir()
            before_bytes = b"def add(a, b):\n    return a - b\n"
            after_bytes = b"def add(a, b):\n    return a + b\n"
            (ws / "calc.py").write_bytes(before_bytes)
            harness = Path(outer) / "harness.py"
            harness.write_text(MOCK_HARNESS, encoding="utf-8")

            # No lockstep ack — child writes file immediately between started and completed.
            result = capture_trace([sys.executable, str(harness), "fast_single_patch"], ws)
            self.assertEqual(result.returncode, 0)
            ev_obj = json.loads(result.evidence_bytes.decode("utf-8"))
            self.assertEqual(
                ev_obj["events"],
                {
                    "4": {
                        "versions": [
                            [hashlib.sha256(before_bytes).hexdigest(), hashlib.sha256(after_bytes).hexdigest()]
                        ]
                    }
                },
            )
            report = diagnose(read_codex(io.BytesIO(result.trace_bytes), result.evidence_bytes), "codex-exec-json")
            self.assertEqual(report["sessions"][0]["coverage"]["versioned"], 1)

    def test_conservative_omission_on_anomalies_and_opaque_contamination(self):
        with tempfile.TemporaryDirectory() as outer:
            ws = Path(outer) / "workspace"
            ws.mkdir()
            (ws / "calc.py").write_text("v1\n", encoding="utf-8")
            harness = Path(outer) / "harness.py"
            harness.write_text(MOCK_HARNESS, encoding="utf-8")

            result = _run_lockstep(ws, harness, "anomalies")
            self.assertEqual(result.returncode, 0)
            ev_obj = json.loads(result.evidence_bytes.decode("utf-8"))
            # Every anomalous patch and free-text message MUST be omitted (never fabricated).
            self.assertEqual(ev_obj["events"], {})
            report = diagnose(read_codex(io.BytesIO(result.trace_bytes), result.evidence_bytes), "codex-exec-json")
            self.assertEqual(report["sessions"][0]["coverage"]["versioned"], 0)

    def test_opaque_mutated_drift_omits_versions_conservatively(self):
        with tempfile.TemporaryDirectory() as tmp:
            ws = Path(tmp)
            (ws / "a.py").write_text("v1\n", encoding="utf-8")
            collector = SidecarCollector(ws)

            def feed(row):
                collector.observe_line((json.dumps(row) + "\n").encode("utf-8"))

            feed({"type": "thread.started", "thread_id": "t1"})
            feed({"type": "turn.started"})
            # Opaque command mutates a.py (taints opaque_mutated).
            feed({"type": "item.started", "item": {
                "id": "op1", "type": "command_execution", "command": "sed -i '' 's/v1/v2/' a.py", "status": "in_progress",
            }})
            (ws / "a.py").write_text("v2\n", encoding="utf-8")
            feed({"type": "item.completed", "item": {
                "id": "op1", "type": "command_execution", "command": "sed -i '' 's/v1/v2/' a.py",
                "exit_code": 0, "aggregated_output": "", "status": "completed",
            }})
            # Now disk drifts BEFORE patch.started is observed -> cannot distinguish opaque side-effect from patch race!
            (ws / "a.py").write_text("v3\n", encoding="utf-8")
            feed({"type": "item.started", "item": {
                "id": "p1", "type": "file_change", "changes": [{"path": "a.py", "kind": "update"}], "status": "in_progress",
            }})
            feed({"type": "item.completed", "item": {
                "id": "p1", "type": "file_change", "changes": [{"path": "a.py", "kind": "update"}], "status": "completed",
            }})
            feed({"type": "turn.completed"})
            self.assertEqual(collector.events, {})

    def test_redact_preserves_distinct_receipts_and_rejects_bad_evidence(self):
        def make_line(obj):
            return (json.dumps(obj) + "\n").encode("utf-8")

        raw = b"".join([
            make_line({"type": "thread.started", "thread_id": "private-tid"}),
            make_line({"type": "turn.started"}),
            make_line({"type": "item.started", "item": {
                "id": "c1", "type": "command_execution",
                "command": "/Users/alice/.venv/bin/python3 -m unittest test_calc", "status": "in_progress",
            }}),
            make_line({"type": "item.completed", "item": {
                "id": "c1", "type": "command_execution",
                "command": "/Users/alice/.venv/bin/python3 -m unittest test_calc",
                "exit_code": 1, "status": "failed",
                "aggregated_output": "FAIL: test_a\nAssertionError: secret-val-1\nRan 1 test in 0.001s\n\nFAILED (failures=1)\n",
            }}),
            make_line({"type": "item.completed", "item": {
                "id": "m1", "type": "agent_message", "text": "secret keep",
            }}),
            make_line({"type": "item.started", "item": {
                "id": "c2", "type": "command_execution",
                "command": "/Users/alice/.venv/bin/python3 -m unittest test_calc", "status": "in_progress",
            }}),
            make_line({"type": "item.completed", "item": {
                "id": "c2", "type": "command_execution",
                "command": "/Users/alice/.venv/bin/python3 -m unittest test_calc",
                "exit_code": 1, "status": "failed",
                "aggregated_output": "FAIL: test_b\nAssertionError: secret-val-2\nRan 1 test in 0.001s\n\nFAILED (failures=1)\n",
            }}),
            make_line({"type": "item.completed", "item": {
                "id": "m2", "type": "agent_message", "text": "secret fix",
            }}),
            b"private-corrupt-line\n",
            make_line({"type": "turn.completed"}),
        ])
        snap = "a" * 64
        suite = "b" * 64
        raw_ev = json.dumps({
            "schema": "agentprobe.evidence.v1",
            "trace_sha256": hashlib.sha256(raw).hexdigest(),
            "events": {
                "4": {"suite": suite},
                "5": {"decision": "keep", "snapshot": snap},
                "7": {"suite": suite},
                "8": {"decision": "fix", "snapshot": snap},
            },
        }).encode("utf-8")

        red_raw, red_ev = redact_trace(raw, raw_ev)
        assert red_ev is not None
        for secret in (b"alice", b"private", b"secret-val"):
            self.assertNotIn(secret, red_raw)
        # Reversal must STILL be a miss because receipts r1 != r2 were preserved!
        raw_diag = diagnose(read_codex(io.BytesIO(raw), raw_ev), "codex-exec-json")
        red_diag = diagnose(read_codex(io.BytesIO(red_raw), red_ev), "codex-exec-json")
        self.assertEqual(raw_diag, red_diag)
        self.assertEqual(red_diag["sessions"][0]["metrics"]["reversal"]["hits"], 0)
        self.assertEqual(red_diag["sessions"][0]["metrics"]["reversal"]["opportunities"], 1)

        with self.assertRaises(ValueError):
            redact_trace(raw + b"\n", raw_ev)

    def test_cli_capture_and_redact_end_to_end_and_guardrails(self):
        with tempfile.TemporaryDirectory() as outer:
            ws = Path(outer) / "ws"
            ws.mkdir()
            (ws / "calc.py").write_text("def add(a, b):\n    return a - b\n", encoding="utf-8")
            harness = Path(outer) / "harness.py"
            harness.write_text(MOCK_HARNESS, encoding="utf-8")

            raw_trace = Path(outer) / "raw.jsonl"
            raw_ev = Path(outer) / "raw.evidence.json"
            red_trace = Path(outer) / "clean.jsonl"
            red_ev = Path(outer) / "clean.evidence.json"
            report_md = Path(outer) / "report.md"

            # Guardrail: refusing output file inside controlled workspace.
            bad = subprocess.run(
                [
                    sys.executable, "-m", "agentprobe", "trace", "--capture",
                    "--workspace", str(ws),
                    "--trace-out", str(ws / "inside.jsonl"),
                    "--evidence-out", str(raw_ev),
                    "--", sys.executable, str(harness), "fast_single_patch",
                ],
                cwd=ROOT, stdout=subprocess.PIPE, stderr=subprocess.PIPE,
            )
            self.assertEqual(bad.returncode, 2)
            self.assertFalse((ws / "inside.jsonl").exists())

            # Full CLI capture + inline redaction + markdown report.
            ok = subprocess.run(
                [
                    sys.executable, "-m", "agentprobe", "trace", "--capture",
                    "--workspace", str(ws),
                    "--trace-out", str(raw_trace),
                    "--evidence-out", str(raw_ev),
                    "--redact-trace", str(red_trace),
                    "--redact-evidence", str(red_ev),
                    "--format", "markdown",
                    "--out", str(report_md),
                    "--", sys.executable, str(harness), "fast_single_patch",
                ],
                cwd=ROOT, stdout=subprocess.PIPE, stderr=subprocess.PIPE,
            )
            self.assertEqual(ok.returncode, 0, ok.stderr.decode("utf-8", "replace"))
            self.assertEqual(ok.stdout, b"")
            self.assertIn("文件版本覆盖 1/1", report_md.read_text(encoding="utf-8"))

            # Standalone --redact CLI produces byte-identical diagnosis JSON.
            red_trace_2 = Path(outer) / "clean2.jsonl"
            red_ev_2 = Path(outer) / "clean2.evidence.json"
            ok_red = subprocess.run(
                [
                    sys.executable, "-m", "agentprobe", "trace",
                    "--redact", str(raw_trace),
                    "--evidence", str(raw_ev),
                    "--trace-out", str(red_trace_2),
                    "--evidence-out", str(red_ev_2),
                    "--workspace", str(ws),
                ],
                cwd=ROOT, stdout=subprocess.PIPE, stderr=subprocess.PIPE,
            )
            self.assertEqual(ok_red.returncode, 0, ok_red.stderr.decode("utf-8", "replace"))
            d1 = subprocess.run(
                [sys.executable, "-m", "agentprobe", "trace", str(raw_trace), "--evidence", str(raw_ev)],
                cwd=ROOT, stdout=subprocess.PIPE, stderr=subprocess.PIPE, check=True,
            ).stdout
            d2 = subprocess.run(
                [sys.executable, "-m", "agentprobe", "trace", str(red_trace_2), "--evidence", str(red_ev_2)],
                cwd=ROOT, stdout=subprocess.PIPE, stderr=subprocess.PIPE, check=True,
            ).stdout
            self.assertEqual(d1, d2)

    def test_pytest_and_discover_suite_fingerprints_and_symlink_safety(self):
        with tempfile.TemporaryDirectory() as outer:
            ws = Path(outer) / "ws"
            (ws / "tests").mkdir(parents=True)
            (ws / "app.py").write_text("VALUE = 1\n", encoding="utf-8")
            (ws / "conftest.py").write_text("# root fixture\n", encoding="utf-8")
            (ws / "pytest.ini").write_text("[pytest]\n", encoding="utf-8")
            (ws / "tests" / "__init__.py").write_text("", encoding="utf-8")
            (ws / "tests" / "test_app.py").write_text("def test_v():\n    assert True\n", encoding="utf-8")

            p_spec = parse_test_command("uv run pytest -q tests/test_app.py::test_v")
            d_spec = parse_test_command("python3 -m unittest discover -s tests -p 'test_*.py'")
            assert p_spec is not None and d_spec is not None
            snap1 = scan_workspace(ws)
            fp_p1 = compute_suite_fingerprint(p_spec, snap1)
            fp_d1 = compute_suite_fingerprint(d_spec, snap1)
            self.assertIsNotNone(fp_p1)
            self.assertIsNotNone(fp_d1)
            self.assertNotEqual(fp_p1, fp_d1)

            # Editing SUT leaves both suite fingerprints unchanged.
            (ws / "app.py").write_text("VALUE = 2\n", encoding="utf-8")
            snap2 = scan_workspace(ws)
            self.assertEqual(fp_p1, compute_suite_fingerprint(p_spec, snap2))
            self.assertEqual(fp_d1, compute_suite_fingerprint(d_spec, snap2))

            # Editing conftest.py changes pytest suite fingerprint but NOT unittest discover fingerprint.
            (ws / "conftest.py").write_text("# changed fixture\n", encoding="utf-8")
            snap3 = scan_workspace(ws)
            self.assertNotEqual(fp_p1, compute_suite_fingerprint(p_spec, snap3))
            self.assertEqual(fp_d1, compute_suite_fingerprint(d_spec, snap3))

            # Symlink target or path escape inside file_change must omit versions.
            outside = Path(outer) / "outside.py"
            outside.write_text("secret = 1\n", encoding="utf-8")
            link = ws / "linked.py"
            link.symlink_to(outside)

            collector = SidecarCollector(ws)
            for row in [
                {"type": "thread.started", "thread_id": "sym"},
                {"type": "turn.started"},
                {"type": "item.started", "item": {
                    "id": "p_sym", "type": "file_change",
                    "changes": [{"path": "linked.py", "kind": "update"}], "status": "in_progress",
                }},
                {"type": "item.completed", "item": {
                    "id": "p_sym", "type": "file_change",
                    "changes": [{"path": "linked.py", "kind": "update"}], "status": "completed",
                }},
                {"type": "item.started", "item": {
                    "id": "p_esc", "type": "file_change",
                    "changes": [{"path": "../outside.py", "kind": "update"}], "status": "in_progress",
                }},
                {"type": "item.completed", "item": {
                    "id": "p_esc", "type": "file_change",
                    "changes": [{"path": "../outside.py", "kind": "update"}], "status": "completed",
                }},
                {"type": "turn.completed"},
            ]:
                collector.observe_line((json.dumps(row) + "\n").encode("utf-8"))
            self.assertEqual(collector.events, {})

    def test_timeout_codex_command_builder_and_existing_examples_redaction(self):
        with tempfile.TemporaryDirectory() as tmp:
            with self.assertRaises(TimeoutError):
                capture_trace([sys.executable, "-c", "import time; time.sleep(5)"], tmp, timeout=0.1)

        cmd = build_codex_command("solve", model="gpt-5", effort="low")
        self.assertEqual(cmd[:2], ["codex", "exec"])
        self.assertIn("--json", cmd)
        self.assertIn("--ephemeral", cmd)
        self.assertEqual(cmd[-1], "solve")
        env = build_codex_env({"PATH": "/usr/bin", "HOME": "/home/u", "OPENAI_API_KEY": "secret", "HTTPS_PROXY": "http://p"})
        self.assertNotIn("OPENAI_API_KEY", env)
        self.assertEqual(env["HTTPS_PROXY"], "http://p")

        # Redacting existing M1 examples preserves byte-exact diagnosis.
        for name, has_ev in (("codex-0.180.0", False), ("synthetic", True)):
            raw = (TRACE_DATA / f"{name}.jsonl").read_bytes()
            ev = (TRACE_DATA / f"{name}.evidence.json").read_bytes() if has_ev else None
            red_raw, red_ev = redact_trace(raw, ev)
            self.assertEqual(
                diagnose(read_codex(io.BytesIO(raw), ev), "codex-exec-json"),
                diagnose(read_codex(io.BytesIO(red_raw), red_ev), "codex-exec-json"),
            )

    def test_multistep_capture_example_artifacts_contract(self):
        raw = (TRACE_DATA / "multistep-capture.jsonl").read_bytes()
        ev = (TRACE_DATA / "multistep-capture.evidence.json").read_bytes()
        md_text = (TRACE_DATA / "multistep-capture.md").read_text(encoding="utf-8")

        for leak in (b"/Users/", b"/var/folders", b"/tmp/", b"/private/"):
            self.assertNotIn(leak, raw)
            self.assertNotIn(leak, ev)

        ev_obj = json.loads(ev.decode("utf-8"))
        self.assertEqual(ev_obj["schema"], "agentprobe.evidence.v1")
        self.assertEqual(ev_obj["trace_sha256"], hashlib.sha256(raw).hexdigest())

        report = diagnose(read_codex(io.BytesIO(raw), ev), "codex-exec-json")
        preface, body = md_text.split("\n\n", 1)
        self.assertIn("受控本地重放实采", preface)
        self.assertEqual(body, markdown(report) + "\n")

        s = report["sessions"][0]
        self.assertTrue(s["bounded"])
        self.assertEqual(s["correctness"], "unknown")
        self.assertEqual(s["coverage"], dict(
            events=51, issues=0, calls=22, linked_results=22,
            changes=4, versioned=4, tests=7, conclusive=7,
        ))
        expected = {
            "rewrite": (1, 3),
            "oscillation": (1, 3),
            "reversal": (1, 2),
            "regression": (1, 1),
            "repeat": (1, 6),
        }
        for key, (hits, opps) in expected.items():
            m = s["metrics"][key]
            self.assertEqual(m["status"], "assessed", key)
            self.assertEqual(m["coverage"], 1.0, key)
            self.assertEqual((m["hits"], m["opportunities"]), (hits, opps), key)

        # Without evidence, oscillation, reversal, and regression remain unknown.
        no_ev = diagnose(read_codex(io.BytesIO(raw)), "codex-exec-json")["sessions"][0]
        for key in ("oscillation", "reversal", "regression"):
            self.assertEqual(no_ev["metrics"][key]["status"], "unknown", key)


if __name__ == "__main__":
    unittest.main()
