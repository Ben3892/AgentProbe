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
STEP_OPTIONAL_INT_FIELDS = ("cached_tokens", "uncached_prompt_tokens", "latency_ms")
STEP_METADATA_FIELDS = ("response_model", "service_tier", "effective_effort", "finish_reason")
STEP_USAGE_ALLOWED_FIELDS = frozenset(USAGE_FIELDS + STEP_OPTIONAL_INT_FIELDS + STEP_METADATA_FIELDS)
ROW_METADATA_MAP = (
    ("response_model", "response_models"),
    ("service_tier", "service_tiers"),
    ("effective_effort", "effective_efforts"),
    ("finish_reason", "finish_reasons"),
)
RETRYABLE_STATUSES = frozenset({408, 429, 500, 502, 503, 504})
MAX_RETRY_DELAY = 60.0
_FENCE_OPEN = re.compile(r"```(?:json)?[ \t]*$", re.IGNORECASE)


def _is_nonneg_int(val):
    return type(val) is int and val >= 0


def _is_nonempty_str(val):
    return isinstance(val, str) and bool(val.strip())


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
        service_tier=None,
        effective_effort=None,
        latency_ms=None,
    ):
        obj = super().__new__(cls, text)
        if isinstance(usage, dict):
            enriched = dict(usage)
            if _is_nonneg_int(latency_ms) and "latency_ms" not in enriched:
                enriched["latency_ms"] = latency_ms
            for field, value in (
                ("response_model", response_model),
                ("service_tier", service_tier),
                ("effective_effort", effective_effort),
                ("finish_reason", finish_reason),
            ):
                if _is_nonempty_str(value) and field not in enriched:
                    enriched[field] = value
            obj.usage = enriched
        else:
            obj.usage = usage
        obj.response_model = response_model
        obj.finish_reason = finish_reason
        obj.reasoning_content = reasoning_content
        obj.service_tier = service_tier
        obj.effective_effort = effective_effort
        obj.latency_ms = latency_ms
        return obj


def dump(x):
    return json.dumps(x, ensure_ascii=False)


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


def _first_nonneg_int(*values):
    for val in values:
        if _is_nonneg_int(val):
            return val
    return None


def _first_nonempty_str(*values):
    for val in values:
        if _is_nonempty_str(val):
            return val
    return None


def _extract_effective_effort(data):
    if not isinstance(data, dict):
        return None
    val = _first_nonempty_str(
        data.get("effective_effort"),
        data.get("reasoning_effort"),
        data.get("reasoningEffort"),
    )
    if val is not None:
        return val
    reasoning = data.get("reasoning")
    if isinstance(reasoning, dict):
        return _first_nonempty_str(reasoning.get("effort"))
    return None


def normalize_usage(raw):
    """Normalize provider usage payloads into core counters and optional audit metadata."""
    if not isinstance(raw, dict):
        return None
    prompt = _first_nonneg_int(
        raw.get("prompt_tokens"),
        raw.get("input_tokens"),
        raw.get("inputTokens"),
    )
    completion = _first_nonneg_int(
        raw.get("completion_tokens"),
        raw.get("output_tokens"),
        raw.get("outputTokens"),
    )
    total = _first_nonneg_int(
        raw.get("total_tokens"),
        raw.get("totalTokens"),
    )
    comp_details = raw.get("completion_tokens_details")
    out_details = raw.get("output_tokens_details")
    reasoning = _first_nonneg_int(
        comp_details.get("reasoning_tokens") if isinstance(comp_details, dict) else None,
        out_details.get("reasoning_tokens") if isinstance(out_details, dict) else None,
        raw.get("reasoning_tokens"),
        raw.get("reasoningOutputTokens"),
    )
    if prompt is None and completion is None and reasoning is None and total is None:
        return None
    prompt = 0 if prompt is None else prompt
    completion = 0 if completion is None else completion
    reasoning = 0 if reasoning is None else reasoning
    if total is None:
        total = prompt + completion
    out = {
        "prompt_tokens": prompt,
        "completion_tokens": completion,
        "reasoning_tokens": reasoning,
        "total_tokens": total,
    }
    prompt_details = raw.get("prompt_tokens_details")
    input_details = raw.get("input_tokens_details")
    cached = _first_nonneg_int(
        prompt_details.get("cached_tokens") if isinstance(prompt_details, dict) else None,
        input_details.get("cached_tokens") if isinstance(input_details, dict) else None,
        raw.get("cached_tokens"),
        raw.get("cachedInputTokens"),
        raw.get("cached_input_tokens"),
    )
    if cached is not None and cached <= prompt:
        out["cached_tokens"] = cached
        out["uncached_prompt_tokens"] = prompt - cached
    latency = _first_nonneg_int(raw.get("latency_ms"))
    if latency is not None:
        out["latency_ms"] = latency
    for field, candidates in (
        ("response_model", (raw.get("response_model"),)),
        ("service_tier", (raw.get("service_tier"), raw.get("serviceTier"))),
        ("effective_effort", (raw.get("effective_effort"), raw.get("reasoning_effort"), raw.get("reasoningEffort"))),
        ("finish_reason", (raw.get("finish_reason"), raw.get("finishReason"))),
    ):
        val = _first_nonempty_str(*candidates)
        if val is not None:
            out[field] = val
    return out


def summarize_usage(events):
    """Aggregate per-step usage records into a row-level summary, or None if absent."""
    calls = 0
    totals = {field: 0 for field in USAGE_FIELDS}
    cached_count = 0
    cached_total = 0
    latency_count = 0
    latency_total = 0
    metadata_lists = {row_key: [] for _, row_key in ROW_METADATA_MAP}
    for event in events:
        if isinstance(event, dict) and isinstance(event.get("usage"), dict):
            usage = event["usage"]
            calls += 1
            for field in USAGE_FIELDS:
                totals[field] += usage[field]
            if "cached_tokens" in usage:
                cached_count += 1
                cached_total += usage["cached_tokens"]
            if "latency_ms" in usage:
                latency_count += 1
                latency_total += usage["latency_ms"]
            for step_key, row_key in ROW_METADATA_MAP:
                if step_key in usage:
                    val = usage[step_key]
                    if val not in metadata_lists[row_key]:
                        metadata_lists[row_key].append(val)
    if not calls:
        return None
    summary = {"calls": calls, **totals}
    if cached_count == calls:
        summary["cached_tokens"] = cached_total
        summary["uncached_prompt_tokens"] = totals["prompt_tokens"] - cached_total
    if latency_count == calls:
        summary["latency_ms"] = latency_total
    for _, row_key in ROW_METADATA_MAP:
        values = metadata_lists[row_key]
        if values:
            summary[row_key] = values
            if row_key == "response_models":
                summary["rerouted"] = len(values) > 1
    return summary


def verify_usage(row):
    """Validate optional per-step and top-level usage fields and their exact sum."""
    calls = 0
    totals = {field: 0 for field in USAGE_FIELDS}
    cached_count = 0
    cached_total = 0
    latency_count = 0
    latency_total = 0
    metadata_lists = {row_key: [] for _, row_key in ROW_METADATA_MAP}
    for i, event in enumerate(row["events"], 1):
        if "usage" not in event:
            continue
        usage = event["usage"]
        if not isinstance(usage, dict):
            raise ValueError(f"action {i}: invalid usage")
        keys = set(usage.keys())
        if (not set(USAGE_FIELDS).issubset(keys)
                or not keys.issubset(STEP_USAGE_ALLOWED_FIELDS)
                or not all(_is_nonneg_int(usage[field]) for field in USAGE_FIELDS)):
            raise ValueError(f"action {i}: invalid usage")
        if "uncached_prompt_tokens" in usage and "cached_tokens" not in usage:
            raise ValueError(f"action {i}: uncached_prompt_tokens requires cached_tokens")
        if "cached_tokens" in usage:
            cached = usage["cached_tokens"]
            if not _is_nonneg_int(cached) or cached > usage["prompt_tokens"]:
                raise ValueError(f"action {i}: invalid cached_tokens")
            if "uncached_prompt_tokens" in usage:
                uncached = usage["uncached_prompt_tokens"]
                if not _is_nonneg_int(uncached) or uncached != usage["prompt_tokens"] - cached:
                    raise ValueError(f"action {i}: invalid uncached_prompt_tokens")
            cached_count += 1
            cached_total += cached
        if "latency_ms" in usage:
            if not _is_nonneg_int(usage["latency_ms"]):
                raise ValueError(f"action {i}: invalid latency_ms")
            latency_count += 1
            latency_total += usage["latency_ms"]
        for step_key, row_key in ROW_METADATA_MAP:
            if step_key in usage:
                val = usage[step_key]
                if not _is_nonempty_str(val):
                    raise ValueError(f"action {i}: invalid {step_key}")
                if val not in metadata_lists[row_key]:
                    metadata_lists[row_key].append(val)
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
    if not isinstance(summary, dict):
        raise ValueError("invalid top-level usage")
    expected_ints = {"calls": calls, **totals}
    if cached_count == calls:
        expected_ints["cached_tokens"] = cached_total
        expected_ints["uncached_prompt_tokens"] = totals["prompt_tokens"] - cached_total
    if latency_count == calls:
        expected_ints["latency_ms"] = latency_total
    expected_lists = {}
    expected_bools = {}
    for _, row_key in ROW_METADATA_MAP:
        values = metadata_lists[row_key]
        if values:
            expected_lists[row_key] = values
            if row_key == "response_models":
                expected_bools["rerouted"] = len(values) > 1
    expected_keys = set(expected_ints) | set(expected_lists) | set(expected_bools)
    if set(summary.keys()) != expected_keys:
        raise ValueError("invalid top-level usage")
    for key, expected_val in expected_ints.items():
        val = summary[key]
        if not _is_nonneg_int(val):
            raise ValueError("invalid top-level usage")
        if val != expected_val:
            raise ValueError("usage summary mismatch")
    for key, expected_val in expected_bools.items():
        val = summary[key]
        if type(val) is not bool:
            raise ValueError("invalid top-level usage")
        if val is not expected_val:
            raise ValueError("usage summary mismatch")
    for key, expected_val in expected_lists.items():
        val = summary[key]
        if type(val) is not list or not all(_is_nonempty_str(x) for x in val):
            raise ValueError("invalid top-level usage")
        if val != expected_val:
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
    clock=None,
):
    if effort is not None and effort not in EFFORTS:
        raise ValueError("invalid effort")
    retries = _resolve_retries(retries)
    timeout = _resolve_timeout(timeout)
    if type(backoff) not in (int, float) or not math.isfinite(backoff) or backoff < 0:
        raise ValueError("invalid backoff")
    sleep_fn = time.sleep if sleep is None else sleep
    open_fn = urllib.request.urlopen if opener is None else opener
    clock_fn = time.monotonic if clock is None else clock
    payload = dict(model=model, messages=messages, stream=False)
    if effort is not None:
        payload["reasoning_effort"] = effort
    body = dump(payload).encode()
    headers = {"Content-Type": "application/json"}
    if os.getenv("PROBE_KEY"):
        headers["Authorization"] = "Bearer " + os.environ["PROBE_KEY"]
    url = os.environ["PROBE_URL"]
    started = clock_fn()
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
    latency_ms = max(0, round((clock_fn() - started) * 1000))
    choice = data["choices"][0]
    message = choice["message"]
    content = message["content"]
    if not isinstance(content, str):
        raise TypeError("missing assistant text")
    usage = normalize_usage(data.get("usage"))
    response_model = _first_nonempty_str(data.get("model"))
    service_tier = _first_nonempty_str(data.get("service_tier"), data.get("serviceTier"))
    effective_effort = _extract_effective_effort(data)
    finish_reason = _first_nonempty_str(choice.get("finish_reason"))
    reasoning_content = message.get("reasoning_content") if isinstance(message.get("reasoning_content"), str) else None
    return Reply(
        content,
        usage=usage,
        response_model=response_model,
        finish_reason=finish_reason,
        reasoning_content=reasoning_content,
        service_tier=service_tier,
        effective_effort=effective_effort,
        latency_ms=latency_ms,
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
