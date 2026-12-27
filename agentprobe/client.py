"""Shared JSON encoding, Chat Completions / stdio transports, and replay verification."""
import json
import math
import os
from pathlib import Path
import re
import sys
import time
import urllib.error
import urllib.request

EFFORTS = ("none", "low", "medium", "high", "xhigh", "max")
USAGE_FIELDS = ("prompt_tokens", "completion_tokens", "reasoning_tokens", "total_tokens")
ROW_USAGE_FIELDS = ("calls",) + USAGE_FIELDS
RETRYABLE_STATUSES = frozenset({408, 429, 500, 502, 503, 504})
MAX_RETRY_DELAY = 60.0
_FENCE_OPEN = re.compile(r"```(?:json)?[ \t]*$", re.IGNORECASE)


class Reply(str):
    """Assistant text carrying optional normalized token usage and response metadata."""

    def __new__(
        cls,
        text,
        *,
        usage=None,
        response_model=None,
        finish_reason=None,
        reasoning_content=None,
    ):
        obj = super().__new__(cls, text)
        obj.usage = usage
        obj.response_model = response_model
        obj.finish_reason = finish_reason
        obj.reasoning_content = reasoning_content
        return obj


def dump(x):
    return json.dumps(x, ensure_ascii=False)


def _is_nonneg_int(val):
    return type(val) is int and val >= 0


def _strip_code_fence(raw):
    text = raw.strip()
    if not text.startswith("```"):
        return raw
    lines = text.splitlines()
    if len(lines) < 3 or not _FENCE_OPEN.fullmatch(lines[0]) or lines[-1].strip() != "```":
        return raw
    inner = lines[1:-1]
    if any(line.strip().startswith("```") for line in inner):
        return raw
    return "\n".join(inner)


def parse_action(raw):
    if not isinstance(raw, str):
        raise ValueError("action must be a JSON object")
    text = _strip_code_fence(raw)
    action = json.loads(text, parse_constant=lambda x: int(x))
    if not isinstance(action, dict):
        raise ValueError("action must be a JSON object")
    json.dumps(action, allow_nan=False, ensure_ascii=False).encode()
    return action


def normalize_usage(raw):
    """Normalize provider usage payloads into four non-negative integer counters."""
    if not isinstance(raw, dict):
        return None
    prompt = raw.get("prompt_tokens") if _is_nonneg_int(raw.get("prompt_tokens")) else None
    completion = raw.get("completion_tokens") if _is_nonneg_int(raw.get("completion_tokens")) else None
    total = raw.get("total_tokens") if _is_nonneg_int(raw.get("total_tokens")) else None
    reasoning = None
    details = raw.get("completion_tokens_details")
    if isinstance(details, dict) and _is_nonneg_int(details.get("reasoning_tokens")):
        reasoning = details["reasoning_tokens"]
    elif _is_nonneg_int(raw.get("reasoning_tokens")):
        reasoning = raw["reasoning_tokens"]
    if prompt is None and completion is None and reasoning is None and total is None:
        return None
    prompt = 0 if prompt is None else prompt
    completion = 0 if completion is None else completion
    reasoning = 0 if reasoning is None else reasoning
    if total is None:
        total = prompt + completion
    return {
        "prompt_tokens": prompt,
        "completion_tokens": completion,
        "reasoning_tokens": reasoning,
        "total_tokens": total,
    }


def summarize_usage(events):
    """Aggregate per-step usage records into a row-level summary, or None if absent."""
    calls = 0
    totals = {field: 0 for field in USAGE_FIELDS}
    for event in events:
        if isinstance(event, dict) and "usage" in event:
            usage = event["usage"]
            calls += 1
            for field in USAGE_FIELDS:
                totals[field] += usage[field]
    if not calls:
        return None
    return {"calls": calls, **totals}


def verify_usage(row):
    """Validate optional per-step and top-level usage fields and their exact sum."""
    calls = 0
    totals = {field: 0 for field in USAGE_FIELDS}
    for i, event in enumerate(row["events"], 1):
        if "usage" not in event:
            continue
        usage = event["usage"]
        if (not isinstance(usage, dict)
                or set(usage.keys()) != set(USAGE_FIELDS)
                or not all(_is_nonneg_int(usage[field]) for field in USAGE_FIELDS)):
            raise ValueError(f"action {i}: invalid usage")
        calls += 1
        for field in USAGE_FIELDS:
            totals[field] += usage[field]
    if not calls:
        if "usage" in row:
            raise ValueError("unexpected top-level usage without step usage")
        return
    if "usage" not in row:
        raise ValueError("missing top-level usage summary")
    summary = row["usage"]
    if (not isinstance(summary, dict)
            or set(summary.keys()) != set(ROW_USAGE_FIELDS)
            or not all(_is_nonneg_int(summary[field]) for field in ROW_USAGE_FIELDS)):
        raise ValueError("invalid top-level usage")
    if summary["calls"] != calls or any(summary[field] != totals[field] for field in USAGE_FIELDS):
        raise ValueError("usage summary mismatch")


def _resolve_retries(retries):
    if retries is None:
        env = os.getenv("PROBE_RETRIES", "").strip()
        if not env:
            retries = 3
        else:
            try:
                retries = int(env)
            except ValueError as exc:
                raise ValueError("invalid PROBE_RETRIES") from exc
    if type(retries) is not int or retries < 0:
        raise ValueError("invalid retries")
    return retries


def _resolve_timeout(timeout):
    if timeout is None:
        env = os.getenv("PROBE_TIMEOUT", "").strip()
        if not env:
            timeout = 120
        else:
            try:
                timeout = float(env)
            except ValueError as exc:
                raise ValueError("invalid PROBE_TIMEOUT") from exc
    if type(timeout) not in (int, float) or not math.isfinite(timeout) or timeout <= 0:
        raise ValueError("invalid timeout")
    return timeout


def _retry_after_delay(headers):
    if not headers:
        return None
    raw = headers.get("Retry-After")
    if raw is None and isinstance(headers, dict):
        for k, v in headers.items():
            if isinstance(k, str) and k.lower() == "retry-after":
                raw = v
                break
    if raw is None:
        return None
    try:
        val = float(str(raw).strip())
    except ValueError:
        return None
    if not math.isfinite(val) or val < 0:
        return None
    return min(val, MAX_RETRY_DELAY)


def request(
    messages,
    model,
    *,
    effort=None,
    retries=None,
    backoff=0.5,
    timeout=None,
    sleep=None,
    opener=None,
):
    if effort is not None and effort not in EFFORTS:
        raise ValueError("invalid effort")
    retries = _resolve_retries(retries)
    timeout = _resolve_timeout(timeout)
    if type(backoff) not in (int, float) or not math.isfinite(backoff) or backoff < 0:
        raise ValueError("invalid backoff")
    sleep_fn = time.sleep if sleep is None else sleep
    open_fn = urllib.request.urlopen if opener is None else opener
    payload = dict(model=model, messages=messages, stream=False)
    if effort is not None:
        payload["reasoning_effort"] = effort
    body = dump(payload).encode()
    headers = {"Content-Type": "application/json"}
    if os.getenv("PROBE_KEY"):
        headers["Authorization"] = "Bearer " + os.environ["PROBE_KEY"]
    url = os.environ["PROBE_URL"]
    for attempt in range(retries + 1):
        req = urllib.request.Request(url, data=body, headers=headers)
        try:
            with open_fn(req, timeout=timeout) as response:
                data = json.load(response)
            break
        except urllib.error.HTTPError as exc:
            if exc.code not in RETRYABLE_STATUSES or attempt >= retries:
                raise
            delay = _retry_after_delay(exc.headers)
            if delay is None:
                delay = min(backoff * (2 ** attempt), MAX_RETRY_DELAY)
            try:
                exc.close()
            except Exception:
                pass
            sleep_fn(delay)
        except (TimeoutError, ConnectionError, urllib.error.URLError):
            if attempt >= retries:
                raise
            sleep_fn(min(backoff * (2 ** attempt), MAX_RETRY_DELAY))
    choice = data["choices"][0]
    message = choice["message"]
    content = message["content"]
    if not isinstance(content, str):
        raise TypeError("missing assistant text")
    usage = normalize_usage(data.get("usage"))
    response_model = data.get("model") if isinstance(data.get("model"), str) else None
    finish_reason = choice.get("finish_reason") if isinstance(choice.get("finish_reason"), str) else None
    reasoning_content = message.get("reasoning_content") if isinstance(message.get("reasoning_content"), str) else None
    return Reply(
        content,
        usage=usage,
        response_model=response_model,
        finish_reason=finish_reason,
        reasoning_content=reasoning_content,
    )


def stdio_client(messages, model):
    """Line protocol for a live external agent. Never evaluate a shell command."""
    prompt = messages if len(messages) == 2 else messages[-1:]
    print(dump({"messages": prompt}), flush=True)
    reply = sys.stdin.readline()
    if not reply:
        raise EOFError
    return reply.strip()


def run_key(case, variant, seed, model, effort=None):
    return (case, variant, seed, model, effort)


def load_resume_keys(path, replay_fn, parser):
    """Validate an existing JSONL transcript file and return completed non-error run keys."""
    path = Path(path)
    if not path.exists():
        return set(), False
    try:
        text = path.read_text(encoding="utf8")
    except OSError as exc:
        parser.error(f"{path}: {exc}")
    completed = set()
    for i, line in enumerate(text.splitlines(), 1):
        try:
            row = json.loads(line)
            if not isinstance(row, dict):
                raise ValueError("invalid transcript")
            if row.get("kind") == "error":
                if not isinstance(row.get("case"), str):
                    raise ValueError("invalid error transcript")
                continue
            replay_fn(row)
            completed.add(run_key(row["case"], row["variant"], row["seed"], row["model"], row.get("effort")))
        except (KeyError, TypeError, ValueError) as exc:
            parser.error(f"{path}:{i}: {exc}")
    needs_newline = bool(text) and not text.endswith("\n")
    return completed, needs_newline


def verify_files(paths, replay_fn, parser, *, summary=False, case_filter=None, include_errors=False):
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
                if case_filter is not None and row.get("case") not in case_filter:
                    continue
                if row.get("kind") == "error":
                    if not isinstance(row.get("case"), str):
                        raise ValueError("invalid error transcript")
                    if summary:
                        errors += 1
                        if include_errors:
                            rows.append(row)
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
