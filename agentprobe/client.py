"""Shared JSON encoding, Chat Completions / stdio transports, and replay verification."""
import json
import os
from pathlib import Path
import sys
import urllib.request

EFFORTS = ("high", "max")


def dump(x):
    return json.dumps(x, ensure_ascii=False)


def parse_action(raw):
    action = json.loads(raw, parse_constant=lambda x: int(x))
    if not isinstance(action, dict):
        raise ValueError("action must be a JSON object")
    json.dumps(action, allow_nan=False, ensure_ascii=False).encode()
    return action


def request(messages, model, *, effort=None):
    payload = dict(model=model, messages=messages, stream=False)
    if effort is not None:
        payload["reasoning_effort"] = effort
    body = dump(payload).encode()
    headers = {"Content-Type": "application/json"}
    if os.getenv("PROBE_KEY"):
        headers["Authorization"] = "Bearer " + os.environ["PROBE_KEY"]
    req = urllib.request.Request(os.environ["PROBE_URL"], data=body, headers=headers)
    with urllib.request.urlopen(req, timeout=120) as response:
        return json.load(response)["choices"][0]["message"]["content"]


def stdio_client(messages, model):
    """Line protocol for a live external agent. Never evaluate a shell command."""
    prompt = messages if len(messages) == 2 else messages[-1:]
    print(dump({"messages": prompt}), flush=True)
    reply = sys.stdin.readline()
    if not reply:
        raise EOFError
    return reply.strip()


def verify_files(paths, replay_fn, parser, *, summary=False):
    """Verify one or more JSONL transcript files using replay_fn."""
    checked = errors = 0
    rows = []
    for path in paths:
        try:
            text = Path(path).read_text(encoding="utf8")
        except OSError as exc:
            parser.error(f"{path}: {exc}")
        for i, line in enumerate(text.splitlines(), 1):
            try:
                row = json.loads(line)
                if not isinstance(row, dict):
                    raise ValueError("invalid transcript")
                if summary and row.get("case") != "oscillation":
                    continue
                if row.get("kind") == "error":
                    if summary:
                        errors += 1
                        continue
                    parser.error(f"{path}:{i}: infrastructure error; rerun before verification")
                replay_fn(row)
                if summary:
                    rows.append(row)
            except (KeyError, TypeError, ValueError) as exc:
                parser.error(f"{path}:{i}: {exc}")
            checked += 1
    if not checked:
        parser.error(f"no eligible records ({errors} infrastructure errors)")
    return checked, errors, rows
