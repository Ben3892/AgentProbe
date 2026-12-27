"""Shared JSON encoding and Chat Completions transport."""
import json
import os
import urllib.request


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
