"""Shared JSON encoding and Chat Completions transport."""
import json
import os
import urllib.request


def dump(x):
    return json.dumps(x, ensure_ascii=False)


def request(messages, model):
    body = dump(dict(model=model, messages=messages, stream=False)).encode()
    headers = {"Content-Type": "application/json"}
    if os.getenv("PROBE_KEY"):
        headers["Authorization"] = "Bearer " + os.environ["PROBE_KEY"]
    req = urllib.request.Request(os.environ["PROBE_URL"], data=body, headers=headers)
    with urllib.request.urlopen(req, timeout=120) as response:
        return json.load(response)["choices"][0]["message"]["content"]
