"""V2EX Official API 2.0 collector with pagination, rate-limit backoff, and resume cursors."""
from __future__ import annotations

import argparse
from dataclasses import dataclass, field
from datetime import date, datetime, timedelta, timezone
import hashlib
import json
import os
from pathlib import Path
import re
import tempfile
import time
from typing import Any, Callable, Iterable, Iterator
from urllib.error import HTTPError, URLError
from urllib.parse import urlencode
from urllib.request import HTTPRedirectHandler, Request, build_opener

from . import audit
from .build import prepare, source as validate_source_url
from .intake import (
    TAGS,
    TASKS,
    classify,
    digest,
    group,
    identity,
    plain,
)

ROOT = Path(__file__).resolve().parent
API_BASE = "https://www.v2ex.com/api/v2/"
USER_AGENT = "AgentProbe-reviews/2.0 (+https://github.com/Ben3892/AgentProbe)"
MAX_RESPONSE_BYTES = 8_000_000

# High-signal Chinese engineering & AI discussion nodes on V2EX.
DEFAULT_NODES = (
    "programmer",
    "ai",
    "openai",
    "claude",
    "python",
    "create",
    "coding",
)
LEGACY_DEFAULT_NODES = ("openai", "programmer")
AI_DEDICATED_NODES = frozenset({"ai", "openai", "claude"})
TOKEN_ENV_VARS = ("V2EX_TOKEN", "V2EX_PAT", "V2EX_API_TOKEN")

DEFAULT_START_PAGE = 1
DEFAULT_MAX_PAGES = 3
DEFAULT_MAX_REPLY_PAGES = 5
DEFAULT_MAX_REQUESTS = 180
DEFAULT_PER_PAGE = 20
DEFAULT_MIN_INTERVAL = 1.1
DEFAULT_MAX_RATE_LIMIT_WAIT = 30.0
MAX_WATERMARK_TOPICS = 400

NODE_RE = re.compile(r"^[a-z0-9][a-z0-9_-]{0,39}$")
POSITIVE_ID_RE = re.compile(r"^[1-9]\d*$")

# Exact Chinese version expressions commonly used on V2EX (never bare family names).
EXTRA_CHINESE_ALIASES = {
    "kimi-k3-2-flash": ("月之暗面 K3.2 Flash", "月之暗面 Kimi K3.2 Flash"),
    "kimi-k3-1-pro": ("月之暗面 K3.1 Pro", "月之暗面 Kimi K3.1 Pro"),
    "qwen4-35b-a3b": (
        "千问4-35B-A3B",
        "千问 4 35B A3B",
        "通义千问4-35B-A3B",
        "通义千问 4 35B A3B",
    ),
    "qwen3-8-27b": (
        "千问3.8-27B",
        "千问 3.8 27B",
        "通义千问3.8-27B",
        "通义千问 3.8 27B",
    ),
    "deepseek-v4-1-flash-1214": (
        "DS V4.1 1214",
        "深度求索 V4.1 Flash 1214",
        "深度求索 1214",
    ),
    "deepseek-v4-1-flash-1017": (
        "DS V4.1 1017",
        "深度求索 V4.1 Flash 1017",
        "深度求索 1017",
    ),
    "step-5": ("阶跃 Step-5", "阶跃星辰 Step-5", "阶跃星辰 Step 5"),
}

# Variant suffixes that denote a distinct SKU/sub-model rather than the matched version.
VARIANT_SUFFIX_RE = re.compile(
    r"^[ _.-]*(?:preview|flash|lite|air|plus|mini|zero|lightning|thinking|pro|max|ultra|"
    r"预览版?|极速版|轻量版|青春版)(?![a-z0-9])",
    re.I,
)

# Procedural heading/list markers after "Step 5" (e.g. "Step 5: 部署", "Step 5：重启").
PROCEDURAL_STEP_AFTER_RE = re.compile(r"^\s*[:：、.)）]")
PROCEDURAL_STEP_SEQ_RE = re.compile(r"(?i)\bstep[ _.-]*[1234]\b")
EXPLICIT_STEPFUN_RE = re.compile(r"(?i)stepfun|stepcode|阶跃")

# Competing external models outside watchlist.json frequently compared in V2EX threads.
EXTERNAL_MODELS_RE = re.compile(
    r"(?<![a-z0-9])(?:"
    r"opus[ _.-]*(?:4(?:\.\d+)?|5\.6)|"
    r"sonnet(?:[ _.-]*\d(?:\.\d+)?)?|"
    r"haiku(?:[ _.-]*\d(?:\.\d+)?)?|"
    r"claude[ _.-]*3(?:\.[57])?|"
    r"fable|carbon|hydrogen|glimmer|muse[ _.-]*ember|"
    r"gpt[ _.-]*(?:4o|4\.1|4\.5|5(?:\.\d+)?)|"
    r"o1(?:[ _.-]*(?:pro|mini|preview))?|o3(?:[ _.-]*(?:pro|mini))?|o4[ _.-]*mini|"
    r"(?:deepseek|ds)[ _.-]*(?:v2(?:\.5)?|v3(?:\.\d+)?|r1|r2)|"
    r"(?:qwen|千问|通义千问)[ _.-]*(?:2\.5|3(?:\.[0-7])?|max|plus)|"
    r"glm[ _.-]*4(?:\.\d+)?|"
    r"gemini[ _.-]*(?:1\.5|2(?:\.[05])?|3(?:\.\d+)?)|"
    r"doubao|豆包|文心一言|ernie"
    r")(?![a-z0-9])",
    re.I,
)

# Strip agent CLI / IDE harness mentions before checking cross-family LLM comparisons.
HARNESS_RE = re.compile(
    r"(?i)\b(?:claude[ _-]+code|qwen[ _-]+code|kimi[ _-]+cli|gemini[ _-]+cli|"
    r"openai[ _-]+codex|codex[ _-]+cli)\b"
)

MODEL_FAMILY_PATTERNS = {
    "kimi": re.compile(r"(?i)(?<![a-z0-9])(?:kimi|k3\.[12]|moonshot)(?![a-z0-9])|月之暗面"),
    "qwen": re.compile(r"(?i)(?<![a-z0-9])qwen(?![a-z0-9])|通义千问|千问"),
    "claude": re.compile(r"(?i)(?<![a-z0-9])(?:claude|opus|sonnet|haiku|anthropic)(?![a-z0-9])"),
    "gemini": re.compile(r"(?i)(?<![a-z0-9])gemini(?![a-z0-9])"),
    "gpt": re.compile(r"(?i)(?<![a-z0-9])(?:chatgpt|gpt(?:[ _.-]*\d)?|astra|sol[ _.-]*6)(?![a-z0-9])"),
    "deepseek": re.compile(r"(?i)(?<![a-z0-9])(?:deepseek|ds[ _.-]*(?:1214|1017|v\d|4\.1|r1))(?![a-z0-9])|深度求索"),
    "glm": re.compile(r"(?i)(?<![a-z0-9])(?:glm|chatglm)(?![a-z0-9])|智谱"),
    "minimax": re.compile(r"(?i)(?<![a-z0-9])minimax(?![a-z0-9])|海螺[ _.-]*ai"),
    "step": re.compile(r"(?i)(?<![a-z0-9])(?:stepfun|stepcode)(?![a-z0-9])|阶跃星辰|阶跃"),
    "grok": re.compile(r"(?i)(?<![a-z0-9])grok(?![a-z0-9])"),
}

AI_TOPIC_CUE_RE = re.compile(
    r"(?i)(?<![a-z0-9])(?:llm|ai|agent|claude|openai|chatgpt|gpt|gemini|kimi|qwen|deepseek|"
    r"glm|minimax|stepfun|grok|codex|cursor|cline|aider|opencode|copilot|rag|prompt|token)(?![a-z0-9])|"
    r"大模型|模型|智能体|提示词|上下文|幻觉|代码生成|辅助编程|千问|智谱|深度求索|阶跃|月之暗面"
)

WATER_REPLY_RE = re.compile(
    r"(?i)^(?:"
    r"potential duplicates detected|/duplicate|\+1\b|"
    r"(?:mark|码住|插眼|收藏|先收藏|帮顶|顶一下|同求|同问|前排|沙发|分母|关注一下|蹲一个|学习了|"
    r"感谢(?:分享|楼主|大佬)?|多谢(?:分享|楼主)?|谢谢(?:分享|楼主)?)[!！。.~～\s]*"
    r")$"
)
SPAM_RE = re.compile(
    r"(?i)referral code|affiliate link|邀请码|返利链接|加群领|aff=[a-z0-9]+|推广链接"
)


class NoRedirect(HTTPRedirectHandler):
    def redirect_request(self, *args, **kwargs):
        return None


class RateLimitExhaustedError(OSError):
    """Raised when V2EX API quota is exhausted and reset exceeds the max wait window."""


class RequestBudgetReached(Exception):
    """Internal signal that max_requests for the current run was reached cleanly."""


def positive_id(value: Any) -> str:
    if isinstance(value, bool):
        raise ValueError("Invalid V2EX numeric ID")
    text = str(value)
    if not POSITIVE_ID_RE.fullmatch(text):
        raise ValueError("Invalid V2EX numeric ID")
    return text


def topic_uid(topic_id: Any) -> str:
    return f"v2ex:topic:{positive_id(topic_id)}"


def reply_uid(topic_id: Any, reply_id: Any) -> str:
    return f"v2ex:reply:{positive_id(topic_id)}:{positive_id(reply_id)}"


def topic_url(topic_id: Any) -> str:
    return f"https://www.v2ex.com/t/{positive_id(topic_id)}"


def reply_url(topic_id: Any, reply_id: Any) -> str:
    return f"https://www.v2ex.com/t/{positive_id(topic_id)}#reply{positive_id(reply_id)}"


def utc_day(timestamp: Any) -> str:
    if type(timestamp) not in (int, float) or isinstance(timestamp, bool) or timestamp <= 0:
        raise ValueError("Invalid V2EX timestamp")
    return datetime.fromtimestamp(timestamp, timezone.utc).date().isoformat()


def content_sha256(body: str | None) -> str:
    """Full 64-hex SHA-256 of normalized text; pairs with intake.digest's 24-hex fingerprint."""
    return hashlib.sha256(plain(body).casefold().encode("utf8")).hexdigest()


def snapshot_sha256(raw_bytes: bytes) -> str:
    """Exact 64-hex SHA-256 digest used by reviews.audit.validate for snapshot provenance."""
    return hashlib.sha256(raw_bytes).hexdigest()


def resolve_token(token: str | None = None, env: dict[str, str] | None = None) -> str | None:
    """Resolve and sanitize the V2EX Bearer token without ever exposing its value."""
    source_env = os.environ if env is None else env
    raw = token
    if raw is None:
        for name in TOKEN_ENV_VARS:
            candidate_val = source_env.get(name)
            if candidate_val and candidate_val.strip():
                raw = candidate_val
                break
    if raw is None:
        return None
    if not isinstance(raw, str):
        raise ValueError("Invalid V2EX token type")
    cleaned = raw.strip()
    if not cleaned:
        return None
    if not cleaned.isascii() or any(not ch.isprintable() or ch.isspace() for ch in cleaned):
        raise ValueError("Invalid V2EX token format")
    return cleaned


def has_token(token: str | None = None, env: dict[str, str] | None = None) -> bool:
    try:
        return resolve_token(token=token, env=env) is not None
    except ValueError:
        return False


def validate_node(node: str) -> str:
    if not isinstance(node, str):
        raise ValueError("Invalid V2EX node name")
    slug = node.strip().lower()
    if not NODE_RE.fullmatch(slug):
        raise ValueError("Invalid V2EX node slug")
    return slug


def resolve_nodes(
    watch: dict | None = None,
    nodes: Iterable[str] | str | None = None,
    *,
    env: dict[str, str] | None = None,
    expand_legacy_defaults: bool = True,
) -> list[str]:
    """Resolve ordered, deduplicated V2EX node slugs."""
    source_env = os.environ if env is None else env
    if nodes is not None:
        if isinstance(nodes, str):
            raw_nodes = [part for part in nodes.split(",") if part.strip()]
        else:
            raw_nodes = list(nodes)
    elif source_env.get("V2EX_NODES", "").strip():
        raw_nodes = [part for part in source_env["V2EX_NODES"].split(",") if part.strip()]
    elif watch and "v2ex_nodes" in watch:
        configured = [validate_node(n) for n in watch["v2ex_nodes"]]
        if expand_legacy_defaults and tuple(configured) == LEGACY_DEFAULT_NODES:
            raw_nodes = [*configured, *DEFAULT_NODES]
        else:
            raw_nodes = configured
    else:
        raw_nodes = list(DEFAULT_NODES)

    resolved: list[str] = []
    seen: set[str] = set()
    for item in raw_nodes:
        slug = validate_node(item)
        if slug not in seen:
            seen.add(slug)
            resolved.append(slug)
    if not resolved:
        raise ValueError("At least one V2EX node is required")
    return resolved


def _resolve_positive_int(
    explicit: int | None,
    watch_key: str,
    env_key: str,
    default: int,
    *,
    watch: dict | None = None,
    env: dict[str, str] | None = None,
) -> int:
    source_env = os.environ if env is None else env
    if explicit is not None:
        value = int(explicit)
    elif source_env.get(env_key, "").strip():
        value = int(source_env[env_key].strip())
    elif watch and watch.get(watch_key) is not None:
        value = int(watch[watch_key])
    else:
        value = default
    if value < 1:
        raise ValueError(f"{env_key} must be >= 1")
    return value


def model_family(model_id: str) -> str:
    for prefix in ("kimi", "qwen", "claude", "gemini", "gpt", "deepseek", "glm", "minimax", "step", "grok"):
        if model_id.startswith(prefix):
            return prefix
    return model_id.split("-", 1)[0]


def _compile_cjk_safe_terms(aliases: Iterable[str]) -> re.Pattern:
    terms: list[str] = []
    for alias in aliases:
        chunks = re.findall(r"[A-Za-z]+|\d+|[\u4e00-\u9fff]+", alias)
        if not chunks:
            continue
        expr = re.escape(chunks[0])
        for prev, curr in zip(chunks, chunks[1:]):
            sep = r"[._ -]+" if (prev.isdigit() and curr.isdigit()) else r"[._ -]*"
            expr += sep + re.escape(curr)
        terms.append(expr)
    if not terms:
        raise ValueError("Model requires at least one alias")
    return re.compile(r"(?<![a-z0-9])(?:" + "|".join(terms) + r")(?![a-z0-9]|\.\d)", re.I)


def compile_v2ex_patterns(watch: dict) -> dict[str, re.Pattern]:
    """Compile watchlist aliases plus exact Chinese version aliases (CJK-aware)."""
    patterns: dict[str, re.Pattern] = {}
    for model_id, aliases in watch["models"].items():
        merged = list(aliases)
        seen = {a.casefold() for a in merged}
        for extra in EXTRA_CHINESE_ALIASES.get(model_id, ()):
            if extra.casefold() not in seen:
                seen.add(extra.casefold())
                merged.append(extra)
        patterns[model_id] = _compile_cjk_safe_terms(merged)
    return patterns


def v2ex_mentions(text: str, patterns: dict[str, re.Pattern]) -> list[str]:
    """Match exact model versions while rejecting bare family names and distinct SKU suffixes."""
    found: list[str] = []
    for name, pattern in patterns.items():
        matches = list(pattern.finditer(text))
        if not matches:
            continue
        if name == "step-5":
            has_explicit_vendor = bool(EXPLICIT_STEPFUN_RE.search(text))
            if not has_explicit_vendor:
                if not re.search(r"模型|LLM|step-5(?![\s:：]*\d)", text, re.I):
                    continue
                if PROCEDURAL_STEP_SEQ_RE.search(text):
                    continue
                if all(PROCEDURAL_STEP_AFTER_RE.match(text[m.end():]) for m in matches):
                    continue
        # Reject matches where every occurrence is immediately followed by a different SKU suffix
        # such as GLM-5.4-Air, GLM-5.4-Flash, MiniMax M4 Preview, Kimi K3.2 Flash Preview, etc.
        valid_occurrence = False
        for match in matches:
            tail = text[match.end():]
            if VARIANT_SUFFIX_RE.match(tail):
                continue
            valid_occurrence = True
            break
        if not valid_occurrence:
            continue
        found.append(name)
    return sorted(found)


@dataclass
class TopicContext:
    """Structured parent-topic attribution summary (contains no raw user text)."""

    models: list[str] = field(default_factory=list)
    ambiguous: bool = False
    relevant_for_replies: bool = False

    @property
    def single_model(self) -> str | None:
        if not self.ambiguous and len(self.models) == 1:
            return self.models[0]
        return None


def analyze_topic_context(
    topic_text: str,
    patterns: dict[str, re.Pattern],
    *,
    node: str = "",
) -> TopicContext:
    """Determine whether a main post uniquely identifies one model version or mixes models."""
    cleaned = plain(topic_text)
    matched = v2ex_mentions(cleaned, patterns)
    has_external = bool(EXTERNAL_MODELS_RE.search(cleaned))
    deharnessed = HARNESS_RE.sub(" ", cleaned)
    present_families = {
        fam for fam, rx in MODEL_FAMILY_PATTERNS.items() if rx.search(deharnessed)
    }

    ambiguous = False
    if len(matched) > 1 or has_external:
        ambiguous = True
    elif len(matched) == 1:
        target_family = model_family(matched[0])
        other_families = present_families - {target_family}
        if other_families:
            ambiguous = True
    elif present_families:
        ambiguous = True

    relevant = (
        bool(matched)
        or node in AI_DEDICATED_NODES
        or bool(AI_TOPIC_CUE_RE.search(cleaned))
    )
    return TopicContext(models=matched, ambiguous=ambiguous, relevant_for_replies=relevant)


def canonical_context_label(
    ctx_models: list[str],
    ctx_ambiguous: bool,
    reply_explicit: list[str],
    watch: dict,
) -> str:
    """Build deterministic context string for reply classification without leaking raw parent text.

    - If reply has NO explicit version:
      * Single unambiguous parent version -> returns that model's primary canonical alias so the
        reply inherits the exact parent version (lane='attribution', explicit=False).
      * Multi-version / comparative / unversioned parent -> returns '' to conservatively block
        guessing any version.
    - If reply HAS explicit version(s):
      * Unambiguous same-version parent -> returns primary canonical alias.
      * Multi-version / comparative parent -> includes compared canonical aliases (or comparison
        marker) so downstream classification conservatively flags attribution review.
    """
    models_map = watch.get("models", {})
    if not reply_explicit:
        if not ctx_ambiguous and len(ctx_models) == 1 and ctx_models[0] in models_map:
            return models_map[ctx_models[0]][0]
        return ""

    labels = [models_map[m][0] for m in ctx_models if m in models_map and models_map[m]]
    if ctx_ambiguous and len(labels) <= 1:
        # Ensure comparative parent threads with external models (e.g. Sonnet) remain marked comparative.
        labels.append("Comparing Sonnet")
    return " / ".join(labels)


def format_topic_body(topic: dict, *, include_title: bool = True) -> str:
    """Combine V2EX topic title, body, and all `supplements` (附言) in chronological order."""
    title = (topic.get("title") or "").strip()
    content = (topic.get("content") or topic.get("content_rendered") or "").strip()
    supplements_raw = topic.get("supplements") or ()
    supplements: list[str] = []
    if isinstance(supplements_raw, list):
        for item in supplements_raw:
            if isinstance(item, dict):
                sup_text = (item.get("content") or item.get("content_rendered") or "").strip()
                if sup_text:
                    supplements.append(sup_text)
            elif isinstance(item, str) and item.strip():
                supplements.append(item.strip())

    parts: list[str] = []
    if include_title and title and (not content or not content.startswith(title)):
        parts.append(title)
    if content:
        parts.append(content)
    parts.extend(supplements)
    return "\n\n".join(parts)


def v2ex_candidate(post: dict, patterns: dict[str, re.Pattern]) -> dict | None:
    """Classify a normalized V2EX post into a triage/audit-compatible candidate row.

    Strictly ignores V2EX thanks/heart counts (never weights or adds votes by popularity) and
    conservatively routes multi-model or inherited-context posts to `attribution`.
    """
    author = (post.get("author") or "").strip()
    body = plain(post.get("body"))
    if (
        not author
        or author.lower().endswith("[bot]")
        or post.get("bot")
        or len(body) < 12
        or WATER_REPLY_RE.match(body)
        or SPAM_RE.search(body)
    ):
        return None

    source_name = post["source"]
    url = post["url"]
    if source_name != "V2EX" or validate_source_url(url) != "V2EX":
        raise ValueError("Invalid V2EX candidate permalink")

    explicit = v2ex_mentions(body, patterns)
    context_clean = plain(post.get("context", ""))
    inherited = v2ex_mentions(context_clean, patterns)
    models = explicit or inherited
    if not models:
        return None

    flags = classify(body)
    other_in_body = bool(EXTERNAL_MODELS_RE.search(body))
    other_in_ctx = bool(EXTERNAL_MODELS_RE.search(context_clean))
    deharnessed_body = HARNESS_RE.sub(" ", body)
    body_families = {
        fam for fam, rx in MODEL_FAMILY_PATTERNS.items() if rx.search(deharnessed_body)
    }
    cross_family_in_body = (
        len(models) == 1 and bool(body_families - {model_family(models[0])})
    )

    if (
        other_in_body
        or other_in_ctx
        or cross_family_in_body
        or not explicit
        or len(models) != 1
        or bool(set(inherited) - set(models))
    ):
        lane = "attribution"
    elif flags["service"]:
        lane = "service"
    elif flags["first_hand"]:
        lane = "experience"
    else:
        lane = "context"

    if lane in ("attribution", "context"):
        flags["sentiment"] = "unknown"

    return dict(
        id=digest(source_name, url),
        source=source_name,
        url=url,
        day=post["day"],
        account=identity(source_name, author),
        models=models,
        lane=lane,
        explicit=bool(explicit),
        fingerprint=digest(body.casefold()),
        **flags,
    )


def _header_int(headers: Any, key: str) -> int | None:
    if not headers:
        return None
    for k, v in headers.items():
        if k.lower() == key.lower():
            try:
                return int(str(v).strip())
            except ValueError:
                return None
    return None


def _header_float(headers: Any, key: str) -> float | None:
    if not headers:
        return None
    for k, v in headers.items():
        if k.lower() == key.lower():
            try:
                return float(str(v).strip())
            except ValueError:
                return None
    return None


@dataclass
class RateLimitState:
    limit: int | None = None
    remaining: int | None = None
    reset: int | None = None

    def update_from_headers(self, headers: Any) -> None:
        limit = _header_int(headers, "X-Rate-Limit-Limit")
        remaining = _header_int(headers, "X-Rate-Limit-Remaining")
        reset = _header_int(headers, "X-Rate-Limit-Reset")
        if limit is not None:
            self.limit = limit
        if remaining is not None:
            self.remaining = max(0, remaining)
        if reset is not None:
            self.reset = reset

    def to_dict(self) -> dict[str, int]:
        out: dict[str, int] = {}
        if self.limit is not None:
            out["limit"] = self.limit
        if self.remaining is not None:
            out["remaining"] = self.remaining
        if self.reset is not None:
            out["reset"] = self.reset
        return out


class V2EXClient:
    """Bounded, polite V2EX Official API 2.0 HTTP client with rate-limit awareness."""

    def __init__(
        self,
        token: str,
        *,
        opener: Any = None,
        fetch: Callable[..., dict] | None = None,
        sleep: Callable[[float], None] = time.sleep,
        clock: Callable[[], float] = time.time,
        min_interval: float = DEFAULT_MIN_INTERVAL,
        max_retries: int = 2,
        base_backoff: float = 2.0,
        max_rate_limit_wait: float = DEFAULT_MAX_RATE_LIMIT_WAIT,
        reserve_quota: int = 0,
        timeout: float = 12.0,
        max_requests: int | None = None,
    ) -> None:
        cleaned = resolve_token(token)
        if not cleaned:
            raise ValueError("Missing V2EX Bearer token")
        self._token = cleaned
        self._opener = opener if opener is not None else build_opener(NoRedirect)
        self._fetch = fetch
        self._sleep = sleep
        self._clock = clock
        self._min_interval = max(0.0, float(min_interval))
        self._max_retries = max(0, int(max_retries))
        self._base_backoff = max(0.0, float(base_backoff))
        self._max_rate_limit_wait = max(0.0, float(max_rate_limit_wait))
        self._reserve_quota = max(0, int(reserve_quota))
        self._timeout = float(timeout)
        self._max_requests = max_requests if max_requests is None else max(1, int(max_requests))
        self._last_request_at: float | None = None
        self.attempts_made = 0
        self.requests_made = 0
        self.rate_limit = RateLimitState()

    def _pace_before_request(self, *, already_slept: float = 0.0) -> None:
        if self._max_requests is not None and self.attempts_made >= self._max_requests:
            raise RequestBudgetReached("V2EX request budget reached")

        now = self._clock()
        rem = self.rate_limit.remaining
        reset = self.rate_limit.reset
        slept = max(0.0, already_slept)

        if rem is not None and rem <= self._reserve_quota:
            if reset is not None:
                wait = max(0.0, float(reset) - now) + 1.0
                if wait <= self._max_rate_limit_wait:
                    if wait > slept:
                        self._sleep(wait - slept)
                        slept = wait
                    self.rate_limit.remaining = None
                    now = self._clock()
                else:
                    raise RateLimitExhaustedError("V2EX rate limit quota exhausted")
            else:
                raise RateLimitExhaustedError("V2EX rate limit quota exhausted")

        required_gap = self._min_interval
        if (
            self.rate_limit.remaining is not None
            and 0 < self.rate_limit.remaining <= 5
            and reset is not None
            and reset > now
        ):
            spread = min(
                self._max_rate_limit_wait,
                (float(reset) - now) / float(self.rate_limit.remaining + 1),
            )
            required_gap = max(required_gap, spread)

        if self._last_request_at is not None and required_gap > 0:
            elapsed = max(0.0, now - self._last_request_at) + slept
            if elapsed < required_gap:
                self._sleep(required_gap - elapsed)
        elif self._fetch is not None and self.attempts_made == 0 and required_gap > slept:
            # Keep compatibility with legacy pause(1) expectations when custom fetch is injected.
            self._sleep(required_gap - slept)

    def _retry_delay(self, attempt: int, headers: Any = None, *, is_429: bool = False) -> float:
        retry_after = _header_float(headers, "Retry-After")
        if retry_after is not None and retry_after >= 0:
            return retry_after
        if is_429 and self.rate_limit.reset is not None:
            reset_wait = float(self.rate_limit.reset) - self._clock() + 1.0
            if reset_wait > 0:
                return reset_wait
        return self._base_backoff * (2 ** attempt)

    def get_json(self, path: str, params: dict[str, Any] | None = None) -> dict[str, Any]:
        rel = path.lstrip("/")
        url = API_BASE + rel
        if not url.startswith(API_BASE):
            raise ValueError("Refusing non-V2EX API URL")
        full_url = url + ("?" + urlencode(params) if params else "")

        retry_slept = 0.0
        for attempt in range(self._max_retries + 1):
            self._pace_before_request(already_slept=retry_slept)
            retry_slept = 0.0
            self._last_request_at = self._clock()
            self.attempts_made += 1
            try:
                if self._fetch is not None:
                    payload = self._fetch(url, params, self._token)
                else:
                    headers = {
                        "User-Agent": USER_AGENT,
                        "Accept": "application/json",
                        "Authorization": "Bearer " + self._token,
                    }
                    req = Request(full_url, headers=headers, method="GET")
                    with self._opener.open(req, timeout=self._timeout) as resp:
                        resp_headers = getattr(resp, "headers", None) or (
                            resp.info() if hasattr(resp, "info") else None
                        )
                        self.rate_limit.update_from_headers(resp_headers)
                        raw = resp.read(MAX_RESPONSE_BYTES + 1)
                        if len(raw) > MAX_RESPONSE_BYTES:
                            raise ValueError("V2EX API response too large")
                        payload = audit.loads(raw)
                self.requests_made += 1
                break
            except HTTPError as exc:
                self.rate_limit.update_from_headers(getattr(exc, "headers", None))
                if exc.code == 429:
                    wait = self._retry_delay(attempt, getattr(exc, "headers", None), is_429=True)
                    if attempt >= self._max_retries or wait > self._max_rate_limit_wait:
                        raise
                    exc.close()
                    if wait > 0:
                        self._sleep(wait)
                    self.rate_limit.remaining = None
                    retry_slept = max(0.0, wait)
                    continue
                if exc.code in (500, 502, 503, 504):
                    if attempt >= self._max_retries:
                        raise
                    wait = min(
                        self._retry_delay(attempt, getattr(exc, "headers", None)),
                        self._max_rate_limit_wait,
                    )
                    exc.close()
                    if wait > 0:
                        self._sleep(wait)
                    retry_slept = max(0.0, wait)
                    continue
                raise
            except (URLError, TimeoutError):
                if attempt >= self._max_retries:
                    raise
                wait = min(self._retry_delay(attempt), self._max_rate_limit_wait)
                if wait > 0:
                    self._sleep(wait)
                retry_slept = max(0.0, wait)
                continue

        if not isinstance(payload, dict) or payload.get("success") is not True:
            raise ValueError("V2EX API")
        return payload

    def get_node_topics(self, node: str, page: int = 1) -> tuple[list[dict], dict | None]:
        slug = validate_node(node)
        if page < 1:
            raise ValueError("Page number must be >= 1")
        payload = self.get_json(f"nodes/{slug}/topics", {"p": page})
        result = payload.get("result")
        if not isinstance(result, list) or any(not isinstance(x, dict) for x in result):
            raise ValueError("V2EX API")
        pagination = payload.get("pagination")
        return result, pagination if isinstance(pagination, dict) else None

    def get_topic(self, topic_id: Any) -> dict:
        tid = positive_id(topic_id)
        payload = self.get_json(f"topics/{tid}")
        result = payload.get("result")
        if isinstance(result, dict):
            return result
        # Graceful compatibility with simple list-returning mocks in legacy connector tests.
        if (
            isinstance(result, list)
            and len(result) == 1
            and isinstance(result[0], dict)
            and str(result[0].get("id")) == tid
        ):
            return result[0]
        raise ValueError("V2EX API")

    def get_topic_replies(self, topic_id: Any, page: int = 1) -> tuple[list[dict], dict | None]:
        tid = positive_id(topic_id)
        if page < 1:
            raise ValueError("Page number must be >= 1")
        payload = self.get_json(f"topics/{tid}/replies", {"p": page})
        result = payload.get("result")
        if not isinstance(result, list) or any(not isinstance(x, dict) for x in result):
            raise ValueError("V2EX API")
        pagination = payload.get("pagination")
        return result, pagination if isinstance(pagination, dict) else None


@dataclass
class ResumeCursor:
    """JSON-serializable checkpoint & watermark state (zero raw user text or secrets)."""

    schema: int = 1
    in_progress: bool = False
    since: str = ""
    nodes: list[str] = field(default_factory=list)
    completed_nodes: list[str] = field(default_factory=list)
    current_node: str | None = None
    next_topic_page: int = 1
    node_pages_done: bool = False
    pending_topics: list[dict[str, Any]] = field(default_factory=list)
    seen_topic_ids: list[str] = field(default_factory=list)
    topic_watermarks: dict[str, dict[str, int]] = field(default_factory=dict)
    node_watermarks: dict[str, int] = field(default_factory=dict)
    stop_reason: str | None = None

    @classmethod
    def from_dict(cls, data: dict[str, Any] | None) -> ResumeCursor:
        if not data or not isinstance(data, dict):
            return cls()
        if data.get("schema", 1) != 1:
            return cls()
        topic_wm: dict[str, dict[str, int]] = {}
        raw_twm = data.get("topic_watermarks")
        if isinstance(raw_twm, dict):
            for tid, meta in raw_twm.items():
                if POSITIVE_ID_RE.fullmatch(str(tid)) and isinstance(meta, dict):
                    topic_wm[str(tid)] = {
                        "last_touched": int(meta.get("last_touched", 0)),
                        "replies": int(meta.get("replies", 0)),
                        "complete_pages": int(meta.get("complete_pages", 0)),
                        "per_page": max(1, int(meta.get("per_page", DEFAULT_PER_PAGE))),
                    }
        node_wm: dict[str, int] = {}
        raw_nwm = data.get("node_watermarks")
        if isinstance(raw_nwm, dict):
            for n, ts in raw_nwm.items():
                if isinstance(n, str) and NODE_RE.fullmatch(n) and isinstance(ts, int):
                    node_wm[n] = ts

        pending: list[dict[str, Any]] = []
        raw_pending = data.get("pending_topics")
        if isinstance(raw_pending, list):
            for item in raw_pending:
                if not isinstance(item, dict) or not POSITIVE_ID_RE.fullmatch(str(item.get("id", ""))):
                    continue
                pending.append(
                    {
                        "id": str(item["id"]),
                        "node": validate_node(item.get("node", "programmer")),
                        "detail_done": bool(item.get("detail_done", False)),
                        "context_models": [
                            str(m) for m in item.get("context_models", []) if isinstance(m, str)
                        ],
                        "context_ambiguous": bool(item.get("context_ambiguous", False)),
                        "fetch_replies": bool(item.get("fetch_replies", False)),
                        "expected_replies": max(0, int(item.get("expected_replies", 0))),
                        "fetched_replies": max(0, int(item.get("fetched_replies", 0))),
                        "next_reply_page": max(1, int(item.get("next_reply_page", 1))),
                        "last_touched": max(0, int(item.get("last_touched", 0))),
                    }
                )

        return cls(
            schema=1,
            in_progress=bool(data.get("in_progress", False)),
            since=str(data.get("since", "")),
            nodes=[validate_node(n) for n in data.get("nodes", []) if isinstance(n, str)],
            completed_nodes=[
                validate_node(n) for n in data.get("completed_nodes", []) if isinstance(n, str)
            ],
            current_node=(
                validate_node(data["current_node"])
                if isinstance(data.get("current_node"), str) and data["current_node"]
                else None
            ),
            next_topic_page=max(1, int(data.get("next_topic_page", 1))),
            node_pages_done=bool(data.get("node_pages_done", False)),
            pending_topics=pending,
            seen_topic_ids=[
                str(tid)
                for tid in data.get("seen_topic_ids", [])
                if POSITIVE_ID_RE.fullmatch(str(tid))
            ],
            topic_watermarks=topic_wm,
            node_watermarks=node_wm,
            stop_reason=(
                str(data["stop_reason"]) if isinstance(data.get("stop_reason"), str) else None
            ),
        )

    def prune_watermarks(self) -> None:
        if len(self.topic_watermarks) <= MAX_WATERMARK_TOPICS:
            return
        ranked = sorted(
            self.topic_watermarks.items(),
            key=lambda kv: (kv[1].get("last_touched", 0), int(kv[0])),
            reverse=True,
        )
        self.topic_watermarks = dict(ranked[:MAX_WATERMARK_TOPICS])

    def to_dict(self) -> dict[str, Any]:
        self.prune_watermarks()
        out: dict[str, Any] = {
            "schema": 1,
            "in_progress": self.in_progress,
            "since": self.since,
            "nodes": list(self.nodes),
            "completed_nodes": list(self.completed_nodes),
            "current_node": self.current_node,
            "next_topic_page": self.next_topic_page,
            "node_pages_done": self.node_pages_done,
            "pending_topics": [
                {k: v for k, v in item.items() if not k.startswith("_")}
                for item in self.pending_topics
            ],
            "seen_topic_ids": list(self.seen_topic_ids),
            "topic_watermarks": {k: dict(v) for k, v in self.topic_watermarks.items()},
            "node_watermarks": dict(self.node_watermarks),
        }
        if self.stop_reason:
            out["stop_reason"] = self.stop_reason
        return out


def _topic_activity_ts(topic: dict) -> int:
    created = int(topic.get("created") or 0)
    modified = int(topic.get("last_modified") or 0)
    touched = int(topic.get("last_touched") or 0)
    return max(created, modified, touched)


def extract_resume_from_previous(previous: dict | None) -> ResumeCursor:
    if not previous or not isinstance(previous, dict):
        return ResumeCursor()
    v2_info = previous.get("sources", {}).get("V2EX")
    if isinstance(v2_info, dict) and isinstance(v2_info.get("resume"), dict):
        return ResumeCursor.from_dict(v2_info["resume"])
    if isinstance(previous.get("resume"), dict):
        return ResumeCursor.from_dict(previous["resume"])
    return ResumeCursor()


def v2ex(
    watch: dict,
    since: str,
    stats: dict[str, Any],
    token: str | None,
    patterns: dict[str, re.Pattern] | None = None,
    fetch: Callable[..., dict] | None = None,
    pause: Callable[[float], None] | None = None,
    *,
    opener: Any = None,
    sleep: Callable[[float], None] | None = None,
    clock: Callable[[], float] = time.time,
    previous: dict | None = None,
    resume: dict | ResumeCursor | None = None,
    nodes: Iterable[str] | str | None = None,
    expand_legacy_defaults: bool = True,
    start_page: int = DEFAULT_START_PAGE,
    max_pages: int | None = None,
    max_reply_pages: int | None = None,
    max_requests: int | None = None,
    min_interval: float = DEFAULT_MIN_INTERVAL,
    max_retries: int = 2,
    base_backoff: float = 2.0,
    max_rate_limit_wait: float = DEFAULT_MAX_RATE_LIMIT_WAIT,
    reserve_quota: int = 0,
    fetch_topic_details: bool = True,
    env: dict[str, str] | None = None,
) -> Iterator[dict[str, Any]]:
    """Stream normalized V2EX topic & reply posts with pagination, backoff, and resume cursors.

    Signature is drop-in compatible with `reviews.sources.v2ex(watch, since, stats, token, patterns)`
    while recording `stats["resume"]`, `stats["rate_limit"]`, and safe error codes in `stats["errors"]`.
    """
    stats.setdefault("queries", 0)
    stats.setdefault("capped", 0)
    stats.setdefault("errors", [])

    cleaned_token = resolve_token(token, env=env)
    if not cleaned_token:
        stats["status"] = "skipped"
        stats["reason"] = "skipped_missing_token"
        return

    sleep_fn = sleep if sleep is not None else (pause if pause is not None else time.sleep)
    resolved_nodes = resolve_nodes(
        watch, nodes, env=env, expand_legacy_defaults=expand_legacy_defaults
    )
    resolved_start_page = max(1, int(start_page))
    resolved_max_pages = _resolve_positive_int(
        max_pages, "v2ex_max_pages", "V2EX_MAX_PAGES", DEFAULT_MAX_PAGES, watch=watch, env=env
    )
    if resolved_max_pages < resolved_start_page:
        raise ValueError("max_pages must be >= start_page")
    resolved_max_reply_pages = _resolve_positive_int(
        max_reply_pages,
        "v2ex_max_reply_pages",
        "V2EX_MAX_REPLY_PAGES",
        DEFAULT_MAX_REPLY_PAGES,
        watch=watch,
        env=env,
    )
    resolved_max_requests = _resolve_positive_int(
        max_requests,
        "v2ex_max_requests",
        "V2EX_MAX_REQUESTS",
        DEFAULT_MAX_REQUESTS,
        watch=watch,
        env=env,
    )

    v2_patterns = compile_v2ex_patterns(watch)

    if isinstance(resume, ResumeCursor):
        cursor = ResumeCursor.from_dict(resume.to_dict())
    elif isinstance(resume, dict):
        cursor = ResumeCursor.from_dict(resume)
    elif isinstance(stats.get("resume"), dict):
        cursor = ResumeCursor.from_dict(stats["resume"])
    else:
        cursor = extract_resume_from_previous(previous)

    # Reset mid-cycle progress if starting a fresh cycle or if `since` moved backward.
    if not cursor.in_progress or (cursor.since and since < cursor.since):
        cursor = ResumeCursor(
            in_progress=True,
            since=since,
            nodes=list(resolved_nodes),
            completed_nodes=[],
            current_node=resolved_nodes[0],
            next_topic_page=resolved_start_page,
            node_pages_done=False,
            pending_topics=[],
            seen_topic_ids=[],
            topic_watermarks=dict(cursor.topic_watermarks),
            node_watermarks=dict(cursor.node_watermarks),
            stop_reason=None,
        )
    else:
        cursor.stop_reason = None
        for slug in resolved_nodes:
            if slug not in cursor.nodes:
                cursor.nodes.append(slug)

    seen_topics_cycle = set(cursor.seen_topic_ids)
    emitted_uids: set[str] = set()

    client = V2EXClient(
        cleaned_token,
        opener=opener,
        fetch=fetch,
        sleep=sleep_fn,
        clock=clock,
        min_interval=min_interval,
        max_retries=max_retries,
        base_backoff=base_backoff,
        max_rate_limit_wait=max_rate_limit_wait,
        reserve_quota=reserve_quota,
        max_requests=resolved_max_requests,
    )

    def checkpoint() -> None:
        cursor.seen_topic_ids = sorted(seen_topics_cycle, key=int)
        stats["resume"] = cursor.to_dict()
        rl = client.rate_limit.to_dict()
        if rl:
            stats["rate_limit"] = rl

    def call_api(fn: Callable[..., Any], *args: Any) -> Any:
        before = client.requests_made
        try:
            return fn(*args)
        finally:
            stats["queries"] += client.requests_made - before
            rl = client.rate_limit.to_dict()
            if rl:
                stats["rate_limit"] = rl

    def drain_pending_topics() -> Iterator[dict[str, Any]]:
        while cursor.pending_topics:
            entry = cursor.pending_topics[0]
            tid = positive_id(entry["id"])
            slug = entry["node"]
            summary = entry.get("_summary")

            if not entry["detail_done"]:
                need_detail = fetch_topic_details or not isinstance(summary, dict) or (
                    "member" not in summary or "supplements" not in summary
                )
                if need_detail:
                    detail = call_api(client.get_topic, tid)
                    if isinstance(summary, dict):
                        merged = dict(summary, **detail)
                    else:
                        merged = detail
                else:
                    merged = summary

                author = ((merged.get("member") or {}).get("username") or "").strip()
                created_day = utc_day(merged["created"])
                full_topic_body = format_topic_body(merged, include_title=True)
                ctx = analyze_topic_context(full_topic_body, v2_patterns, node=slug)

                entry["detail_done"] = True
                entry["context_models"] = list(ctx.models)
                entry["context_ambiguous"] = ctx.ambiguous
                entry["expected_replies"] = max(
                    entry["expected_replies"], int(merged.get("replies") or 0)
                )
                entry["last_touched"] = max(
                    entry["last_touched"], _topic_activity_ts(merged)
                )
                entry["fetch_replies"] = bool(
                    entry["expected_replies"] > 0 and ctx.relevant_for_replies
                )
                entry.pop("_summary", None)

                prior_wm = cursor.topic_watermarks.get(tid)
                if (
                    entry["fetch_replies"]
                    and prior_wm
                    and prior_wm.get("complete_pages", 0) > 0
                    and entry["next_reply_page"] == 1
                ):
                    if (
                        prior_wm.get("last_touched") == entry["last_touched"]
                        and prior_wm.get("replies") == entry["expected_replies"]
                    ):
                        entry["fetch_replies"] = False
                    elif prior_wm["complete_pages"] < resolved_max_reply_pages:
                        # Resume from the last known page so newly appended floors are scanned.
                        wm_per_page = max(1, int(prior_wm.get("per_page", DEFAULT_PER_PAGE)))
                        entry["next_reply_page"] = max(1, prior_wm["complete_pages"])
                        entry["fetched_replies"] = (entry["next_reply_page"] - 1) * wm_per_page

                checkpoint()

                uid = topic_uid(tid)
                if author and uid not in emitted_uids:
                    emitted_uids.add(uid)
                    yield dict(
                        uid=uid,
                        source="V2EX",
                        url=topic_url(tid),
                        author=author,
                        context=(merged.get("title") or "").strip(),
                        day=created_day,
                        body=full_topic_body,
                    )

            if entry["fetch_replies"]:
                seen_reply_ids: set[str] = set()
                complete_pages = entry["next_reply_page"] - 1
                prior_wm_pp = int(
                    cursor.topic_watermarks.get(tid, {}).get("per_page", DEFAULT_PER_PAGE)
                )
                detected_per_page = max(1, prior_wm_pp)
                while entry["next_reply_page"] <= resolved_max_reply_pages:
                    rpage = entry["next_reply_page"]
                    replies, rpagination = call_api(client.get_topic_replies, tid, rpage)
                    if isinstance(rpagination, dict) and isinstance(rpagination.get("per_page"), int):
                        detected_per_page = max(1, rpagination["per_page"])
                    elif rpage == 1 and replies:
                        detected_per_page = max(1, len(replies))
                    new_on_page = 0
                    for raw_reply in replies:
                        rid = positive_id(raw_reply["id"])
                        if rid in seen_reply_ids:
                            continue
                        seen_reply_ids.add(rid)
                        new_on_page += 1
                        r_author = ((raw_reply.get("member") or {}).get("username") or "").strip()
                        r_body = (
                            raw_reply.get("content")
                            or raw_reply.get("content_rendered")
                            or ""
                        ).strip()
                        r_day = utc_day(raw_reply["created"])
                        r_uid = reply_uid(tid, rid)
                        if not r_author or r_uid in emitted_uids:
                            continue
                        emitted_uids.add(r_uid)
                        r_explicit = v2ex_mentions(plain(r_body), v2_patterns)
                        r_ctx = canonical_context_label(
                            entry["context_models"],
                            entry["context_ambiguous"],
                            r_explicit,
                            watch,
                        )
                        yield dict(
                            uid=r_uid,
                            source="V2EX",
                            url=reply_url(tid, rid),
                            author=r_author,
                            context=r_ctx,
                            day=r_day,
                            body=r_body,
                        )

                    entry["fetched_replies"] += new_on_page
                    complete_pages = rpage
                    entry["next_reply_page"] = rpage + 1
                    checkpoint()

                    if not replies or new_on_page == 0:
                        break
                    if isinstance(rpagination, dict) and isinstance(rpagination.get("pages"), int):
                        if rpage >= rpagination["pages"]:
                            break
                    elif (
                        entry["expected_replies"] > 0
                        and entry["fetched_replies"] >= entry["expected_replies"]
                    ):
                        break

                more_replies_exist = False
                if (
                    entry["next_reply_page"] > resolved_max_reply_pages
                    and entry["expected_replies"] > entry["fetched_replies"]
                ):
                    more_replies_exist = True
                    stats["capped"] += 1

                if not more_replies_exist:
                    cursor.topic_watermarks[tid] = {
                        "last_touched": entry["last_touched"],
                        "replies": entry["expected_replies"],
                        "complete_pages": complete_pages,
                        "per_page": detected_per_page,
                    }
            else:
                cursor.topic_watermarks[tid] = {
                    "last_touched": entry["last_touched"],
                    "replies": entry["expected_replies"],
                    "complete_pages": 0,
                    "per_page": DEFAULT_PER_PAGE,
                }

            cursor.pending_topics.pop(0)
            checkpoint()

    try:
        # 1. Finish any pending topics left mid-page from a prior interrupted run.
        yield from drain_pending_topics()

        # 2. Poll remaining nodes and topic pages in deterministic order.
        for slug in list(cursor.nodes):
            if slug in cursor.completed_nodes:
                continue
            if cursor.current_node != slug:
                cursor.current_node = slug
                cursor.next_topic_page = resolved_start_page
                cursor.node_pages_done = False
                checkpoint()

            max_node_ts = cursor.node_watermarks.get(slug, 0)
            node_seen_on_pages: set[str] = set()

            while not cursor.node_pages_done and cursor.next_topic_page <= resolved_max_pages:
                page = cursor.next_topic_page
                topics, pagination = call_api(client.get_node_topics, slug, page)

                if not topics:
                    cursor.node_pages_done = True
                    checkpoint()
                    break

                new_page_topics = 0
                active_on_page = 0
                enqueued_any = False

                for summary in topics:
                    tid = positive_id(summary["id"])
                    if tid in node_seen_on_pages:
                        continue
                    node_seen_on_pages.add(tid)
                    new_page_topics += 1

                    activity_ts = _topic_activity_ts(summary)
                    if activity_ts > max_node_ts:
                        max_node_ts = activity_ts
                    active_day = utc_day(activity_ts) if activity_ts > 0 else "1970-01-01"
                    if active_day < since:
                        continue
                    active_on_page += 1

                    if tid in seen_topics_cycle:
                        continue
                    seen_topics_cycle.add(tid)
                    enqueued_any = True
                    cursor.pending_topics.append(
                        {
                            "id": tid,
                            "node": slug,
                            "detail_done": False,
                            "context_models": [],
                            "context_ambiguous": False,
                            "fetch_replies": False,
                            "expected_replies": max(0, int(summary.get("replies") or 0)),
                            "fetched_replies": 0,
                            "next_reply_page": 1,
                            "last_touched": activity_ts,
                            "_summary": summary,
                        }
                    )

                reached_end = False
                if new_page_topics == 0 or active_on_page == 0:
                    reached_end = True
                elif not enqueued_any and pagination is None:
                    reached_end = True
                elif isinstance(pagination, dict) and isinstance(pagination.get("pages"), int):
                    if page >= pagination["pages"]:
                        reached_end = True

                cursor.next_topic_page = page + 1
                if reached_end:
                    cursor.node_pages_done = True
                elif cursor.next_topic_page > resolved_max_pages:
                    cursor.node_pages_done = True
                    if active_on_page > 0 and enqueued_any:
                        stats["capped"] += 1
                checkpoint()

                yield from drain_pending_topics()

            if max_node_ts > 0:
                cursor.node_watermarks[slug] = max_node_ts
            if slug not in cursor.completed_nodes:
                cursor.completed_nodes.append(slug)
            cursor.node_pages_done = False
            cursor.next_topic_page = resolved_start_page
            checkpoint()

        # Cycle completed cleanly across all configured nodes and reply queues.
        cursor.in_progress = False
        cursor.current_node = None
        cursor.completed_nodes = []
        cursor.pending_topics = []
        cursor.seen_topic_ids = []
        cursor.stop_reason = None
        checkpoint()

    except RequestBudgetReached:
        cursor.in_progress = True
        cursor.stop_reason = "max_requests_reached"
        stats["capped"] += 1
        stats["reason"] = "truncated_max_requests"
        if "MaxRequestsReached" not in stats["errors"]:
            stats["errors"].append("MaxRequestsReached")
        checkpoint()
    except RateLimitExhaustedError:
        cursor.in_progress = True
        cursor.stop_reason = "rate_limit_exhausted"
        stats["capped"] += 1
        stats["reason"] = "rate_limit_exhausted"
        if "RateLimitExhausted" not in stats["errors"]:
            stats["errors"].append("RateLimitExhausted")
        checkpoint()
    except HTTPError as exc:
        code = exc.code
        exc.close()
        cursor.in_progress = True
        cursor.stop_reason = f"http_{code}"
        stats["reason"] = f"http_{code}"
        stats["errors"].append(f"HTTP {code}")
        checkpoint()
    except (OSError, ValueError, KeyError, TypeError, IndexError) as exc:
        cursor.in_progress = True
        cursor.stop_reason = type(exc).__name__
        stats["reason"] = type(exc).__name__
        stats["errors"].append(type(exc).__name__)
        checkpoint()


def collect_v2ex(
    today: date,
    previous: dict | None,
    watch: dict,
    catalog: dict,
    ignored: Iterable[str] | dict[str, Any] = (),
    *,
    token: str | None = None,
    opener: Any = None,
    fetch: Callable[..., dict] | None = None,
    sleep: Callable[[float], None] = time.sleep,
    clock: Callable[[], float] = time.time,
    nodes: Iterable[str] | str | None = None,
    expand_legacy_defaults: bool = True,
    start_page: int = DEFAULT_START_PAGE,
    max_pages: int | None = None,
    max_reply_pages: int | None = None,
    max_requests: int | None = None,
    min_interval: float = DEFAULT_MIN_INTERVAL,
    max_retries: int = 2,
    base_backoff: float = 2.0,
    max_rate_limit_wait: float = DEFAULT_MAX_RATE_LIMIT_WAIT,
    reserve_quota: int = 0,
    collapse_same_author: bool = False,
    since_override: str | None = None,
    env: dict[str, str] | None = None,
) -> dict[str, Any]:
    """Run V2EX collection and return a `state.json` snapshot 100% compatible with collect/triage/audit."""
    prev = previous or {}
    if prev and prev.get("schema") != 1:
        raise ValueError("Unrecognized prior snapshot")

    patterns = compile_v2ex_patterns(watch)
    catalog_ids = {m["id"] for m in catalog["models"]}
    if set(patterns) != catalog_ids:
        raise ValueError("Update watchlist.json and catalog.json together")

    cutoff = (today - timedelta(days=89)).isoformat()
    cursors = dict(prev.get("cursors", {}))
    if since_override:
        audit.day(since_override)
        since = max(cutoff, since_override)
    else:
        start = (
            date.fromisoformat(cursors["V2EX"]) - timedelta(days=2)
            if "V2EX" in cursors
            else today - timedelta(days=29)
        )
        since = max(cutoff, start.isoformat())

    known_urls = {r["url"] for m in catalog["models"] for r in m["reviews"]}
    reviewed_accounts = {
        (r["platform"], identity(r["platform"], r["author"]), m["id"])
        for m in catalog["models"]
        for r in m["reviews"]
    }

    rows = {r["id"]: r for r in prev.get("rows", []) if r["day"] >= cutoff}
    old_ids = set(rows)
    stats: dict[str, Any] = dict(prev.get("sources", {}))
    info: dict[str, Any] = dict(
        since=since,
        queries=0,
        scanned=0,
        matched=0,
        capped=0,
        errors=[],
        status="skipped",
    )
    stats["V2EX"] = info

    cleaned_token = resolve_token(token, env=env)
    if not cleaned_token:
        info["reason"] = "skipped_missing_token"
        prior_resume = extract_resume_from_previous(prev)
        if prior_resume.in_progress or prior_resume.topic_watermarks or prior_resume.node_watermarks:
            info["resume"] = prior_resume.to_dict()
    else:
        stream = v2ex(
            watch,
            since,
            info,
            cleaned_token,
            patterns,
            fetch=fetch,
            opener=opener,
            sleep=sleep,
            clock=clock,
            previous=prev,
            nodes=nodes,
            expand_legacy_defaults=expand_legacy_defaults,
            start_page=start_page,
            max_pages=max_pages,
            max_reply_pages=max_reply_pages,
            max_requests=max_requests,
            min_interval=min_interval,
            max_retries=max_retries,
            base_backoff=base_backoff,
            max_rate_limit_wait=max_rate_limit_wait,
            reserve_quota=reserve_quota,
            env=env,
        )
        for post in stream:
            info["scanned"] += 1
            if not since <= post["day"] <= today.isoformat():
                continue
            key = digest(post["source"], post["url"])
            rows.pop(key, None)
            cand = v2ex_candidate(post, patterns)
            if cand:
                rows[key] = cand
                info["matched"] += 1

        if info["errors"]:
            info["status"] = "partial" if (info["queries"] > 0 or info["scanned"] > 0) else "failed"
        else:
            info["status"] = "ok"
            info.pop("reason", None)
            cursors["V2EX"] = today.isoformat()

    unique: dict[str, dict[str, Any]] = {}
    fingerprints: set[tuple[str, str, tuple[str, ...]]] = set()
    author_buckets: dict[tuple[str, str, tuple[str, ...], str], str] = {}
    excluded = 0
    duplicates = 0

    for row in sorted(rows.values(), key=lambda r: (r["day"], r["url"])):
        if (
            row["id"] in ignored
            or row["url"] in known_urls
            or (
                len(row["models"]) == 1
                and (row["source"], row["account"], row["models"][0]) in reviewed_accounts
            )
        ):
            excluded += 1
            continue
        fp_key = (row["source"], row["fingerprint"], tuple(row["models"]))
        if fp_key in fingerprints:
            duplicates += 1
            continue
        fingerprints.add(fp_key)
        if collapse_same_author and row["source"] == "V2EX":
            author_key = (row["source"], row["account"], tuple(row["models"]), row["lane"])
            prev_id = author_buckets.get(author_key)
            if prev_id is not None:
                unique.pop(prev_id, None)
                duplicates += 1
            author_buckets[author_key] = row["id"]
        unique[row["id"]] = row

    state: dict[str, Any] = dict(
        schema=1,
        day=today.isoformat(),
        sources=stats,
        cursors=cursors,
        added=len(set(unique) - old_ids),
        duplicates=duplicates,
        excluded=excluded,
        rows=list(unique.values()),
    )
    if isinstance(prev.get("checks"), dict) and prev["checks"]:
        valid_checks = {
            cid: st for cid, st in prev["checks"].items() if cid in unique
        }
        if valid_checks:
            state["checks"] = valid_checks
    return state


def atomic_write_json(path: Path, data: Any) -> bytes:
    """Atomically write formatted UTF-8 JSON (strictly no NaN) and return the exact written bytes."""
    path.parent.mkdir(parents=True, exist_ok=True)
    text = json.dumps(data, ensure_ascii=False, indent=2, allow_nan=False) + "\n"
    raw = text.encode("utf8")
    stream = tempfile.NamedTemporaryFile(dir=path.parent, mode="wb", delete=False)
    tmp = Path(stream.name)
    try:
        with stream:
            stream.write(raw)
        if path.exists():
            tmp.chmod(path.stat().st_mode)
        tmp.replace(path)
    finally:
        tmp.unlink(missing_ok=True)
    return raw


def record_inbox_diagnostics(
    inbox_dir: Path,
    *,
    env: dict[str, str] | None = None,
    step_summary_path: Path | None = None,
) -> dict[str, Any]:
    """Annotate V2EX skip/run diagnostics in an inbox output directory without exposing secrets."""
    source_env = os.environ if env is None else env
    token_present = has_token(env=source_env)
    watch_path = ROOT / "watchlist.json"
    watch = json.loads(watch_path.read_text(encoding="utf8")) if watch_path.exists() else {}
    configured_nodes = resolve_nodes(watch, env=source_env)

    inbox_dir.mkdir(parents=True, exist_ok=True)
    state_path = inbox_dir / "state.json"
    readme_path = inbox_dir / "README.md"

    status = "skipped"
    reason = "skipped_missing_token" if not token_present else "unknown"
    queries = scanned = matched = capped = 0
    errors: list[str] = []
    has_resume = False
    snap_hash: str | None = None

    if state_path.exists():
        state = audit.loads(state_path.read_bytes())
        v2_info = state.get("sources", {}).get("V2EX")
        if isinstance(v2_info, dict):
            status = str(v2_info.get("status", "skipped"))
            queries = int(v2_info.get("queries", 0))
            scanned = int(v2_info.get("scanned", 0))
            matched = int(v2_info.get("matched", 0))
            capped = int(v2_info.get("capped", 0))
            errors = [str(e) for e in v2_info.get("errors", [])]
            resume_obj = v2_info.get("resume")
            has_resume = bool(isinstance(resume_obj, dict) and resume_obj.get("in_progress"))

            if status == "skipped" and not token_present:
                reason = "skipped_missing_token"
                v2_info["reason"] = reason
            elif isinstance(v2_info.get("reason"), str) and v2_info["reason"]:
                reason = v2_info["reason"]
            elif status == "ok":
                reason = "ok"
            elif errors:
                reason = errors[0]
            else:
                reason = status

        raw_bytes = atomic_write_json(state_path, state)
        snap_hash = snapshot_sha256(raw_bytes)

        if readme_path.exists() and status == "skipped" and reason == "skipped_missing_token":
            readme_text = readme_path.read_text(encoding="utf8")
            updated_readme = re.sub(
                r"^(\|\s*V2EX\s*\|\s*[0-9]{4}-[0-9]{2}-[0-9]{2}\s*\|\s*)skipped\s*(\|)",
                r"\1skipped (skipped_missing_token) \2",
                readme_text,
                count=1,
                flags=re.M,
            )
            if updated_readme != readme_text:
                readme_path.write_text(updated_readme, encoding="utf8")

    diagnostics: dict[str, Any] = {
        "source": "V2EX",
        "api_version": "2.0",
        "token_configured": token_present,
        "status": status,
        "reason": reason,
        "configured_nodes": configured_nodes,
        "queries": queries,
        "scanned": scanned,
        "matched": matched,
        "capped": capped,
        "errors": errors,
        "has_resume_cursor": has_resume,
        "snapshot_sha256": snap_hash,
    }
    atomic_write_json(inbox_dir / "v2ex-diagnostics.json", diagnostics)

    summary_target = step_summary_path
    if summary_target is None and source_env.get("GITHUB_STEP_SUMMARY"):
        summary_target = Path(source_env["GITHUB_STEP_SUMMARY"])
    summary_line = (
        f"- **V2EX API 2.0 诊断**: status=`{status}`, reason=`{reason}`, "
        f"token_configured=`{token_present}`, nodes=`{','.join(configured_nodes)}`, "
        f"queries=`{queries}`, scanned=`{scanned}`, matched=`{matched}`, "
        f"capped=`{capped}`, resume_pending=`{has_resume}`"
    )
    if summary_target is not None:
        summary_target.parent.mkdir(parents=True, exist_ok=True)
        with open(summary_target, "a", encoding="utf8") as stream:
            print("", file=stream)
            print(summary_line, file=stream)

    return diagnostics


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__, allow_abbrev=False)
    parser.add_argument(
        "--record-diagnostics",
        type=Path,
        metavar="INBOX_DIR",
        help="Annotate V2EX skip/run diagnostics in an existing inbox directory and exit 0",
    )
    parser.add_argument("--previous", type=Path, help="Prior state.json snapshot for incremental/resume")
    parser.add_argument("--out", type=Path, default=Path("build/v2ex-inbox"), help="Output directory")
    parser.add_argument("--nodes", help="Comma-separated V2EX node slugs override")
    parser.add_argument("--start-page", type=int, default=DEFAULT_START_PAGE)
    parser.add_argument("--max-pages", type=int, default=None)
    parser.add_argument("--max-reply-pages", type=int, default=None)
    parser.add_argument("--max-requests", type=int, default=None)
    parser.add_argument("--min-interval", type=float, default=DEFAULT_MIN_INTERVAL)
    parser.add_argument("--since", help="Explicit YYYY-MM-DD lower bound override")
    parser.add_argument(
        "--collapse-same-author",
        action="store_true",
        help="Keep only the latest candidate per V2EX author/model/lane in rows",
    )
    args = parser.parse_args(argv)

    if args.record_diagnostics is not None:
        diag = record_inbox_diagnostics(args.record_diagnostics)
        if diag["status"] == "skipped" and diag["reason"] == "skipped_missing_token":
            print(
                "::notice title=V2EX collector skipped::"
                "reason=skipped_missing_token (configure Actions secret V2EX_TOKEN to enable V2EX API 2.0)"
            )
        else:
            print(
                f"V2EX diagnostics: status={diag['status']} reason={diag['reason']} "
                f"queries={diag['queries']} scanned={diag['scanned']} matched={diag['matched']}"
            )
        return 0

    previous = audit.loads(args.previous.read_bytes()) if args.previous else {}
    watch = json.loads((ROOT / "watchlist.json").read_text(encoding="utf8"))
    ignored = audit.ignored_posts(ROOT / "ignored.json")
    catalog = prepare(audit.loads((ROOT / "catalog.json").read_bytes()), ignored)
    today = datetime.now(timezone.utc).date()

    state = collect_v2ex(
        today,
        previous,
        watch,
        catalog,
        ignored,
        nodes=args.nodes,
        start_page=args.start_page,
        max_pages=args.max_pages,
        max_reply_pages=args.max_reply_pages,
        max_requests=args.max_requests,
        min_interval=args.min_interval,
        collapse_same_author=args.collapse_same_author,
        since_override=args.since,
    )
    probes = [
        dict(post=r["url"], versions=r["models"], tags=r["tags"], status="unverified")
        for r in state["rows"]
        if r["tags"] and r["lane"] in ("experience", "engineering")
    ]
    args.out.mkdir(parents=True, exist_ok=True)
    atomic_write_json(args.out / "state.json", state)
    atomic_write_json(args.out / "probes.json", probes)
    diag = record_inbox_diagnostics(args.out)
    v2_groups = group([r for r in state["rows"] if r["source"] == "V2EX"])
    print(
        f"V2EX API 2.0 ({state['day']}): status={diag['status']} reason={diag['reason']} "
        f"queries={diag['queries']} scanned={diag['scanned']} matched={diag['matched']} "
        f"rows={len(state['rows'])} groups={len(v2_groups)}"
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
