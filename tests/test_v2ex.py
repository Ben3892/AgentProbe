"""Comprehensive offline deterministic unit tests for V2EX Official API 2.0 collector."""
from __future__ import annotations

from contextlib import redirect_stdout
from datetime import date, datetime, timezone
import hashlib
import io
import json
from pathlib import Path
import tempfile
import unittest
from unittest.mock import patch
from urllib.error import HTTPError, URLError
from urllib.parse import parse_qs, urlsplit
from urllib.request import OpenerDirector

from reviews import audit, collect as inbox_collect, triage, v2ex
from reviews.build import prepare
from reviews.intake import candidate as intake_candidate, compile_names, digest, group, identity


RAW_WATCH = json.loads((v2ex.ROOT / "watchlist.json").read_text(encoding="utf8"))
RAW_CATALOG = json.loads((v2ex.ROOT / "catalog.json").read_text(encoding="utf8"))
PREPARED_CATALOG = prepare(RAW_CATALOG)
DAY = date(2027, 1, 1)
TS_DEC_31 = int(datetime(2026, 12, 31, 10, 0, tzinfo=timezone.utc).timestamp())
TS_DEC_30 = int(datetime(2026, 12, 30, 9, 0, tzinfo=timezone.utc).timestamp())
TS_DEC_29 = int(datetime(2026, 12, 29, 8, 0, tzinfo=timezone.utc).timestamp())
TS_NOV_01 = int(datetime(2026, 11, 1, 8, 0, tzinfo=timezone.utc).timestamp())

SYNTH_TOKEN = "v2ex-synthetic-offline-fixture-token-0001"


class FakeClock:
    def __init__(self, initial: float = 1_800_000_000.0) -> None:
        self.now = float(initial)
        self.sleeps: list[float] = []

    def __call__(self) -> float:
        return self.now

    def sleep(self, seconds: float) -> None:
        self.sleeps.append(round(float(seconds), 4))
        self.now += max(0.0, float(seconds))


class FakeHTTPResponse:
    def __init__(self, payload: dict | bytes, headers: dict[str, str] | None = None) -> None:
        if isinstance(payload, bytes):
            self._raw = payload
        else:
            self._raw = json.dumps(payload, ensure_ascii=False).encode("utf8")
        self.headers = dict(headers or {})

    def read(self, size: int = -1) -> bytes:
        return self._raw if size < 0 else self._raw[:size]

    def info(self) -> dict[str, str]:
        return self.headers

    def __enter__(self) -> FakeHTTPResponse:
        return self

    def __exit__(self, exc_type, exc, tb) -> bool:
        return False


class RouteOpener:
    """Deterministic offline opener mapping (path, page) or handler callbacks to responses."""

    def __init__(self, handler) -> None:
        self.handler = handler
        self.calls: list[tuple[str, dict[str, str], dict[str, str]]] = []

    def open(self, req, timeout: float = 12.0):
        parsed = urlsplit(req.full_url)
        query = {k: v[0] for k, v in parse_qs(parsed.query).items()}
        headers = {k.lower(): v for k, v in req.header_items()}
        rel_path = parsed.path.removeprefix("/api/v2/")
        self.calls.append((rel_path, query, headers))
        return self.handler(rel_path, query, headers, len(self.calls))


def http_error(
    code: int,
    url: str = "https://www.v2ex.com/api/v2/nodes/programmer/topics?p=1",
    headers: dict[str, str] | None = None,
    body: bytes = b'{"success":false,"message":"rate limited"}',
) -> HTTPError:
    return HTTPError(url, code, f"HTTP {code}", headers or {}, io.BytesIO(body))


class V2EXCollectorTests(unittest.TestCase):
    def setUp(self) -> None:
        # Block accidental real network calls in every unit test.
        blocker = patch.object(
            OpenerDirector,
            "open",
            side_effect=AssertionError("External network access is forbidden in unit tests"),
        )
        blocker.start()
        self.addCleanup(blocker.stop)

    def test_chinese_core_nodes_resolution_and_validation(self) -> None:
        # Legacy 2-node watchlist automatically expands to all 7 core Chinese tech & AI nodes.
        expanded = v2ex.resolve_nodes(RAW_WATCH, env={})
        for expected_node in ("programmer", "ai", "openai", "claude", "python", "create", "coding"):
            self.assertIn(expected_node, expanded)
        self.assertEqual(len(expanded), 7)

        # Custom watch list or explicit nodes / env override are respected in deterministic order.
        self.assertEqual(
            v2ex.resolve_nodes({"v2ex_nodes": ["claude", "python", "claude"]}, env={}),
            ["claude", "python"],
        )
        self.assertEqual(
            v2ex.resolve_nodes(RAW_WATCH, nodes="ai, coding, ai, create", env={}),
            ["ai", "coding", "create"],
        )
        self.assertEqual(
            v2ex.resolve_nodes(RAW_WATCH, env={"V2EX_NODES": "python,programmer"}),
            ["python", "programmer"],
        )

        for bad_node in ("", "../etc", "openai/topics", "node?p=2", "中文节点", "a" * 45):
            with self.assertRaises(ValueError):
                v2ex.validate_node(bad_node)
        with self.assertRaises(ValueError):
            v2ex.resolve_nodes(RAW_WATCH, nodes=[])

    def test_bilingual_aliases_negative_disambiguation_and_no_like_weighting(self) -> None:
        patterns = v2ex.compile_v2ex_patterns(RAW_WATCH)
        self.assertEqual(set(patterns), {m["id"] for m in RAW_CATALOG["models"]})

        # Every canonical name, watchlist alias, and Chinese V2EX exact alias matches uniquely.
        for model in RAW_CATALOG["models"]:
            mid = model["id"]
            aliases = [
                model["name"],
                *RAW_WATCH["models"][mid],
                *v2ex.EXTRA_CHINESE_ALIASES.get(mid, ()),
            ]
            for alias in aliases:
                self.assertEqual(v2ex.v2ex_mentions(f"实测 {alias} 写代码", patterns), [mid], alias)

        # Strict negative disambiguation: bare family names, other SKUs, Apple M4, tutorial steps.
        negatives = (
            "Kimi 写代码怎么样",
            "Kimi K3.2 速度挺快",
            "K3.2 和 K3.1 哪个好",
            "Kimi K3.2 Flash Preview 测试",
            "DeepSeek V4.1 Flash 没有写日期版本",
            "DeepSeek V3 和 R1 对比",
            "1214 端口连接超时",
            "1017 错误码排查",
            "Qwen4 本地部署",
            "千问4 写 Python",
            "Qwen4-35B 没有写 A3B",
            "千问3.8 模型体验",
            "GLM-5 怎么样",
            "GLM-5.4.1 小版本",
            "GLM-5.4-Flash 免费额度",
            "GLM-5.4-Air 接口体验",
            "GLM-5.4 极速版 延迟低",
            "MiniMax 语音合成",
            "MiniMax M4 Preview 预览",
            "MiniMax M4-Lightning 体验",
            "Mac mini M4 跑本地大模型很安静",
            "Step 5: build the Docker image",
            "部署大模型报错：Step 5：重启 Nginx 容器",
            "大模型排障记录：step-1 拉代码，step-2 装依赖，step-5 启动失败",
            "Gemini 4 写前端",
            "Neon Postgres 数据库连接池",
            "GPT-6.2 不带后缀",
            "Sol 链上交易拥堵",
            "Astra 6.30 版本号不符",
            "Grok 4.80 版本号不符",
            "Claude Opus 写 Rust",
        )
        for text in negatives:
            self.assertEqual(v2ex.v2ex_mentions(text, patterns), [], text)

        # Water replies and invite/referral spam are rejected.
        for noise in (
            "+1",
            "mark 一下",
            "插眼",
            "感谢楼主分享！",
            "同求",
            "我实测 Kimi K3.2 Flash 很好用，注册填邀请码领额度",
            "GLM-5.4 返利链接 https://example.com/?aff=12345",
        ):
            p = dict(
                source="V2EX",
                url="https://www.v2ex.com/t/100#reply1",
                author="v2user",
                context="",
                day="2026-12-30",
                body=noise,
            )
            self.assertIsNone(v2ex_candidate := v2ex.v2ex_candidate(p, patterns), noise)

        # V2EX `thanks` / heart counts never alter candidate fields, priority, or vote counts.
        base_post = dict(
            source="V2EX",
            url="https://www.v2ex.com/t/100#reply2",
            author="coder_cn",
            context="",
            day="2026-12-30",
            body="我在生产项目里实测用 GLM-5.4 重构 Python 异步代码，一次通过非常稳！",
        )
        low_thanks = v2ex.v2ex_candidate(dict(base_post, thanks=0), patterns)
        high_thanks = v2ex.v2ex_candidate(dict(base_post, thanks=999), patterns)
        self.assertEqual(low_thanks, high_thanks)
        self.assertNotIn("thanks", low_thanks)
        self.assertEqual(low_thanks["lane"], "experience")
        self.assertEqual(low_thanks["sentiment"], "positive")

    def test_multi_node_topic_pagination_supplements_and_multipage_replies(self) -> None:
        clock = FakeClock()

        def handler(path: str, query: dict[str, str], headers: dict[str, str], call_no: int):
            self.assertEqual(headers.get("authorization"), f"Bearer {SYNTH_TOKEN}")
            page = int(query.get("p", "1"))
            if path == "nodes/programmer/topics":
                if page == 1:
                    # Notice: real V2EX node topic listings omit `member` and `supplements`.
                    return FakeHTTPResponse(
                        {
                            "success": True,
                            "result": [
                                {
                                    "id": 201,
                                    "title": "后端异步模块重构记录",
                                    "content": "我今天花了一下午在项目里实测重构 Python 服务，编译和单测一次通过，很稳。",
                                    "replies": 3,
                                    "created": TS_DEC_30,
                                    "last_touched": TS_DEC_31,
                                }
                            ],
                            "pagination": {"per_page": 1, "total": 2, "pages": 2},
                        }
                    )
                if page == 2:
                    return FakeHTTPResponse(
                        {
                            "success": True,
                            "result": [
                                {
                                    "id": 202,
                                    "title": "两年前的老帖子",
                                    "content": "旧内容 GLM-5.4",
                                    "replies": 10,
                                    "created": TS_NOV_01,
                                    "last_touched": TS_NOV_01,
                                }
                            ],
                            "pagination": {"per_page": 1, "total": 2, "pages": 2},
                        }
                    )
            if path == "topics/201":
                # Topic detail provides `member` AND `supplements` (附言) naming the exact model!
                return FakeHTTPResponse(
                    {
                        "success": True,
                        "result": {
                            "id": 201,
                            "title": "后端异步模块重构记录",
                            "content": "我今天花了一下午在项目里实测重构 Python 服务，编译和单测一次通过，很稳。",
                            "replies": 3,
                            "created": TS_DEC_30,
                            "last_touched": TS_DEC_31,
                            "member": {"username": "op_author"},
                            "supplements": [
                                {
                                    "id": 11,
                                    "content": "附言 1：补充说明一下，这次全程用的是 千问4-35B-A3B 本地量化接入。",
                                    "created": TS_DEC_30 + 600,
                                },
                                {
                                    "id": 12,
                                    "content": "附言 2：第二天压测也没有发现回归 bug。",
                                    "created": TS_DEC_31,
                                },
                            ],
                        },
                    }
                )
            if path == "topics/201/replies":
                if page == 1:
                    return FakeHTTPResponse(
                        {
                            "success": True,
                            "result": [
                                {
                                    "id": 9001,
                                    "content": "我也在自己的 Go 代码库里实测用来修 bug，工具调用很稳，推荐！",
                                    "created": TS_DEC_30 + 1200,
                                    "member": {"username": "floor_one"},
                                    "thanks": 88,
                                },
                                {
                                    "id": 9002,
                                    "content": "mark 一下",
                                    "created": TS_DEC_30 + 1800,
                                    "member": {"username": "water_user"},
                                },
                            ],
                            "pagination": {"per_page": 2, "total": 3, "pages": 2},
                        }
                    )
                if page == 2:
                    return FakeHTTPResponse(
                        {
                            "success": True,
                            "result": [
                                {
                                    "id": 9003,
                                    "content": "我用 Qwen4-35B-A3B 跑复杂工作流时偶尔会重复读取文件打转，不稳定。",
                                    "created": TS_DEC_31,
                                    "member": {"username": "floor_three"},
                                }
                            ],
                            "pagination": {"per_page": 2, "total": 3, "pages": 2},
                        }
                    )
            if path == "nodes/ai/topics":
                return FakeHTTPResponse(
                    {"success": True, "result": [], "pagination": {"per_page": 20, "total": 0, "pages": 1}}
                )
            raise AssertionError(f"Unexpected API call: {path} {query}")

        opener = RouteOpener(handler)
        state = v2ex.collect_v2ex(
            DAY,
            {},
            RAW_WATCH,
            PREPARED_CATALOG,
            token=SYNTH_TOKEN,
            opener=opener,
            sleep=clock.sleep,
            clock=clock,
            nodes=["programmer", "ai"],
            max_pages=3,
            max_reply_pages=4,
        )

        self.assertEqual(state["sources"]["V2EX"]["status"], "ok")
        self.assertEqual(state["cursors"]["V2EX"], DAY.isoformat())
        # Old topic 202 (< since) was NOT fetched for detail or replies!
        requested_paths = [(p, q.get("p")) for p, q, _ in opener.calls]
        self.assertEqual(
            requested_paths,
            [
                ("nodes/programmer/topics", "1"),
                ("topics/201", None),
                ("topics/201/replies", "1"),
                ("topics/201/replies", "2"),
                ("nodes/programmer/topics", "2"),
                ("nodes/ai/topics", "1"),
            ],
        )

        by_url = {r["url"]: r for r in state["rows"]}
        self.assertEqual(len(by_url), 3)

        # 1) Main post picked up `千问4-35B-A3B` from `supplements` 附言 1!
        op_row = by_url["https://www.v2ex.com/t/201"]
        self.assertEqual(op_row["models"], ["qwen4-35b-a3b"])
        self.assertTrue(op_row["explicit"])
        self.assertEqual(op_row["lane"], "experience")
        self.assertEqual(op_row["sentiment"], "positive")

        # 2) Floor 1 reply did not repeat model version -> inherited single version from OP + supplement!
        r1_row = by_url["https://www.v2ex.com/t/201#reply9001"]
        self.assertEqual(r1_row["models"], ["qwen4-35b-a3b"])
        self.assertFalse(r1_row["explicit"])
        self.assertEqual(r1_row["lane"], "attribution")
        self.assertEqual(r1_row["sentiment"], "unknown")
        self.assertIn("coding", r1_row["tasks"])
        self.assertIn("agent", r1_row["tasks"])

        # 3) Floor 3 on page 2 explicitly named Qwen4-35B-A3B -> direct experience with oscillation tag!
        r3_row = by_url["https://www.v2ex.com/t/201#reply9003"]
        self.assertEqual(r3_row["models"], ["qwen4-35b-a3b"])
        self.assertTrue(r3_row["explicit"])
        self.assertEqual(r3_row["lane"], "experience")
        self.assertEqual(r3_row["sentiment"], "negative")
        self.assertIn("oscillation", r3_row["tags"])

    def test_single_version_parent_inheritance_vs_multiversion_blocking(self) -> None:
        clock = FakeClock()
        topics_db = {
            # Topic 301: Single watched version + Claude Code harness (NOT a competing Claude LLM!).
            "301": {
                "id": 301,
                "title": "在 Claude Code 里接入 GLM-5.4 写代码实测",
                "content": "我配置好之后写了一整天后端代码，体验不错。",
                "replies": 2,
                "created": TS_DEC_30,
                "last_touched": TS_DEC_30,
                "member": {"username": "author_301"},
                "supplements": [],
            },
            # Topic 302: Mixes TWO watched versions (GLM-5.4 vs Kimi K3.2 Flash).
            "302": {
                "id": 302,
                "title": "GLM-5.4 和 Kimi K3.2 Flash 写代码对比",
                "content": "这两个模型我都试了重构项目。",
                "replies": 2,
                "created": TS_DEC_30,
                "last_touched": TS_DEC_30,
                "member": {"username": "author_302"},
                "supplements": [],
            },
            # Topic 303: Mixes ONE watched version (Claude Opus 5.5) with external competitor (Sonnet).
            "303": {
                "id": 303,
                "title": "Claude Opus 5.5 对比 Claude 3.7 Sonnet 编程体验",
                "content": "我拿同一个仓库测了两边。",
                "replies": 2,
                "created": TS_DEC_30,
                "last_touched": TS_DEC_30,
                "member": {"username": "author_303"},
                "supplements": [],
            },
            # Topic 304: General unversioned AI thread in /go/ai.
            "304": {
                "id": 304,
                "title": "年底了，大家主力用什么大模型写代码？",
                "content": "欢迎分享真实工程体验。",
                "replies": 2,
                "created": TS_DEC_30,
                "last_touched": TS_DEC_30,
                "member": {"username": "author_304"},
                "supplements": [],
            },
        }
        replies_db = {
            "301": [
                {
                    "id": 3011,
                    "content": "我也这么接的，在自己的 Rust 项目里编译修复一次通过，很稳。",
                    "created": TS_DEC_30,
                    "member": {"username": "r_301_inherit"},
                }
            ],
            "302": [
                {
                    "id": 3021,
                    "content": "我实测写 Python 代码第一个明显更稳，推荐！",
                    "created": TS_DEC_30,
                    "member": {"username": "r_302_ambiguous_blocked"},
                },
                {
                    "id": 3022,
                    "content": "我只实测过 Kimi K3.2 Flash 写前端代码，速度很快好用。",
                    "created": TS_DEC_30,
                    "member": {"username": "r_302_explicit_in_comparison"},
                },
            ],
            "303": [
                {
                    "id": 3031,
                    "content": "我用下来第二个性价比高很多，写代码足够好用了。",
                    "created": TS_DEC_30,
                    "member": {"username": "r_303_external_blocked"},
                }
            ],
            "304": [
                {
                    "id": 3041,
                    "content": "我用的国产免费模型写脚本还行。",
                    "created": TS_DEC_30,
                    "member": {"username": "r_304_vague_blocked"},
                },
                {
                    "id": 3042,
                    "content": "我主力用 DeepSeek-V4.1-Flash-1214 写 Go 微服务代码，工具调用很稳！",
                    "created": TS_DEC_30,
                    "member": {"username": "r_304_explicit_hit"},
                },
            ],
        }

        def handler(path: str, query: dict[str, str], headers: dict[str, str], call_no: int):
            if path == "nodes/ai/topics":
                return FakeHTTPResponse(
                    {
                        "success": True,
                        "result": list(topics_db.values()),
                        "pagination": {"per_page": 20, "total": 4, "pages": 1},
                    }
                )
            if path.startswith("topics/") and path.endswith("/replies"):
                tid = path.split("/")[1]
                return FakeHTTPResponse(
                    {
                        "success": True,
                        "result": replies_db[tid],
                        "pagination": {"per_page": 20, "total": len(replies_db[tid]), "pages": 1},
                    }
                )
            if path.startswith("topics/"):
                tid = path.split("/")[1]
                return FakeHTTPResponse({"success": True, "result": topics_db[tid]})
            raise AssertionError(path)

        state = v2ex.collect_v2ex(
            DAY,
            {},
            RAW_WATCH,
            PREPARED_CATALOG,
            token=SYNTH_TOKEN,
            opener=RouteOpener(handler),
            sleep=clock.sleep,
            clock=clock,
            nodes=["ai"],
        )
        by_url = {r["url"]: r for r in state["rows"]}

        # Topic 301 & its reply: Claude Code recognized as harness, single model glm-5-4 inherited cleanly!
        self.assertEqual(by_url["https://www.v2ex.com/t/301"]["lane"], "experience")
        self.assertEqual(by_url["https://www.v2ex.com/t/301"]["models"], ["glm-5-4"])
        self.assertEqual(by_url["https://www.v2ex.com/t/301#reply3011"]["models"], ["glm-5-4"])
        self.assertFalse(by_url["https://www.v2ex.com/t/301#reply3011"]["explicit"])
        self.assertEqual(by_url["https://www.v2ex.com/t/301#reply3011"]["lane"], "attribution")

        # Topic 302 (multi-version): OP routed to attribution; versionless reply 3021 CONSERVATIVELY BLOCKED!
        self.assertEqual(by_url["https://www.v2ex.com/t/302"]["lane"], "attribution")
        self.assertEqual(
            by_url["https://www.v2ex.com/t/302"]["models"], ["glm-5-4", "kimi-k3-2-flash"]
        )
        self.assertNotIn("https://www.v2ex.com/t/302#reply3021", by_url)
        # Explicit reply 3022 inside comparative thread 302 is conservatively kept in attribution!
        self.assertEqual(
            by_url["https://www.v2ex.com/t/302#reply3022"]["models"], ["kimi-k3-2-flash"]
        )
        self.assertEqual(by_url["https://www.v2ex.com/t/302#reply3022"]["lane"], "attribution")

        # Topic 303 (external Sonnet comparison): OP routed to attribution; versionless reply 3031 BLOCKED!
        self.assertEqual(by_url["https://www.v2ex.com/t/303"]["lane"], "attribution")
        self.assertNotIn("https://www.v2ex.com/t/303#reply3031", by_url)

        # Topic 304 (general AI thread): unversioned OP & reply 3041 ignored; explicit reply 3042 captured!
        self.assertNotIn("https://www.v2ex.com/t/304", by_url)
        self.assertNotIn("https://www.v2ex.com/t/304#reply3041", by_url)
        r3042 = by_url["https://www.v2ex.com/t/304#reply3042"]
        self.assertEqual(r3042["models"], ["deepseek-v4-1-flash-1214"])
        self.assertEqual(r3042["lane"], "experience")
        self.assertEqual(r3042["sentiment"], "positive")

    def test_rate_limit_headers_and_429_5xx_backoff(self) -> None:
        # 1) Short X-Rate-Limit-Remaining=0 waits until X-Rate-Limit-Reset + 1s; transient 429 & 503 retry.
        clock = FakeClock(initial=1_000_000.0)
        attempts = {"replies": 0}

        def handler(path: str, query: dict[str, str], headers: dict[str, str], call_no: int):
            if path == "nodes/openai/topics":
                # Remaining quota drops to 0, reset is 6s away (within 30s max_rate_limit_wait).
                return FakeHTTPResponse(
                    {
                        "success": True,
                        "result": [
                            {
                                "id": 401,
                                "title": "GPT-6.3 Astra 编程体验",
                                "content": "我今天用 GPT-6.3 Astra 重构代码一次通过。",
                                "replies": 1,
                                "created": TS_DEC_30,
                            }
                        ],
                        "pagination": {"per_page": 20, "total": 1, "pages": 1},
                    },
                    headers={
                        "X-Rate-Limit-Limit": "600",
                        "X-Rate-Limit-Remaining": "0",
                        "X-Rate-Limit-Reset": str(int(clock.now) + 6),
                    },
                )
            if path == "topics/401":
                if call_no == 2:
                    # First attempt hits transient 503.
                    raise http_error(503, headers={"Retry-After": "3"})
                return FakeHTTPResponse(
                    {
                        "success": True,
                        "result": {
                            "id": 401,
                            "title": "GPT-6.3 Astra 编程体验",
                            "content": "我今天用 GPT-6.3 Astra 重构代码一次通过。",
                            "replies": 1,
                            "created": TS_DEC_30,
                            "member": {"username": "astra_dev"},
                            "supplements": [],
                        },
                    },
                    headers={"X-Rate-Limit-Remaining": "590"},
                )
            if path == "topics/401/replies":
                attempts["replies"] += 1
                if attempts["replies"] == 1:
                    raise http_error(
                        429,
                        headers={
                            "X-Rate-Limit-Remaining": "0",
                            "X-Rate-Limit-Reset": str(int(clock.now) + 4),
                        },
                    )
                return FakeHTTPResponse(
                    {
                        "success": True,
                        "result": [
                            {
                                "id": 4011,
                                "content": "我用 GPT-6.3 Astra 调试复杂 bug 也很稳，推荐。",
                                "created": TS_DEC_30,
                                "member": {"username": "astra_peer"},
                            }
                        ],
                        "pagination": {"per_page": 20, "total": 1, "pages": 1},
                    },
                    headers={"X-Rate-Limit-Remaining": "589"},
                )
            raise AssertionError(path)

        state = v2ex.collect_v2ex(
            DAY,
            {},
            RAW_WATCH,
            PREPARED_CATALOG,
            token=SYNTH_TOKEN,
            opener=RouteOpener(handler),
            sleep=clock.sleep,
            clock=clock,
            nodes=["openai"],
            min_interval=1.0,
            max_rate_limit_wait=30.0,
        )
        self.assertEqual(state["sources"]["V2EX"]["status"], "ok")
        self.assertEqual(len(state["rows"]), 2)
        # Waited 7.0s for quota reset (6 + 1), 3.0s for 503 Retry-After, and 5.0s for 429 reset (4 + 1).
        self.assertIn(7.0, clock.sleeps)
        self.assertIn(3.0, clock.sleeps)
        self.assertIn(5.0, clock.sleeps)

        # 2) Long reset window (> max_rate_limit_wait) stops gracefully as partial instead of hanging!
        long_clock = FakeClock(initial=2_000_000.0)

        def exhausted_handler(path: str, query: dict[str, str], headers: dict[str, str], call_no: int):
            if path == "nodes/openai/topics":
                return FakeHTTPResponse(
                    {
                        "success": True,
                        "result": [
                            {
                                "id": 402,
                                "title": "GPT-6.3 Astra",
                                "content": "我测了 GPT-6.3 Astra",
                                "replies": 0,
                                "created": TS_DEC_30,
                            }
                        ],
                    },
                    headers={
                        "X-Rate-Limit-Remaining": "0",
                        "X-Rate-Limit-Reset": str(int(long_clock.now) + 1800),
                    },
                )
            raise AssertionError("Must not issue further requests when quota is exhausted for 30m")

        partial = v2ex.collect_v2ex(
            DAY,
            {},
            RAW_WATCH,
            PREPARED_CATALOG,
            token=SYNTH_TOKEN,
            opener=RouteOpener(exhausted_handler),
            sleep=long_clock.sleep,
            clock=long_clock,
            nodes=["openai"],
            max_rate_limit_wait=15.0,
        )
        self.assertEqual(partial["sources"]["V2EX"]["status"], "partial")
        self.assertIn("RateLimitExhausted", partial["sources"]["V2EX"]["errors"])
        self.assertTrue(partial["sources"]["V2EX"]["resume"]["in_progress"])
        self.assertEqual(long_clock.sleeps, [])

        # 3) Non-retryable HTTP 401 fails immediately without retrying or leaking the token.
        auth_clock = FakeClock()
        auth_opener = RouteOpener(lambda *_: (_ for _ in ()).throw(http_error(401)))
        failed = v2ex.collect_v2ex(
            DAY,
            {},
            RAW_WATCH,
            PREPARED_CATALOG,
            token=SYNTH_TOKEN,
            opener=auth_opener,
            sleep=auth_clock.sleep,
            clock=auth_clock,
            nodes=["openai"],
        )
        self.assertEqual(len(auth_opener.calls), 1)
        self.assertEqual(failed["sources"]["V2EX"]["status"], "failed")
        self.assertEqual(failed["sources"]["V2EX"]["errors"], ["HTTP 401"])
        self.assertNotIn(SYNTH_TOKEN, json.dumps(failed))

    def test_mid_run_interruption_checkpoint_and_exact_idempotent_resume(self) -> None:
        clock = FakeClock()

        # Dataset across 2 nodes (`programmer` has 2 topic pages; topic 502 has 3 reply pages; `claude` has 1 page).
        def build_handler(*, fail_on_502_reply_page_2: bool = False):
            def handler(path: str, query: dict[str, str], headers: dict[str, str], call_no: int):
                page = int(query.get("p", "1"))
                if path == "nodes/programmer/topics":
                    if page == 1:
                        return FakeHTTPResponse(
                            {
                                "success": True,
                                "result": [
                                    {"id": 501, "title": "T501", "content": "C501", "replies": 0, "created": TS_DEC_29},
                                    {"id": 502, "title": "T502", "content": "C502", "replies": 3, "created": TS_DEC_30},
                                    {"id": 503, "title": "T503", "content": "C503", "replies": 0, "created": TS_DEC_30},
                                ],
                                "pagination": {"per_page": 3, "total": 4, "pages": 2},
                            }
                        )
                    if page == 2:
                        return FakeHTTPResponse(
                            {
                                "success": True,
                                "result": [
                                    {"id": 504, "title": "T504", "content": "C504", "replies": 0, "created": TS_DEC_31},
                                ],
                                "pagination": {"per_page": 3, "total": 4, "pages": 2},
                            }
                        )
                if path == "nodes/claude/topics":
                    return FakeHTTPResponse(
                        {
                            "success": True,
                            "result": [
                                {"id": 601, "title": "T601", "content": "C601", "replies": 0, "created": TS_DEC_31},
                            ],
                            "pagination": {"per_page": 20, "total": 1, "pages": 1},
                        }
                    )
                if path == "topics/501":
                    return FakeHTTPResponse(
                        {
                            "success": True,
                            "result": {
                                "id": 501,
                                "title": "GLM-5.4 脚本重构体验",
                                "content": "我实测用 GLM-5.4 重构了部署脚本，一次通过很好用。PRIVATE_BODY_501",
                                "replies": 0,
                                "created": TS_DEC_29,
                                "member": {"username": "secret_user_501"},
                                "supplements": [],
                            },
                        }
                    )
                if path == "topics/502":
                    return FakeHTTPResponse(
                        {
                            "success": True,
                            "result": {
                                "id": 502,
                                "title": "Kimi K3.2 Flash 多模块编码实测",
                                "content": "我用 Kimi K3.2 Flash 写了后端接口，速度很快很稳。PRIVATE_BODY_502",
                                "replies": 3,
                                "created": TS_DEC_30,
                                "member": {"username": "secret_user_502"},
                                "supplements": [],
                            },
                        }
                    )
                if path == "topics/502/replies":
                    if page == 1:
                        return FakeHTTPResponse(
                            {
                                "success": True,
                                "result": [
                                    {
                                        "id": 5021,
                                        "content": "我用 K3.2 Flash 改前端 bug 也很稳，推荐。",
                                        "created": TS_DEC_30,
                                        "member": {"username": "secret_replier_1"},
                                    }
                                ],
                                "pagination": {"per_page": 1, "total": 3, "pages": 3},
                            }
                        )
                    if page == 2:
                        if fail_on_502_reply_page_2:
                            raise http_error(
                                429,
                                headers={"Retry-After": "120"},
                            )
                        return FakeHTTPResponse(
                            {
                                "success": True,
                                "result": [
                                    {
                                        "id": 5022,
                                        "content": "我在自己的 Python 项目里实测修编译错误也很满意。",
                                        "created": TS_DEC_30,
                                        "member": {"username": "secret_replier_2"},
                                    }
                                ],
                                "pagination": {"per_page": 1, "total": 3, "pages": 3},
                            }
                        )
                    if page == 3:
                        return FakeHTTPResponse(
                            {
                                "success": True,
                                "result": [
                                    {
                                        "id": 5023,
                                        "content": "我用 Kimi K3.2 Flash 跑长任务偶尔漏掉文件未完成。",
                                        "created": TS_DEC_31,
                                        "member": {"username": "secret_replier_3"},
                                    }
                                ],
                                "pagination": {"per_page": 1, "total": 3, "pages": 3},
                            }
                        )
                if path == "topics/503":
                    return FakeHTTPResponse(
                        {
                            "success": True,
                            "result": {
                                "id": 503,
                                "title": "StepFun 5 代码生成测试",
                                "content": "我试了阶跃星辰 Step-5 写小工具代码，整体不错。PRIVATE_BODY_503",
                                "replies": 0,
                                "created": TS_DEC_30,
                                "member": {"username": "secret_user_503"},
                                "supplements": [],
                            },
                        }
                    )
                if path == "topics/504":
                    return FakeHTTPResponse(
                        {
                            "success": True,
                            "result": {
                                "id": 504,
                                "title": "MiniMax M4 调试体验",
                                "content": "我用 MiniMax M4 排查代码问题时经常幻觉编造接口，失望。",
                                "replies": 0,
                                "created": TS_DEC_31,
                                "member": {"username": "secret_user_504"},
                                "supplements": [],
                            },
                        }
                    )
                if path == "topics/601":
                    return FakeHTTPResponse(
                        {
                            "success": True,
                            "result": {
                                "id": 601,
                                "title": "Claude Opus 5.5 架构重构",
                                "content": "我用 Claude Opus 5.5 重构核心引擎代码，一次通过非常稳！",
                                "replies": 0,
                                "created": TS_DEC_31,
                                "member": {"username": "secret_user_601"},
                                "supplements": [],
                            },
                        }
                    )
                raise AssertionError(f"Unexpected request: {path} {query}")

            return handler

        # Baseline uninterrupted single-pass crawl for ground-truth comparison.
        baseline = v2ex.collect_v2ex(
            DAY,
            {},
            RAW_WATCH,
            PREPARED_CATALOG,
            token=SYNTH_TOKEN,
            opener=RouteOpener(build_handler(fail_on_502_reply_page_2=False)),
            sleep=clock.sleep,
            clock=clock,
            nodes=["programmer", "claude"],
            max_pages=2,
            max_reply_pages=5,
        )
        self.assertEqual(baseline["sources"]["V2EX"]["status"], "ok")
        self.assertEqual(len(baseline["rows"]), 8)

        # Interrupted Run 1: fails on topic 502 reply page 2 with HTTP 429 (Retry-After=120 > max_wait=30).
        opener_run1 = RouteOpener(build_handler(fail_on_502_reply_page_2=True))
        state1 = v2ex.collect_v2ex(
            DAY,
            {},
            RAW_WATCH,
            PREPARED_CATALOG,
            token=SYNTH_TOKEN,
            opener=opener_run1,
            sleep=clock.sleep,
            clock=clock,
            nodes=["programmer", "claude"],
            max_pages=2,
            max_reply_pages=5,
            max_rate_limit_wait=30.0,
        )
        self.assertEqual(state1["sources"]["V2EX"]["status"], "partial")
        self.assertNotIn("V2EX", state1["cursors"])
        self.assertIn("HTTP 429", state1["sources"]["V2EX"]["errors"])
        # Topic 501, Topic 502, and Reply 5021 were already collected and MUST NOT be lost!
        urls_run1 = {r["url"] for r in state1["rows"]}
        self.assertEqual(
            urls_run1,
            {
                "https://www.v2ex.com/t/501",
                "https://www.v2ex.com/t/502",
                "https://www.v2ex.com/t/502#reply5021",
            },
        )
        resume1 = state1["sources"]["V2EX"]["resume"]
        self.assertTrue(resume1["in_progress"])
        self.assertEqual(resume1["current_node"], "programmer")
        self.assertEqual(resume1["next_topic_page"], 2)
        self.assertEqual([p["id"] for p in resume1["pending_topics"]], ["502", "503"])
        self.assertEqual(resume1["pending_topics"][0]["next_reply_page"], 2)
        self.assertTrue(resume1["pending_topics"][0]["detail_done"])

        # Privacy check: serialized state1 (including resume cursor!) contains ZERO raw text, usernames, or token!
        serialized_state1 = json.dumps(state1, ensure_ascii=False)
        for forbidden in (
            SYNTH_TOKEN,
            "PRIVATE_BODY_501",
            "PRIVATE_BODY_502",
            "PRIVATE_BODY_503",
            "secret_user_501",
            "secret_user_502",
            "secret_user_503",
            "secret_replier_1",
        ):
            self.assertNotIn(forbidden, serialized_state1)

        # Resumed Run 2: starts directly at topics/502/replies?p=2 without repeating completed calls!
        opener_run2 = RouteOpener(build_handler(fail_on_502_reply_page_2=False))
        state2 = v2ex.collect_v2ex(
            DAY,
            json.loads(serialized_state1),
            RAW_WATCH,
            PREPARED_CATALOG,
            token=SYNTH_TOKEN,
            opener=opener_run2,
            sleep=clock.sleep,
            clock=clock,
            nodes=["programmer", "claude"],
            max_pages=2,
            max_reply_pages=5,
        )
        calls_run2 = [(p, q.get("p")) for p, q, _ in opener_run2.calls]
        self.assertEqual(
            calls_run2,
            [
                ("topics/502/replies", "2"),
                ("topics/502/replies", "3"),
                ("topics/503", None),
                ("nodes/programmer/topics", "2"),
                ("topics/504", None),
                ("nodes/claude/topics", "1"),
                ("topics/601", None),
            ],
        )
        self.assertEqual(state2["sources"]["V2EX"]["status"], "ok")
        self.assertEqual(state2["cursors"]["V2EX"], DAY.isoformat())
        self.assertFalse(state2["sources"]["V2EX"]["resume"]["in_progress"])
        # Zero lost items and 100% identical candidate rows to uninterrupted baseline!
        self.assertEqual(state2["rows"], baseline["rows"])

        # Follow-up Run 3: topic watermarks skip re-fetching unchanged reply pages of topic 502!
        opener_run3 = RouteOpener(build_handler(fail_on_502_reply_page_2=False))
        state3 = v2ex.collect_v2ex(
            DAY,
            state2,
            RAW_WATCH,
            PREPARED_CATALOG,
            token=SYNTH_TOKEN,
            opener=opener_run3,
            sleep=clock.sleep,
            clock=clock,
            nodes=["programmer", "claude"],
            max_pages=2,
            max_reply_pages=5,
        )
        self.assertEqual(state3["added"], 0)
        self.assertEqual(state3["rows"], baseline["rows"])
        self.assertFalse(any(p == "topics/502/replies" for p, _, _ in opener_run3.calls))

    def test_request_budget_truncation_and_resume(self) -> None:
        clock = FakeClock()

        def handler(path: str, query: dict[str, str], headers: dict[str, str], call_no: int):
            if path == "nodes/python/topics":
                return FakeHTTPResponse(
                    {
                        "success": True,
                        "result": [
                            {"id": 701, "title": "T1", "content": "C1", "replies": 0, "created": TS_DEC_30},
                            {"id": 702, "title": "T2", "content": "C2", "replies": 0, "created": TS_DEC_31},
                        ],
                        "pagination": {"per_page": 20, "total": 2, "pages": 1},
                    }
                )
            if path == "topics/701":
                return FakeHTTPResponse(
                    {
                        "success": True,
                        "result": {
                            "id": 701,
                            "title": "GLM-5.4 Python 异步调试",
                            "content": "我用 GLM-5.4 修复了 Python 协程泄漏问题，很稳。",
                            "replies": 0,
                            "created": TS_DEC_30,
                            "member": {"username": "py_u1"},
                            "supplements": [],
                        },
                    }
                )
            if path == "topics/702":
                return FakeHTTPResponse(
                    {
                        "success": True,
                        "result": {
                            "id": 702,
                            "title": "Grok 4.8 Python 脚本体验",
                            "content": "我实测 Grok 4.8 写数据处理代码很快，比较满意。",
                            "replies": 0,
                            "created": TS_DEC_31,
                            "member": {"username": "py_u2"},
                            "supplements": [],
                        },
                    }
                )
            raise AssertionError(path)

        # Budget of 2 requests: 1 for nodes/python/topics + 1 for topics/701; pauses cleanly before topics/702!
        part = v2ex.collect_v2ex(
            DAY,
            {},
            RAW_WATCH,
            PREPARED_CATALOG,
            token=SYNTH_TOKEN,
            opener=RouteOpener(handler),
            sleep=clock.sleep,
            clock=clock,
            nodes=["python"],
            max_requests=2,
        )
        self.assertEqual(part["sources"]["V2EX"]["status"], "partial")
        self.assertEqual(part["sources"]["V2EX"]["reason"], "truncated_max_requests")
        self.assertEqual([r["url"] for r in part["rows"]], ["https://www.v2ex.com/t/701"])

        done = v2ex.collect_v2ex(
            DAY,
            part,
            RAW_WATCH,
            PREPARED_CATALOG,
            token=SYNTH_TOKEN,
            opener=RouteOpener(handler),
            sleep=clock.sleep,
            clock=clock,
            nodes=["python"],
            max_requests=5,
        )
        self.assertEqual(done["sources"]["V2EX"]["status"], "ok")
        self.assertEqual(
            [r["url"] for r in done["rows"]],
            ["https://www.v2ex.com/t/701", "https://www.v2ex.com/t/702"],
        )

    def test_missing_token_graceful_skip_and_workflow_diagnostics_cli(self) -> None:
        opener = RouteOpener(lambda *_: (_ for _ in ()).throw(AssertionError("Must not call API")))
        for empty_env in ({}, {"V2EX_TOKEN": ""}, {"V2EX_TOKEN": "   \n\t  "}):
            state = v2ex.collect_v2ex(
                DAY,
                {},
                RAW_WATCH,
                PREPARED_CATALOG,
                token=None,
                opener=opener,
                env=empty_env,
            )
            info = state["sources"]["V2EX"]
            self.assertEqual(info["status"], "skipped")
            self.assertEqual(info["reason"], "skipped_missing_token")
            self.assertEqual(info["queries"], 0)
            self.assertEqual(info["errors"], [])
            self.assertNotIn("V2EX", state["cursors"])
        self.assertEqual(len(opener.calls), 0)

        # CLI standalone run without token & workflow `--record-diagnostics` mode.
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            out_dir = root / "standalone-inbox"
            summary_file = root / "step_summary.md"
            with patch.dict("os.environ", {"V2EX_TOKEN": "", "V2EX_PAT": "", "GITHUB_STEP_SUMMARY": str(summary_file)}, clear=False):
                buf = io.StringIO()
                with redirect_stdout(buf):
                    rc = v2ex.main(["--out", str(out_dir)])
                self.assertEqual(rc, 0)
                saved_state = audit.loads((out_dir / "state.json").read_bytes())
                self.assertEqual(saved_state["sources"]["V2EX"]["status"], "skipped")
                self.assertEqual(saved_state["sources"]["V2EX"]["reason"], "skipped_missing_token")
                diag = audit.loads((out_dir / "v2ex-diagnostics.json").read_bytes())
                self.assertFalse(diag["token_configured"])
                self.assertEqual(diag["reason"], "skipped_missing_token")
                self.assertEqual(
                    diag["snapshot_sha256"],
                    hashlib.sha256((out_dir / "state.json").read_bytes()).hexdigest(),
                )

                # Simulate `reviews.collect` output directory (like Dec 29 - Jan 1 scheduled runs)
                wf_dir = root / "workflow-inbox"
                wf_dir.mkdir()
                collect_state = {
                    "schema": 1,
                    "day": "2027-01-01",
                    "sources": {
                        "V2EX": {
                            "since": "2026-12-03",
                            "queries": 0,
                            "scanned": 0,
                            "matched": 0,
                            "capped": 0,
                            "errors": [],
                            "status": "skipped",
                        }
                    },
                    "cursors": {},
                    "added": 0,
                    "duplicates": 0,
                    "excluded": 0,
                    "rows": [],
                }
                (wf_dir / "state.json").write_text(json.dumps(collect_state), encoding="utf8")
                (wf_dir / "README.md").write_text(
                    "| 来源 | 从何日检索 | 状态 | 查询 | 读取 | 命中 | 触及上限 |\n"
                    "|---|---|---|---:|---:|---:|---:|\n"
                    "| V2EX | 2026-12-03 | skipped  | 0 | 0 | 0 | 0 |\n",
                    encoding="utf8",
                )
                notice_buf = io.StringIO()
                with redirect_stdout(notice_buf):
                    rc2 = v2ex.main(["--record-diagnostics", str(wf_dir)])
                self.assertEqual(rc2, 0)
                self.assertIn("skipped_missing_token", notice_buf.getvalue())
                updated_wf_state = audit.loads((wf_dir / "state.json").read_bytes())
                self.assertEqual(
                    updated_wf_state["sources"]["V2EX"]["reason"], "skipped_missing_token"
                )
                self.assertIn(
                    "skipped (skipped_missing_token)",
                    (wf_dir / "README.md").read_text(encoding="utf8"),
                )
                self.assertIn("skipped_missing_token", summary_file.read_text(encoding="utf8"))

    def test_same_author_and_repeated_pull_idempotent_deduplication(self) -> None:
        clock = FakeClock()

        def handler(path: str, query: dict[str, str], headers: dict[str, str], call_no: int):
            if path in ("nodes/programmer/topics", "nodes/python/topics"):
                # Same topic 801 returned across two nodes / repeated pulls!
                return FakeHTTPResponse(
                    {
                        "success": True,
                        "result": [
                            {"id": 801, "title": "T801", "content": "C801", "replies": 3, "created": TS_DEC_29}
                        ],
                        "pagination": {"per_page": 20, "total": 1, "pages": 1},
                    }
                )
            if path == "topics/801":
                return FakeHTTPResponse(
                    {
                        "success": True,
                        "result": {
                            "id": 801,
                            "title": "GLM-5.4 后端重构体验",
                            "content": "我用 GLM-5.4 重构了后端鉴权模块，一次通过非常稳！",
                            "replies": 3,
                            "created": TS_DEC_29,
                            "member": {"username": "AliceV2"},
                            "supplements": [],
                        },
                    }
                )
            if path == "topics/801/replies":
                return FakeHTTPResponse(
                    {
                        "success": True,
                        "result": [
                            # Two floors posting identical body text -> merged by fingerprint (`duplicates=1`)!
                            {
                                "id": 8011,
                                "content": "我在生产环境用 GLM-5.4 修了缓存并发 bug，一次通过很稳！",
                                "created": TS_DEC_29,
                                "member": {"username": "AliceV2"},
                            },
                            {
                                "id": 8014,
                                "content": "我在生产环境用 GLM-5.4 修了缓存并发 bug，一次通过很稳！",
                                "created": TS_DEC_29 + 60,
                                "member": {"username": "AliceV2"},
                            },
                            # Distinct follow-up by SAME author (case-insensitive `alicev2`) on same model!
                            {
                                "id": 8012,
                                "content": "补充一下，第二天我又用 GLM-5.4 写了数据库迁移脚本，依然很满意。",
                                "created": TS_DEC_30,
                                "member": {"username": "alicev2"},
                            },
                            # Already-reviewed author in synthetic catalog -> excluded!
                            {
                                "id": 8013,
                                "content": "我实测 GLM-5.4 修 bug 确实好用。",
                                "created": TS_DEC_30,
                                "member": {"username": "AlreadyReviewedUser"},
                            },
                        ],
                        "pagination": {"per_page": 20, "total": 4, "pages": 1},
                    }
                )
            raise AssertionError(path)

        # Build a synthetic catalog where `alreadyrevieweduser` already reviewed `glm-5-4` on V2EX.
        cat_copy = json.loads(json.dumps(RAW_CATALOG))
        for m in cat_copy["models"]:
            if m["id"] == "glm-5-4":
                m["reviews"].append(
                    {
                        "date": "2026-12-25",
                        "author": "alreadyrevieweduser",
                        "verdict": "positive",
                        "task": "Python",
                        "url": "https://www.v2ex.com/t/99999",
                        "summary": "已收录样本",
                    }
                )
        prepared_with_existing = prepare(cat_copy)

        # 1) Standard mode (matches collect.py): identical body merged (`duplicates=1`), reviewed author
        # excluded (`excluded=1`), follow-up kept in rows and collapsed to 1 group by `group(rows)`.
        state_std = v2ex.collect_v2ex(
            DAY,
            {},
            RAW_WATCH,
            prepared_with_existing,
            token=SYNTH_TOKEN,
            opener=RouteOpener(handler),
            sleep=clock.sleep,
            clock=clock,
            nodes=["programmer", "python"],
        )
        self.assertEqual(state_std["duplicates"], 1)
        self.assertEqual(state_std["excluded"], 1)
        self.assertEqual(len(state_std["rows"]), 3)
        self.assertEqual(len(group(state_std["rows"])), 1)

        # 2) `collapse_same_author=True` mode collapses same-author follow-ups directly to latest row.
        state_collapsed = v2ex.collect_v2ex(
            DAY,
            {},
            RAW_WATCH,
            prepared_with_existing,
            token=SYNTH_TOKEN,
            opener=RouteOpener(handler),
            sleep=clock.sleep,
            clock=clock,
            nodes=["programmer", "python"],
            collapse_same_author=True,
        )
        self.assertEqual(len(state_collapsed["rows"]), 1)
        self.assertEqual(state_collapsed["rows"][0]["url"], "https://www.v2ex.com/t/801#reply8012")

    def test_triage_audit_build_and_collect_drop_in_compatibility(self) -> None:
        clock = FakeClock()

        def handler(path: str, query: dict[str, str], headers: dict[str, str], call_no: int):
            if path == "nodes/openai/topics":
                return FakeHTTPResponse(
                    {
                        "success": True,
                        "result": [
                            {"id": 910, "title": "T910", "content": "C910", "replies": 1, "created": TS_DEC_30}
                        ],
                        "pagination": {"per_page": 20, "total": 1, "pages": 1},
                    }
                )
            if path == "topics/910":
                return FakeHTTPResponse(
                    {
                        "success": True,
                        "result": {
                            "id": 910,
                            "title": "GPT-6.3 Astra 代码重构体验",
                            "content": "我今天用 GPT-6.3 Astra 重构了服务模块，一次编译通过，很好用。",
                            "replies": 1,
                            "created": TS_DEC_30,
                            "member": {"username": "v2_auditable_author"},
                            "supplements": [],
                        },
                    }
                )
            if path == "topics/910/replies":
                return FakeHTTPResponse(
                    {
                        "success": True,
                        "result": [
                            {
                                "id": 9101,
                                "content": "我在自己的前端项目里实测 GPT-6.3 Astra 修 bug 也很稳，推荐。",
                                "created": TS_DEC_31,
                                "member": {"username": "v2_reply_author"},
                            }
                        ],
                        "pagination": {"per_page": 20, "total": 1, "pages": 1},
                    }
                )
            raise AssertionError(path)

        # Part A: Verify `collect_v2ex` snapshot passes `triage.select`, `triage.main`, `audit.validate`, and `build.prepare`.
        state = v2ex.collect_v2ex(
            DAY,
            {},
            RAW_WATCH,
            PREPARED_CATALOG,
            token=SYNTH_TOKEN,
            opener=RouteOpener(handler),
            sleep=clock.sleep,
            clock=clock,
            nodes=["openai"],
        )
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            reviews_dir = root / "reviews"
            reviews_dir.mkdir()
            snap_path = root / "state.json"
            raw_snap = v2ex.atomic_write_json(snap_path, state)
            expected_snap_sha = v2ex.snapshot_sha256(raw_snap)
            self.assertEqual(len(expected_snap_sha), 64)

            synth_cat = {
                "as_of": DAY.isoformat(),
                "models": [
                    {"id": m["id"], "name": m["name"], "brief": "Synthetic", "reviews": []}
                    for m in RAW_CATALOG["models"]
                ],
            }
            (reviews_dir / "catalog.json").write_text(json.dumps(synth_cat), encoding="utf8")
            (reviews_dir / "ignored.json").write_text("{}", encoding="utf8")

            topic_row = next(r for r in state["rows"] if r["url"] == "https://www.v2ex.com/t/910")
            reply_row = next(
                r for r in state["rows"] if r["url"] == "https://www.v2ex.com/t/910#reply9101"
            )
            self.assertEqual(
                topic_row["id"], digest("V2EX", v2ex.topic_url(910))
            )
            self.assertEqual(
                reply_row["id"], digest("V2EX", v2ex.reply_url(910, 9101))
            )
            self.assertEqual(
                reply_row["account"], identity("V2EX", "v2_reply_author")
            )
            self.assertTrue(
                v2ex.content_sha256(
                    "我在自己的前端项目里实测 GPT-6.3 Astra 修 bug 也很稳，推荐。"
                ).startswith(reply_row["fingerprint"])
            )

            selected_row, snap_day, check = triage.select(raw_snap, reply_row["id"], DAY)
            self.assertEqual(selected_row, reply_row)
            self.assertEqual(snap_day, DAY.isoformat())
            self.assertEqual(check, "not_applicable")

            with patch.object(triage, "ROOT", reviews_dir):
                triage.main(
                    [
                        str(snap_path),
                        reply_row["id"],
                        "--verdict",
                        "positive",
                        "--author",
                        "v2_reply_author",
                        "--task",
                        "前端缺陷修复",
                        "--summary",
                        "作者在前端项目实测修复缺陷表现稳定。",
                        "--manual-review",
                        "--reason",
                        "已逐段核对 V2EX 原帖楼层、作者、版本与实测结论一致",
                    ]
                )
                triage.main([str(snap_path), topic_row["id"], "--ignore"])

            saved_cat = audit.loads((reviews_dir / "catalog.json").read_bytes())
            saved_ign = audit.ignored_posts(reviews_dir / "ignored.json")
            prepared_after = prepare(saved_cat, saved_ign)
            astra = next(m for m in prepared_after["models"] if m["id"] == "gpt-6-3-astra")
            self.assertEqual(astra["all"]["n"], 1)
            raw_astra = next(m for m in saved_cat["models"] if m["id"] == "gpt-6-3-astra")
            audit_rec = raw_astra["reviews"][0]["audit"]
            self.assertEqual(audit_rec["snapshot_sha256"], expected_snap_sha)
            self.assertEqual(audit_rec["fingerprint"], reply_row["fingerprint"])
            self.assertEqual(audit_rec["check"], "not_applicable")
            self.assertEqual(audit_rec["method"], "manual")

        # Part B: Verify drop-in integration with `reviews.collect.collect` & `reviews.collect.report`.
        collect_state = inbox_collect.collect(
            DAY,
            {},
            RAW_WATCH,
            PREPARED_CATALOG,
            (),
            connectors={
                "V2EX": lambda d, s: v2ex.v2ex(
                    RAW_WATCH,
                    d,
                    s,
                    SYNTH_TOKEN,
                    opener=RouteOpener(handler),
                    sleep=clock.sleep,
                    clock=clock,
                    nodes=["openai"],
                )
            },
        )
        self.assertEqual(collect_state["sources"]["V2EX"]["status"], "ok")
        self.assertEqual(len(collect_state["rows"]), 2)
        inbox_md, weekly_md, _, _ = inbox_collect.report(collect_state, PREPARED_CATALOG, "")
        self.assertIn("https://www.v2ex.com/t/910#reply9101", inbox_md)
        self.assertIn("GPT\\-6.3 Astra", weekly_md.replace("GPT-6.3 Astra", "GPT\\-6.3 Astra"))

        # Legacy `sources.v2ex(watch, since, stats, token, patterns, fetch, pause)` positional signature compatibility.
        legacy_stats = {"queries": 0, "capped": 0, "errors": []}
        legacy_watch = dict(RAW_WATCH, v2ex_nodes=["openai"])
        intake_patterns = compile_names(RAW_WATCH)

        def legacy_fetch(url, params, tok):
            self.assertTrue(url.startswith("https://www.v2ex.com/api/v2/"))
            return {
                "success": True,
                "result": [
                    {
                        "id": 3,
                        "created": TS_DEC_30,
                        "content": "我用了 GLM-5.4 写代码很稳",
                        "member": {"username": "abc"},
                        "title": "GLM-5.4",
                        "replies": 1,
                    }
                ],
            }

        legacy_posts = list(
            v2ex.v2ex(
                legacy_watch,
                "2026-12-01",
                legacy_stats,
                SYNTH_TOKEN,
                intake_patterns,
                legacy_fetch,
                lambda _: None,
            )
        )
        self.assertEqual(legacy_posts[0]["url"], "https://www.v2ex.com/t/3")
        self.assertEqual(legacy_posts[1]["url"], "https://www.v2ex.com/t/3#reply3")
        self.assertIsNotNone(intake_candidate(legacy_posts[1], intake_patterns))

    def test_page_range_capping_and_incremental_tail_reply_watermark(self) -> None:
        clock = FakeClock()
        phase = {"run": 1}

        def handler(path: str, query: dict[str, str], headers: dict[str, str], call_no: int):
            page = int(query.get("p", "1"))
            if path == "nodes/coding/topics":
                # start_page=2, max_pages=2 out of 4 total pages -> page 1 skipped, capped incremented!
                self.assertEqual(page, 2)
                replies_count = 3 if phase["run"] == 1 else 4
                touched = TS_DEC_30 if phase["run"] == 1 else TS_DEC_31
                return FakeHTTPResponse(
                    {
                        "success": True,
                        "result": [
                            {
                                "id": 950,
                                "title": "T950",
                                "content": "C950",
                                "replies": replies_count,
                                "created": TS_DEC_30,
                                "last_touched": touched,
                            }
                        ],
                        "pagination": {"per_page": 1, "total": 4, "pages": 4},
                    }
                )
            if path == "topics/950":
                replies_count = 3 if phase["run"] == 1 else 4
                touched = TS_DEC_30 if phase["run"] == 1 else TS_DEC_31
                return FakeHTTPResponse(
                    {
                        "success": True,
                        "result": {
                            "id": 950,
                            "title": "Gemini 4 Neon 前端重构体验",
                            "content": "我用 Gemini 4 Neon 重构了 SVG 动画组件，效果不错。",
                            "replies": replies_count,
                            "created": TS_DEC_30,
                            "last_touched": touched,
                            "member": {"username": "neon_op"},
                            "supplements": [],
                        },
                    }
                )
            if path == "topics/950/replies":
                if page == 1:
                    return FakeHTTPResponse(
                        {
                            "success": True,
                            "result": [
                                {
                                    "id": 9501,
                                    "content": "我实测 Gemini 4 Neon 写代码也很稳。",
                                    "created": TS_DEC_30,
                                    "member": {"username": "neon_r1"},
                                },
                                {
                                    "id": 9502,
                                    "content": "我试了 Gemini Neon 做动画设计很满意。",
                                    "created": TS_DEC_30,
                                    "member": {"username": "neon_r2"},
                                },
                            ],
                            "pagination": {"per_page": 2, "total": 3 if phase["run"] == 1 else 4, "pages": 2},
                        }
                    )
                if page == 2:
                    items = [
                        {
                            "id": 9503,
                            "content": "我用 Gemini 4.0 Neon 调试工具调用一次通过。",
                            "created": TS_DEC_30,
                            "member": {"username": "neon_r3"},
                        }
                    ]
                    if phase["run"] == 2:
                        items.append(
                            {
                                "id": 9504,
                                "content": "第二天补充：别人用 Gemini 4 Neon 修编译 bug 也推荐。",
                                "created": TS_DEC_31,
                                "member": {"username": "neon_r4"},
                            }
                        )
                    return FakeHTTPResponse(
                        {
                            "success": True,
                            "result": items,
                            "pagination": {"per_page": 2, "total": 2 + len(items), "pages": 2},
                        }
                    )
            raise AssertionError(f"Unexpected: {path} {query}")

        with self.assertRaises(ValueError):
            list(v2ex.v2ex(RAW_WATCH, "2026-12-01", {}, SYNTH_TOKEN, start_page=3, max_pages=2))

        opener1 = RouteOpener(handler)
        s1 = v2ex.collect_v2ex(
            DAY,
            {},
            RAW_WATCH,
            PREPARED_CATALOG,
            token=SYNTH_TOKEN,
            opener=opener1,
            sleep=clock.sleep,
            clock=clock,
            nodes=["coding"],
            start_page=2,
            max_pages=2,
            max_reply_pages=5,
        )
        self.assertEqual(s1["sources"]["V2EX"]["capped"], 1)
        self.assertEqual(len(s1["rows"]), 4)

        # Run 2: 1 new reply added on page 2 -> skips reply page 1 via watermark and fetches reply page 2!
        phase["run"] = 2
        opener2 = RouteOpener(handler)
        s2 = v2ex.collect_v2ex(
            DAY,
            s1,
            RAW_WATCH,
            PREPARED_CATALOG,
            token=SYNTH_TOKEN,
            opener=opener2,
            sleep=clock.sleep,
            clock=clock,
            nodes=["coding"],
            start_page=2,
            max_pages=2,
            max_reply_pages=5,
        )
        reply_pages_called = [q.get("p") for p, q, _ in opener2.calls if p == "topics/950/replies"]
        self.assertEqual(reply_pages_called, ["2"])
        self.assertEqual(len(s2["rows"]), 5)

    def test_security_fail_closed_quotes_and_network_retry(self) -> None:
        # 1) Control characters / whitespace injection in token rejected without echoing token.
        bad_secret = "bad-token\r\nX-Injected:1"
        with self.assertRaises(ValueError) as ctx:
            v2ex.resolve_token(bad_secret)
        self.assertNotIn("bad-token", str(ctx.exception))
        self.assertFalse(v2ex.has_token(bad_secret))

        # 2) NoRedirect handler refuses HTTP redirects.
        self.assertIsNone(v2ex.NoRedirect().redirect_request(None, None, 302, "Found", {}, "https://evil.invalid"))

        # 3) Invalid numeric IDs fail closed.
        for invalid_id in ("0", "-3", "12/../../x", "12#reply1", True, False, ""):
            with self.assertRaises(ValueError):
                v2ex.positive_id(invalid_id)

        # 4) Quoted or fenced-code mentions are stripped and never attributed as the writer's own view.
        patterns = v2ex.compile_v2ex_patterns(RAW_WATCH)
        for quoted_body in (
            "> 我实测 GLM-5.4 写代码非常好用\n还没空试，先观望一下大家的反馈。",
            "别人说 <blockquote>Kimi K3.2 Flash 一次通过很稳</blockquote> 我还没注册账号。",
            "贴一段配置\n```\nmodel = 'Claude Opus 5.5' # 我觉得很好用\n```\n请问这个字段怎么填？",
        ):
            row = v2ex.v2ex_candidate(
                {
                    "source": "V2EX",
                    "url": "https://www.v2ex.com/t/999#reply5",
                    "author": "quoter",
                    "context": "",
                    "day": "2026-12-30",
                    "body": quoted_body,
                },
                patterns,
            )
            self.assertIsNone(row)

        # 5) Transient URLError / TimeoutError retries and duplicate-key JSON fails closed.
        clock = FakeClock()
        calls = {"n": 0}

        def flaky_handler(path: str, query: dict[str, str], headers: dict[str, str], call_no: int):
            calls["n"] += 1
            if calls["n"] == 1:
                raise URLError("temporary DNS glitch")
            if calls["n"] == 2:
                raise TimeoutError("socket read timed out")
            # Duplicate JSON key rejected by audit.loads!
            return FakeHTTPResponse(b'{"success": true, "success": true, "result": []}')

        st = v2ex.collect_v2ex(
            DAY,
            {},
            RAW_WATCH,
            PREPARED_CATALOG,
            token=SYNTH_TOKEN,
            opener=RouteOpener(flaky_handler),
            sleep=clock.sleep,
            clock=clock,
            nodes=["openai"],
            max_retries=2,
        )
        self.assertEqual(calls["n"], 3)
        self.assertEqual(clock.sleeps, [2.0, 4.0])
        self.assertEqual(st["sources"]["V2EX"]["status"], "failed")
        self.assertEqual(st["sources"]["V2EX"]["errors"], ["ValueError"])

    def test_workflow_yaml_v2ex_passthrough_and_diagnostic_step(self) -> None:
        wf_path = v2ex.ROOT.parent / ".github" / "workflows" / "community-reviews.yml"
        wf_text = wf_path.read_text(encoding="utf8")
        self.assertIn("tests.test_v2ex", wf_text)
        self.assertIn("V2EX_TOKEN: ${{ secrets.V2EX_TOKEN || secrets.V2EX_PAT }}", wf_text)
        self.assertIn("python3 -m reviews.v2ex --record-diagnostics build/inbox", wf_text)
        self.assertNotIn("echo $V2EX_TOKEN", wf_text)
        self.assertNotIn('echo "$V2EX_TOKEN"', wf_text)


if __name__ == "__main__":
    unittest.main()

