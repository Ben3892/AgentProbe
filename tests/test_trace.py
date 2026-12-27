"""Offline contract tests. No live Codex, model, or tool execution required."""
import hashlib
import io
import json
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest

from agentprobe.codex import read_codex
from agentprobe.trace import Change, Event, diagnose
from agentprobe.trace_cli import markdown

ROOT = Path(__file__).resolve().parents[1]
DATA = ROOT / "examples" / "trace"
REAL = (DATA / "codex-0.180.0.jsonl").read_bytes()
SYNTHETIC = (DATA / "synthetic.jsonl").read_bytes()
FACTS = (DATA / "synthetic.evidence.json").read_bytes()
START = [{"type": "thread.started", "thread_id": "private"}, {"type": "turn.started"}]
END = [{"type": "turn.completed"}]
PASS = ".\nRan 1 test in 0.001s\n\nOK"
FAIL = "FAIL: test_x\nAssertionError\nRan 1 test in 0.001s\n\nFAILED (failures=1)"
UNIT = "python3 -m unittest test_counter"


def pack(rows):
    return b"".join((r if isinstance(r, bytes) else json.dumps(r).encode()) + b"\n" for r in rows)


def tool(key, name, *, status="completed", result=None, **fields):
    common = dict(id=key, type=name, **fields)
    return [dict(type="item.started", item=dict(common, status="in_progress")),
            dict(type="item.completed", item=dict(common, status=status, **(result or {})))]


def edit(key, *paths, status="completed"):
    return tool(key, "file_change", status=status,
                changes=[dict(path=p, kind="update") for p in paths or ("x.py",)])


def cmd(key, command=UNIT, output=PASS, code=0):
    return tool(key, "command_execution", command=command, status="failed" if code else "completed",
                result=dict(exit_code=code, aggregated_output=output))


def analyze(raw, facts=None):
    return diagnose(read_codex(io.BytesIO(raw), facts), "codex-exec-json")


def session(rows, annotations=None):
    raw = pack(START + rows + END)
    facts = None
    if annotations is not None:
        facts = json.dumps(dict(schema="agentprobe.evidence.v1", events=annotations,
                                trace_sha256=hashlib.sha256(raw).hexdigest())).encode()
    return analyze(raw, facts)["sessions"][0]


def cli(*args, stdin=None):
    return subprocess.run([sys.executable, "-m", "agentprobe", "trace", *args], cwd=ROOT,
                          input=stdin, stdout=subprocess.PIPE, stderr=subprocess.PIPE)


class TraceTests(unittest.TestCase):
    def unknown(self, metric, candidates=None):
        self.assertEqual(metric["status"], "unknown")
        self.assertIsNone(metric["rate"])
        self.assertIsNone(metric["hits"])
        self.assertEqual(metric["opportunities"], 0)
        if candidates is not None:
            self.assertEqual(metric["candidates"], candidates)
            self.assertEqual(metric["coverage"], 0 if candidates else None)

    def test_expected_line_annotations_and_rates(self):
        expected = json.loads((DATA / "expected.json").read_text(encoding="utf-8"))
        for name, report in [("codex-0.180.0", analyze(REAL)), ("synthetic", analyze(SYNTHETIC, FACTS))]:
            self.assertEqual(report["schema"], "agentprobe.trace.v1")
            preface, body = (DATA / f"{name}.md").read_text(encoding="utf-8").split("\n\n", 1)
            self.assertIn("合成" if name == "synthetic" else "实录", preface)
            self.assertEqual(body, markdown(report) + "\n")
            s = report["sessions"][0]
            self.assertTrue(s["bounded"])
            self.assertEqual(s["correctness"], "unknown")
            self.assertEqual(set(s["metrics"]), set(expected[name]))
            for key, metric in s["metrics"].items():
                with self.subTest(name=name, metric=key):
                    labels = expected[name][key]
                    groups = {}
                    for row in metric["observations"]:
                        groups.setdefault(row["result"], []).append(row["events"])
                        self.assertTrue(row["reason"])
                        self.assertEqual(row["basis"], "observed" if key in ("oscillation", "repeat") else "inferred")
                    self.assertEqual(groups, labels)
                    if not labels:
                        self.unknown(metric, 0)
                        continue
                    n = sum(map(len, labels.values()))
                    self.assertEqual(metric["opportunities"], n)
                    self.assertEqual(metric["coverage"], 1)
                    self.assertEqual(metric["rate"], len(labels.get("hit", [])) / n)

    def test_real_event_linkage_and_distinct_test_outcomes(self):
        s = analyze(REAL)["sessions"][0]
        self.assertEqual(s["coverage"], dict(events=22, issues=5, calls=6, linked_results=6,
                                             changes=1, versioned=0, tests=2, conclusive=2))
        events = {e["line"]: e for e in s["events"]}
        for line in (11, 12, 15, 16, 19, 20):
            self.assertEqual(events[line]["call"], events[events[line]["start"]]["call"])
        self.assertEqual(events[11]["test"]["outcome"], "fail")
        self.assertEqual(events[15]["changes"][0]["file"], "f1")
        self.assertEqual(events[19]["test"]["outcome"], "pass")
        self.assertEqual(s["latest_test"], dict(line=19, outcome="pass"))

    def test_raw_stream_does_not_invent_facts(self):
        s = analyze(SYNTHETIC)["sessions"][0]
        self.unknown(s["metrics"]["reversal"], 0)
        self.unknown(s["metrics"]["oscillation"], 3)
        self.unknown(s["metrics"]["regression"], 2)
        self.assertEqual(s["metrics"]["rewrite"]["rate"], 1/3)
        self.assertEqual(s["coverage"]["versioned"], 0)

    def test_separate_sessions_and_physical_line_numbers(self):
        sessions = analyze(REAL + b"\n" + REAL)["sessions"]
        self.assertEqual([s["session"] for s in sessions], ["s1", "s2"])
        self.assertEqual(sessions[1]["events"][0]["line"], 24)
        for s in sessions:
            self.unknown(s["metrics"]["rewrite"], 0)
            self.assertEqual(s["metrics"]["repeat"]["opportunities"], 1)

    def test_next_turn_and_gaps_inside_tools_invalidate_intervals(self):
        s = session(edit("x") + END + START[1:] + edit("y"))
        self.unknown(s["metrics"]["rewrite"], 1)
        self.assertIn(6, s["metrics"]["rewrite"]["observations"][0]["events"])
        start, result = cmd("x")
        s = session([start, b"broken", result])
        self.assertIsNone(s["latest_test"])
        self.assertEqual(s["coverage"]["conclusive"], 0)
        self.assertIn("issue", s["events"][4])

    def test_no_op_discontinuity_and_partial_coverage(self):
        a, b, c = "a"*64, "b"*64, "c"*64
        edits = edit("i") + edit("j") + edit("k") + edit("l")
        s = session(edits, {4: dict(versions=[[a, b]]), 6: dict(versions=[[b, b]]),
                            8: dict(versions=[[b, a]]), 10: dict(versions=[[c, b]])})
        self.assertEqual(s["coverage"]["changes"], 3)
        for key in ("oscillation", "rewrite"):
            metric = s["metrics"][key]
            self.assertEqual(metric["status"], "partial")
            self.assertEqual(metric["coverage"], .5)
            self.assertEqual(metric["rate"], 1)
            self.assertEqual(metric["observations"][0]["events"], [4, 8])
            self.assertEqual(metric["observations"][1]["result"], "unknown")

    def test_partial_fingerprints_in_normalized_events_are_not_versions(self):
        events = [Event(1, "s1", "session"), Event(2, "s1", "turn_start"),
                  Event(3, "s1", "message", decision="keep"),
                  Event(4, "s1", "message", decision="fix"),
                  Event(5, "s1", "result", tool="patch", status="completed",
                        changes=[Change("f1", "update", before="v1")]),
                  Event(6, "s1", "result", tool="patch", status="completed",
                        changes=[Change("f1", "update", before="v2", after="v1")]),
                  Event(7, "s1", "turn_end")]
        s = diagnose(events, "test")["sessions"][0]
        self.assertEqual(s["coverage"]["versioned"], 1)
        self.unknown(s["metrics"]["oscillation"], 1)
        self.unknown(s["metrics"]["reversal"], 1)

    def test_distinct_paths_failed_patches_and_other_tools(self):
        s = session(edit("x", "a", "b") + edit("y", "c") + edit("z", "b"))
        rows = s["metrics"]["rewrite"]["observations"]
        self.assertEqual([(r["file"], r["events"]) for r in rows], [("f2", [4, 8])])
        for gap in [tool("opaque", "mcp_tool_call"), edit("bad", status="failed"),
                    cmd("script", "pytest && echo ok"), cmd("script", "git status"),
                    cmd("test", output=""), [{"type": "new.event"}]]:
            s = session(edit("i") + gap + edit("j"))
            self.unknown(s["metrics"]["rewrite"], 1)
            self.unknown(s["metrics"]["oscillation"], 1)

    def test_malformed_rows_are_barriers_and_can_recover(self):
        for bad in [b"not json", b"\xff", b'{"type":"turn.started","type":"turn.completed"}',
                    b'{"type":NaN}', b'[]', b'{"type":{},"item":[]}', {"type": "item.completed", "item": []},
                    {"type": "item.completed", "item": {"id": "oops", "type": "file_change",
                                                        "changes": ["str"], "status": "completed"}}]:
            with self.subTest(bad=bad):
                s = session(edit("i") + [bad] + edit("j") + edit("k"))
                self.assertIn("issue", s["events"][4])
                r = s["metrics"]["rewrite"]
                self.assertEqual(r["coverage"], .5)
                self.assertEqual(r["rate"], 1)
                self.assertEqual([row["result"] for row in r["observations"]], ["unknown", "hit"])

    def test_missing_start_end_and_failed_turn(self):
        rows = edit("x") + edit("y")
        for stream in [rows + END, START + rows, START + rows + [dict(type="turn.failed")],
                       START[:1] + rows + END]:
            s = analyze(pack(stream))["sessions"][0]
            self.assertFalse(s["bounded"])
            self.unknown(s["metrics"]["rewrite"], 1)

    def test_mismatched_duplicate_or_concurrent_calls(self):
        a, b = edit("a"), edit("b")
        for rows in [a + b[1:], a + a, a[:1] + b + a[1:], a + cmd("t")[:1] + b,
                     a + b[:1] + edit("b", "changed.py")[1:]]:
            s = session(rows)
            self.assertGreater(s["coverage"]["issues"], 0)
            self.unknown(s["metrics"]["rewrite"])

    def test_supported_shells_test_summaries_and_inconclusive_results(self):
        cases = [
            (f"/bin/zsh -lc '{UNIT}'", PASS, 0, "pass"),
            (UNIT, FAIL, 1, "fail"),
            ("python -m pytest tests/ -q", "== 2 passed in 0.03s ==", 0, "pass"),
            ("pytest -q", "E    assert 1 == 2\n1 failed, 1 passed in 0.8s", 1, "fail"),
            ("pytest -q", "1 failed in 0.8s", 1, "unknown"),
            ("pytest -q", "1 passed, 1 warning in 0.4s", 0, "unknown"),
            (UNIT, "Ran 0 tests in 0.1s\nOK", 0, "unknown"),
            (UNIT, "Ran 1 test in 0.1s\nFAILED (errors=1)", 1, "unknown"),
            (UNIT, PASS, 1, "unknown"),
            (UNIT, FAIL, 0, "unknown"),
            (UNIT, PASS, False, "unknown"),
            (UNIT, "PASS", 0, "unknown"),
        ]
        for command, output, code, expected in cases:
            with self.subTest(command=command, output=output, code=code):
                s = session(cmd("x", command, output, code))
                self.assertEqual(s["events"][3]["test"]["outcome"], expected)
                self.assertEqual(s["coverage"]["conclusive"], int(expected != "unknown"))
        for command in ["echo pytest", "pytest; true", "cd x && pytest", "sh -c 'pytest", "pytest | tee out"]:
            self.assertNotIn("test", session(cmd("x", command))["events"][3])

    def test_expanded_safe_test_commands_and_unsafe_rejections(self):
        passing_unit = [
            "python3 -m unittest -v test_counter",
            "python3 -m unittest -q tests.test_counter.CounterTest.test_inc",
            "python3 -m unittest -k test_inc tests/test_counter.py",
            "/bin/zsh -c 'python3 -m unittest discover -s tests -p \"test_*.py\" -v'",
            ".venv/bin/python -m unittest -v test_counter",
            "/opt/venv/bin/python3.12 -m unittest test_counter",
            "uv run python3 -m unittest -v test_counter",
            "uv run --no-sync python -m unittest test_counter",
        ]
        for command in passing_unit:
            with self.subTest(command=command):
                s = session(cmd("x", command, PASS, 0))
                self.assertEqual(s["events"][3]["test"]["outcome"], "pass")
                self.assertEqual(s["events"][3]["test"]["count"], 1)

        pytest_cases = [
            ("pytest -v tests/test_a.py::TestA::test_inc", "== 1 passed in 0.02s ==", 0, "pass", 1),
            ("pytest -q -k 'test_a and not test_b' tests/test_a.py",
             "1 passed, 2 deselected in 0.02s", 0, "pass", 1),
            ("/bin/zsh -lc 'pytest -k \"test_a or test_b\" tests/test_a.py::TestA'",
             "E   assert 1 == 2\n1 failed, 1 passed, 3 deselected in 0.04s", 1, "fail", 2),
            ("uv run pytest -q tests/test_a.py::TestA::test_1", "== 1 passed in 0.01s ==", 0, "pass", 1),
            (".venv/bin/pytest -vx tests/test_a.py", "E   AssertionError: boom\n1 failed in 0.03s", 1, "fail", 1),
            (".venv/bin/python3 -m pytest --tb=short tests/", "== 3 passed in 0.05s ==", 0, "pass", 3),
            ("uv run --frozen python3 -m pytest -q tests/", "== 2 passed in 0.02s ==", 0, "pass", 2),
            ("pytest 'tests/test_a.py::test_param[1]'", "== 1 passed in 0.01s ==", 0, "pass", 1),
            # Deselected without -k/-m must remain unknown; warnings must remain unknown.
            ("pytest -q tests/test_a.py", "1 passed, 2 deselected in 0.02s", 0, "unknown", None),
            ("uv run pytest -q", "1 passed, 1 warning in 0.02s", 0, "unknown", None),
            ("pytest -k test_a", "1 failed, 2 deselected in 0.02s", 1, "unknown", None),
        ]
        for command, output, code, outcome, count in pytest_cases:
            with self.subTest(command=command, output=output):
                s = session(cmd("x", command, output, code))
                self.assertEqual(s["events"][3]["test"]["outcome"], outcome)
                self.assertEqual(s["events"][3]["test"].get("count"), count)

        rejected = [
            "unittest test_counter",
            "pytest tests/test_a.py && echo ok",
            "pytest tests/test_a.py || true",
            "pytest tests/test_a.py; true",
            "pytest tests/test_a.py > out.txt",
            "pytest $(echo tests/test_a.py)",
            'pytest -k "$(touch pwn)"',
            "pytest -k '`touch pwn`'",
            "pytest -p evil_plugin tests/",
            "pytest -o addopts=-x tests/",
            "pytest -c evil.ini tests/",
            "pytest --junitxml=out.xml tests/",
            "pytest --rootdir=.. tests/",
            "pytest ../outside/test_a.py",
            "pytest /etc/test_a.py",
            "uv run --with evil pytest",
            "uv run --directory .. pytest",
            "/bin/zsh -c 'pytest' && echo done",
            "/bin/zsh -c 'pytest' >/tmp/x",
            "python3 -m unittest discover -p test_*.py",
            "python3 -m unittest ../escape.py",
            "python3 -c 'import pytest; pytest.main()'",
            "pytest\necho hi",
        ]
        for command in rejected:
            with self.subTest(rejected=command):
                self.assertNotIn("test", session(cmd("x", command, PASS, 0))["events"][3])

    def test_regression_requires_comparable_results_and_intervening_edit(self):
        suite = {"suite": "a"*64}
        same = {4: suite, 8: suite}
        rows = cmd("x") + edit("y")
        for retest, facts in [
                ([], {4: suite}), (cmd("z", UNIT, FAIL, 1), {4: suite, 8: {"suite": "b"*64}}),
                (cmd("z", UNIT, FAIL.replace("1 test", "2 tests"), 1), same),
                (cmd("z", UNIT, "timeout", 1), same), (cmd("z", UNIT+" -v", FAIL, 1), same),
                ([b"broken"] + cmd("z", UNIT, FAIL, 1), {4: suite, 9: suite})]:
            self.unknown(session(rows + retest, facts)["metrics"]["regression"], 1)
        self.unknown(session(cmd("x") + cmd("z", UNIT, FAIL, 1))["metrics"]["regression"], 0)
        self.assertIsNone(session(rows)["latest_test"])

    def test_decision_evidence_same_snapshot_only(self):
        keep = dict(decision="keep", snapshot="a"*64)
        fix = dict(keep, decision="fix")
        messages = [dict(type="item.completed", item=dict(type="agent_message", id=str(i), text="private"))
                    for i in range(2)]
        s = session(messages, {3: keep, 4: dict(fix, snapshot="b"*64)})
        self.unknown(s["metrics"]["reversal"], 1)
        s = session(messages[:1] + cmd("x", "cat x") + messages[1:], {3: keep, 6: fix})
        self.unknown(s["metrics"]["reversal"], 1)
        s = session(cmd("a") + messages[:1] + cmd("b") + messages[1:], {5: keep, 8: fix})
        self.assertEqual(s["metrics"]["reversal"]["hits"], 1)
        s = session(cmd("a", UNIT, FAIL, 1) + messages[:1] +
                    cmd("b", UNIT, FAIL.replace("test_x", "test_y"), 1) + messages[1:], {5: keep, 8: fix})
        self.assertEqual(s["metrics"]["reversal"]["hits"], 0)
        self.assertNotIn("test_y", json.dumps(s))

    def test_sidecar_must_be_bound_typed_and_valid(self):
        with self.assertRaises(ValueError):
            analyze(SYNTHETIC + b"\n", FACTS)
        for invalid in [b"bad", b"[]", b"{}", b'{"events":NaN}']:
            with self.assertRaises(ValueError):
                analyze(SYNTHETIC, invalid)
        for facts in [{99: {}}, {4: {"versions": []}}, {4: {"versions": [["a", "b"]]}},
                      {4: dict(suite="c"*64)}, {4: {"decision": "fix", "snapshot": "a"*64}}]:
            with self.assertRaises(ValueError):
                session(edit("x"), facts)


class TraceCliTests(unittest.TestCase):
    def test_cli_report_stdin_file_and_exclusive_output(self):
        self.assertEqual(json.loads(cli("-", stdin=REAL).stdout), analyze(REAL))
        with tempfile.TemporaryDirectory() as tmp:
            out = Path(tmp) / "report.md"
            args = [DATA / "synthetic.jsonl", "--evidence", DATA / "synthetic.evidence.json",
                    "--format", "markdown", "--out", out]
            result = cli(*args)
            self.assertEqual(result.returncode, 0, result.stderr)
            self.assertEqual(result.stdout, b"")
            self.assertNotEqual(cli(*args).returncode, 0)
            text = out.read_text(encoding="utf-8")
            self.assertEqual(text, markdown(analyze(SYNTHETIC, FACTS)) + "\n")
            self.assertIn("#9 → #11 → #13", text)
            self.assertIn("33.3%", text)

    def test_missing_empty_and_wrong_input_fail_without_payloads(self):
        for result in [cli(DATA / "missing-secret-file"), cli("-", stdin=b""),
                       cli("-", stdin=b"private-malformed"), cli("-", stdin=b'{"case":"oscillation"}'),
                       cli("-", "--evidence", DATA / "synthetic.evidence.json", stdin=REAL)]:
            self.assertEqual(result.returncode, 2)
            self.assertEqual(result.stdout, b"")
            self.assertNotIn(b"secret", result.stderr)
            self.assertNotIn(b"private", result.stderr)
            self.assertNotIn(b"Traceback", result.stderr)

    def test_payloads_are_data_and_never_echoed_or_executed(self):
        with tempfile.TemporaryDirectory() as tmp:
            marker = Path(tmp) / "private-marker"
            rows = cmd("private-id", f"touch {marker}", "private-output")
            rows += edit("private-call", "/private/path.py")
            rows += [dict(type="item.completed", item=dict(type="agent_message", id="private",
                                                           text="keep private", decision="fix")),
                     dict(type="error", message="private-error"), b"private-raw"]
            for fmt in ("markdown", "json"):
                result = cli("-", "--format", fmt, stdin=pack(START + rows + END))
                self.assertEqual(result.returncode, 0, result.stderr)
                self.assertNotIn(b"private", result.stdout + result.stderr)
                self.assertNotIn(b"touch", result.stdout + result.stderr)
                self.assertFalse(marker.exists())
