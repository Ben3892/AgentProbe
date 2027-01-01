"""Comprehensive offline unit tests for Hugging Face Hub Discussions collection and disambiguation."""
from datetime import date
from email.message import Message
import hashlib
import io
import json
from pathlib import Path
import tempfile
import unittest
from unittest.mock import patch
from urllib.error import HTTPError, URLError

from reviews import ability, audit, huggingface
from reviews.build import prepare
from reviews.collect import ROOT, read
from reviews.intake import compile_names, digest, group, identity, plain

WATCH = json.loads(read(ROOT / "watchlist.json"))
PATTERNS = compile_names(WATCH)
RAW_CATALOG = json.loads(read(ROOT / "catalog.json"))
CATALOG = prepare(RAW_CATALOG)
TODAY = date(2027, 1, 1)

EV_ROOT = "6b35b9f08e7277ec05e9b12f"
EV_STATUS = "6b35f6ba4ebf3a41d07d0adf"
EV_TITLE = "6b35f6ba4ebf3a41d07d0ae0"
EV_REPLY_1 = "6b35f7851acd3c2ef15ad031"
EV_REPLY_2 = "6b360a5c9461035655527054"
EV_HIDDEN = "6b360a5c9461035655527099"


class FakeHTTPResponse:
    def __init__(self, payload):
        self._raw = payload if isinstance(payload, bytes) else json.dumps(payload).encode("utf8")

    def read(self, _limit=None):
        return self._raw

    def __enter__(self):
        return self

    def __exit__(self, *args):
        return False


class ScriptedOpener:
    """Offline URL opener that serves scripted responses or raises scripted exceptions."""

    def __init__(self, routes):
        self.routes = {k: list(v) if isinstance(v, list) else [v] for k, v in routes.items()}
        self.calls = []
        self.headers_seen = []

    def open(self, req, timeout=15):
        url = req.full_url
        self.calls.append((url, timeout))
        self.headers_seen.append({k.lower(): v for k, v in req.header_items()})
        if url not in self.routes or not self.routes[url]:
            raise AssertionError(f"Unexpected offline HTTP request: {url}")
        step = self.routes[url].pop(0)
        if isinstance(step, Exception):
            raise step
        if callable(step):
            step = step(req)
        return FakeHTTPResponse(step)


def http_error(url: str, code: int, retry_after: str | None = None):
    hdrs = Message()
    if retry_after is not None:
        hdrs["Retry-After"] = retry_after
    return HTTPError(url, code, f"HTTP {code}", hdrs, io.BytesIO(b"{}"))


def make_comment_event(event_id: str, author: str | None, raw: str,
                       created_at: str = "2026-12-28T10:00:00.000Z", *,
                       hidden: bool = False, bot: bool = False, reactions: int = 0):
    ev = {
        "id": event_id,
        "createdAt": created_at,
        "type": "comment",
        "data": {
            "edited": False,
            "hidden": hidden,
            "isReport": False,
            "latest": {"raw": raw},
            "reactions": [{"reaction": "👍", "count": reactions}] if reactions else [],
        },
    }
    if author is not None:
        ev["author"] = {"name": author, "type": "bot" if bot else "user"}
    return ev


def make_discussion_summary(repo_id: str, num: int, title: str, *,
                            author: str | None = "alice_dev",
                            created_at: str = "2026-12-28T10:00:00.000Z",
                            num_comments: int = 1, status: str = "open",
                            is_pr: bool = False, reactions: int = 0):
    item = {
        "num": num,
        "repo": {"name": repo_id, "type": "model"},
        "title": title,
        "status": status,
        "createdAt": created_at,
        "isPullRequest": is_pr,
        "numComments": num_comments,
        "topReactions": [{"count": reactions, "reaction": "🔥"}] if reactions else [],
        "numReactionUsers": reactions,
    }
    if author is not None:
        item["author"] = {"name": author, "type": "user"}
    return item


def make_discussion_detail(repo_id: str, num: int, title: str, events: list, *,
                           top_id: str = EV_ROOT, status: str = "open", is_pr: bool = False):
    return {
        "_id": top_id,
        "num": num,
        "repo": {"name": repo_id, "type": "model"},
        "title": title,
        "status": status,
        "createdAt": events[0]["createdAt"] if events else "2026-12-28T10:00:00.000Z",
        "isPullRequest": is_pr,
        "isReport": False,
        "events": events,
    }


class HuggingFaceTargetDiscoveryTests(unittest.TestCase):
    def test_discovers_undercovered_open_weights_and_sorts_by_deficit(self):
        result = huggingface.discover_targets(WATCH, CATALOG)
        target_ids = [t["model_id"] for t in result["targets"]]
        self.assertEqual(set(target_ids), set(huggingface.OFFICIAL_MODEL_REPOS))
        # Ordered from lowest votes (highest deficit) to highest votes below ability.GOAL (50).
        votes = [t["votes"] for t in result["targets"]]
        self.assertEqual(votes, sorted(votes))
        self.assertTrue(all(v < ability.GOAL for v in votes))

        unmapped_ids = {u["model_id"] for u in result["unmapped"]}
        self.assertEqual(unmapped_ids, {"kimi-k3-2-flash", "minimax-m4", "step-5"})

    def test_official_whitelist_blocks_third_party_quant_and_derivative_repos_by_default(self):
        for bad_repo in (
            "bartowski/Qwen4-35B-A3B-GGUF",
            "unsloth/GLM-5.4-bnb-4bit",
            "mlx-community/Qwen3.8-27B-4bit",
            "randomuser/DeepSeek-V4.1-Flash-1214-abliterated",
            "someone/GLM-5.4",
        ):
            with self.subTest(repo=bad_repo), self.assertRaises(ValueError):
                huggingface.discover_targets(
                    WATCH, CATALOG,
                    extra_repos={"qwen4-35b-a3b": [bad_repo]},
                    allow_unofficial=False,
                )

        # When explicitly permitted for audit/testing, classify_repo marks them non-official variant repos.
        q_info = huggingface.classify_repo("bartowski/Qwen4-35B-A3B-GGUF", bound_model="qwen4-35b-a3b")
        self.assertFalse(q_info["official"])
        self.assertEqual(q_info["repo_variant"], "quantized")

        d_info = huggingface.classify_repo("someuser/GLM-5.4-abliterated", bound_model="glm-5-4")
        self.assertFalse(d_info["official"])
        self.assertEqual(d_info["repo_variant"], "derivative")

    def test_cli_repo_override_and_official_companion_extension(self):
        with tempfile.NamedTemporaryFile("w", suffix=".json", encoding="utf8", delete=False) as tmp:
            json.dump({"glm-5-4": ["zai-org/GLM-5.4-Instruct"]}, tmp)
            cfg_path = Path(tmp.name)
        try:
            overrides = huggingface.parse_repo_overrides(
                ["qwen4-35b-a3b=Qwen/Qwen4-35B-A3B-Instruct"], cfg_path
            )
            discovered = huggingface.discover_targets(
                WATCH, CATALOG, extra_repos=overrides, only_models=["glm-5-4", "qwen4-35b-a3b"]
            )
            by_id = {t["model_id"]: [r["repo_id"] for r in t["repos"]] for t in discovered["targets"]}
            self.assertIn("zai-org/GLM-5.4-Instruct", by_id["glm-5-4"])
            self.assertIn("Qwen/Qwen4-35B-A3B-Instruct", by_id["qwen4-35b-a3b"])
        finally:
            cfg_path.unlink(missing_ok=True)


class HuggingFaceEventsAndDisambiguationTests(unittest.TestCase):
    def setUp(self):
        self.qwen_repo = huggingface.classify_repo("Qwen/Qwen4-35B-A3B", bound_model="qwen4-35b-a3b")
        self.glm54_repo = huggingface.classify_repo("zai-org/GLM-5.4", bound_model="glm-5-4")
        self.ds1214_repo = huggingface.classify_repo(
            "deepseek-ai/DeepSeek-V4.1-Flash-1214", bound_model="deepseek-v4-1-flash-1214"
        )
        self.ds1017_repo = huggingface.classify_repo(
            "deepseek-ai/DeepSeek-V4.1-Flash-1017", bound_model="deepseek-v4-1-flash-1017"
        )

    def _classify_single(self, repo_info, title, raw, *, author="dev_user", is_root=True, event_id=EV_ROOT):
        detail = make_discussion_detail(
            repo_info["repo_id"], 42, title,
            [make_comment_event(event_id, author, raw)],
            top_id=event_id if is_root else "6b0000000000000000000000",
        )
        comments, _ = huggingface.extract_comment_events(repo_info["repo_id"], detail)
        return huggingface.classify_event(comments[0], repo_info, PATTERNS)

    def test_event_extraction_ignores_non_comment_hidden_deleted_and_pr(self):
        events = [
            make_comment_event(EV_ROOT, "op_user", "I tested Qwen4-35B-A3B on refactoring our Python agent."),
            {"id": EV_STATUS, "type": "status-change", "createdAt": "2026-12-28T11:00:00.000Z", "data": {"status": "closed"}},
            {"id": EV_TITLE, "type": "title-change", "createdAt": "2026-12-28T11:05:00.000Z", "data": {"title": "New"}},
            {"id": "6b35f6ba4ebf3a41d07d0ae1", "type": "commit", "createdAt": "2026-12-28T11:06:00.000Z", "data": {}},
            make_comment_event(EV_HIDDEN, "hidden_user", "Hidden spam comment here", hidden=True),
            make_comment_event(EV_REPLY_1, None, "Deleted user comment without author field"),
            make_comment_event(EV_REPLY_2, "replier", "I also debugged a Rust compiler crate with Qwen4-35B-A3B and it worked well!"),
        ]
        detail = make_discussion_detail("Qwen/Qwen4-35B-A3B", 15, "Agent coding feedback", events)
        comments, ignored = huggingface.extract_comment_events("Qwen/Qwen4-35B-A3B", detail)
        self.assertEqual(ignored, 4)  # status-change, title-change, commit, hidden
        self.assertEqual(len(comments), 3)  # root, deleted-author (filtered cleanly later), replier

        self.assertTrue(comments[0]["is_root"])
        self.assertEqual(comments[0]["url"], "https://huggingface.co/Qwen/Qwen4-35B-A3B/discussions/15")
        self.assertIsNone(huggingface.classify_event(comments[1], self.qwen_repo, PATTERNS))
        self.assertFalse(comments[2]["is_root"])
        self.assertEqual(
            comments[2]["url"],
            f"https://huggingface.co/Qwen/Qwen4-35B-A3B/discussions/15#{EV_REPLY_2}",
        )

        pr_detail = make_discussion_detail("Qwen/Qwen4-35B-A3B", 16, "Fix README typo", events, is_pr=True)
        pr_comments, _ = huggingface.extract_comment_events("Qwen/Qwen4-35B-A3B", pr_detail)
        self.assertEqual(pr_comments, [])

    def test_four_way_disambiguation_original_vs_quantized_vs_derivative_vs_deployment(self):
        # 1. Original task experience (English + structured Chinese engineering report without literal "我")
        en_res = self._classify_single(
            self.qwen_repo,
            "Multi-file TypeScript refactoring in OpenCode",
            "I served the official Qwen4-35B-A3B weights via vLLM and refactored a 12-file TypeScript service. "
            "Its tool calls and code edits passed our unit tests on the first run. Very reliable!",
        )
        self.assertIsNotNone(en_res)
        en_row, en_rec = en_res
        self.assertEqual(en_rec["category"], "original_experience")
        self.assertEqual(en_rec["variant_kind"], "original")
        self.assertEqual(en_rec["issue_kind"], "capability")
        self.assertTrue(en_rec["eligible_for_vote"])
        self.assertEqual(en_row["lane"], "experience")
        self.assertEqual(en_row["sentiment"], "positive")
        self.assertIn("coding", en_row["tasks"])
        self.assertIn("agent", en_row["tasks"])

        zh_res = self._classify_single(
            self.ds1017_repo,
            "【模型反馈】DeepSeek V4.1 Flash 1017 在复杂项目中存在跨模块回归分析不足的问题",
            "在使用 DeepSeek V4.1 Flash 1017 开发大型 Android 项目时，实际遇到的情况是局部代码修复能编译，"
            "但容易遗漏跨模块冷启动状态恢复。以上反馈来自真实项目开发经历。",
        )
        self.assertIsNotNone(zh_res)
        zh_row, zh_rec = zh_res
        self.assertEqual(zh_rec["category"], "original_experience")
        self.assertTrue(zh_rec["eligible_for_vote"])
        self.assertEqual(zh_row["models"], ["deepseek-v4-1-flash-1017"])

        # 2. Quantized discussions (GGUF, Q4_K_M in HTML <code>, AWQ/GPTQ/EXL2/bnb-4bit/mlx-4bit/NVFP4)
        for q_title, q_body in [
            ("Coding loop on local GGUF", "I ran Qwen4-35B-A3B Q4_K_M in llama.cpp for coding and it loops badly."),
            ("Precision drop", "Tested Qwen4-35B-A3B with <code>bnb-4bit</code> and AWQ, tool calls broke completely."),
            ("Mac Studio test", "Running Qwen4-35B-A3B mlx-4bit and EXL2 on my coding agent workflow, great results."),
            ("Blackwell port", "Tested GLM-5.4 NVFP4 quant at 3.50 bpw for Python refactoring, works great."),
        ]:
            repo = self.glm54_repo if "GLM-5.4" in q_body else self.qwen_repo
            _, q_rec = self._classify_single(repo, q_title, q_body)
            with self.subTest(quant=q_title):
                self.assertEqual(q_rec["variant_kind"], "quantized")
                self.assertEqual(q_rec["category"], "quantized")
                self.assertFalse(q_rec["eligible_for_vote"])

        # 3. Derivative / fine-tune / merge / distill / abliterated discussions & unofficial repos
        for d_repo, d_title, d_body in [
            (self.qwen_repo, "LoRA SFT result", "I fine-tuned Qwen4-35B-A3B with QLoRA in LLaMAFactory for coding and it improved."),
            (self.qwen_repo, "Merged checkpoint", "My mergekit slerp model merge of Qwen4-35B-A3B writes great Python code."),
            (self.ds1214_repo, "Uncensored variant", "I tested the abliterated distill version of DeepSeek-V4.1-Flash-1214 on coding."),
            (huggingface.classify_repo("community-lab/Qwen4-35B-A3B-Coder-FT", bound_model="qwen4-35b-a3b"),
             "Great coding results", "I used Qwen4-35B-A3B to refactor our backend service and all tests passed!"),
        ]:
            _, d_rec = self._classify_single(d_repo, d_title, d_body)
            with self.subTest(derivative=d_title):
                self.assertEqual(d_rec["variant_kind"], "derivative")
                self.assertEqual(d_rec["category"], "derivative")
                self.assertFalse(d_rec["eligible_for_vote"])

        # 4. Pure deployment / loader / tokenizer / OOM / speculative decoding / throughput discussions
        for dep_title, dep_body in [
            ("vLLM startup crash",
             "I tried loading Qwen4-35B-A3B in vLLM and it failed with a bug:\n"
             "```python\nKeyError: 'Qwen4MoeForCausalLM'\ntorch.cuda.OutOfMemoryError: CUDA out of memory\n```"),
            ("Missing template", "tokenizer_config.json is missing chat_template.jinja when loading GLM-5.4 in transformers."),
            ("VRAM sizing for GLM-5.4", "Memory sizing for GLM-5.4 from this repo's file sizes: requires 4x H100 80GB."),
            ("Speculative decoding recipe",
             "vLLM's built-in n-gram speculation and greedy decoding took throughput from 3.1 to 6.4 tok/s on 2x B200."),
            ("Please upload weights", "Please upload safetensors FP8 weights, shard 00012 download is corrupted with sha256 mismatch."),
        ]:
            repo = self.glm54_repo if "GLM-5.4" in (dep_title + dep_body) else self.qwen_repo
            dep_row, dep_rec = self._classify_single(repo, dep_title, dep_body)
            with self.subTest(deployment=dep_title):
                self.assertEqual(dep_rec["issue_kind"], "deployment_only")
                self.assertEqual(dep_rec["category"], "deployment_only")
                self.assertEqual(dep_row["lane"], "engineering")
                self.assertFalse(dep_rec["eligible_for_vote"])

    def test_conservative_version_attribution_and_no_reaction_inflation(self):
        # Cross-generation / sibling / external model comparisons must route to attribution, never single-model vote.
        comparisons = [
            (self.glm54_repo, "48h coding comparison",
             "I tested GLM-5.4 vs GLM-5.3 on my Rust refactoring tasks; 5.4 does not outperform 5.3."),
            (self.glm54_repo, "Smaller size request",
             "I tested this architecture; why not release the 30B model variant of GLM-5.4 for coding?"),
            (self.ds1214_repo, "API test: 1017 finished it",
             "I tested DeepSeek-V4.1-Flash-1214 on 3 HTML game builds; third truncated while 1017 finished it."),
            (self.ds1214_repo, "External comparison",
             "I ran DeepSeek-V4.1-Flash-1214 next to Claude Opus 5.5 on coding tasks and Opus was faster."),
            (self.qwen_repo, "Wrong model discussed",
             "I used GLM-5.4 in OpenCode today for Python debugging and it worked great!"),
        ]
        for repo, title, body in comparisons:
            row, rec = self._classify_single(repo, title, body)
            with self.subTest(comparison=title):
                self.assertEqual(rec["category"], "attribution")
                self.assertEqual(row["lane"], "attribution")
                self.assertEqual(row["sentiment"], "unknown")
                self.assertFalse(rec["eligible_for_vote"])

        # High emoji reaction counts must never upgrade non-experience or inflate votes.
        detail_low = make_discussion_detail(
            "Qwen/Qwen4-35B-A3B", 99, "Coding refactor experience",
            [make_comment_event(EV_ROOT, "alice", "I used Qwen4-35B-A3B to debug a C++ parser and it worked well.", reactions=0)],
        )
        detail_high = make_discussion_detail(
            "Qwen/Qwen4-35B-A3B", 99, "Coding refactor experience",
            [make_comment_event(EV_ROOT, "alice", "I used Qwen4-35B-A3B to debug a C++ parser and it worked well.", reactions=9999)],
        )
        c_low, _ = huggingface.extract_comment_events("Qwen/Qwen4-35B-A3B", detail_low)
        c_high, _ = huggingface.extract_comment_events("Qwen/Qwen4-35B-A3B", detail_high)
        row_low, _ = huggingface.classify_event(c_low[0], self.qwen_repo, PATTERNS)
        row_high, _ = huggingface.classify_event(c_high[0], self.qwen_repo, PATTERNS)
        self.assertEqual(row_low, row_high)

        # Promotional utm_campaign and airline hotline SEO spam are rejected completely.
        self.assertIsNone(self._classify_single(
            self.qwen_repo, "Cloud Token Plan",
            "I tested Qwen4-35B-A3B for code generation via https://example.com/campaign/ai-landing?utm_content=promo123",
        ))
        self.assertIsNone(self._classify_single(
            self.qwen_repo, "Lufthansa Telefonnummer Deutschland",
            "Kontaktieren Sie unseren Kundenservice Telefonnummer für Umbuchung und Flug stornieren.",
        ))

    def test_every_watchlist_open_model_alias_never_triggers_self_sibling_conflict(self):
        for model_id, repos in huggingface.OFFICIAL_MODEL_REPOS.items():
            repo_info = huggingface.classify_repo(repos[0], bound_model=model_id)
            for alias in WATCH["models"][model_id]:
                res = self._classify_single(
                    repo_info,
                    f"Coding feedback on {alias}",
                    f"I used {alias} in OpenCode for refactoring our Python codebase and all unit tests passed. Great!",
                )
                self.assertIsNotNone(res, f"Alias {alias} for {model_id} returned None")
                row, rec = res
                self.assertEqual(rec["category"], "original_experience", f"Self-conflict on {model_id} alias {alias}: {rec['reasons']}")
                self.assertEqual(row["models"], [model_id])
                self.assertTrue(rec["eligible_for_vote"])

    def test_reply_inherits_thread_quantization_and_derivative_hazards(self):
        # Even if a reply omits 'GGUF' or 'LoRA', replying inside a GGUF or LoRA thread blocks original_experience.
        q_detail = make_discussion_detail(
            "Qwen/Qwen4-35B-A3B", 88, "Running GGUF Q4_K_M on two GPUs",
            [
                make_comment_event(EV_ROOT, "op", "Here are my GGUF Q4_K_M notes."),
                make_comment_event(EV_REPLY_1, "replier",
                                   "I used Qwen4-35B-A3B for Python coding and debugging too, and it kept looping!"),
            ],
        )
        q_comments, _ = huggingface.extract_comment_events("Qwen/Qwen4-35B-A3B", q_detail)
        _, q_reply_rec = huggingface.classify_event(q_comments[1], self.qwen_repo, PATTERNS)
        self.assertEqual(q_reply_rec["variant_kind"], "quantized")
        self.assertFalse(q_reply_rec["eligible_for_vote"])

        d_detail = make_discussion_detail(
            "Qwen/Qwen4-35B-A3B", 89, "My QLoRA fine-tuned checkpoint for coding",
            [
                make_comment_event(EV_ROOT, "op", "Uploaded my QLoRA checkpoint."),
                make_comment_event(EV_REPLY_1, "replier",
                                   "I tested Qwen4-35B-A3B on refactoring our service and it worked great!"),
            ],
        )
        d_comments, _ = huggingface.extract_comment_events("Qwen/Qwen4-35B-A3B", d_detail)
        _, d_reply_rec = huggingface.classify_event(d_comments[1], self.qwen_repo, PATTERNS)
        self.assertEqual(d_reply_rec["variant_kind"], "derivative")
        self.assertFalse(d_reply_rec["eligible_for_vote"])

        # Even when the title omits GGUF, an OP recipe specifying UD-IQ1_S GGUF inside YAML propagates to replies.
        op_body_quant = make_discussion_detail(
            "deepseek-ai/DeepSeek-V4.1-Flash-1214", 46, "Running on DGX Spark 128GB at 15 TPS",
            [
                make_comment_event(EV_ROOT, "op", "```yaml\n# unsloth UD-IQ1_S dynamic GGUF llama.cpp\n```"),
                make_comment_event(EV_REPLY_1, "replier",
                                   "Thanks, works nicely on my one-shot coding prompt in Goose harness!"),
            ],
        )
        op_comments, _ = huggingface.extract_comment_events("deepseek-ai/DeepSeek-V4.1-Flash-1214", op_body_quant)
        _, op_reply_rec = huggingface.classify_event(op_comments[1], self.ds1214_repo, PATTERNS)
        self.assertEqual(op_reply_rec["variant_kind"], "quantized")
        self.assertFalse(op_reply_rec["eligible_for_vote"])

    def test_official_fp8_and_bf16_companion_repos_preserve_original_eligibility(self):
        for repo_id, model_id, expected_prec in [
            ("Qwen/Qwen4-35B-A3B-FP8", "qwen4-35b-a3b", "fp8"),
            ("zai-org/GLM-5.4-BF16", "glm-5-4", "bf16"),
        ]:
            info = huggingface.classify_repo(repo_id, bound_model=model_id)
            self.assertTrue(info["official"])
            self.assertEqual(info["repo_variant"], "original")
            self.assertEqual(info["precision"], expected_prec)
            _, rec = self._classify_single(
                info,
                "Agent refactoring test",
                f"I tested this model in OpenCode on refactoring a Go microservice and it passed all unit tests. Great!",
            )
            self.assertEqual(rec["category"], "original_experience")
            self.assertTrue(rec["eligible_for_vote"])


class HuggingFacePaginationRetryResumeAndAuditTests(unittest.TestCase):
    def test_429_and_5xx_backoff_retry_and_user_agent_header(self):
        repo = "zai-org/GLM-5.4"
        list_url = f"{huggingface.API_BASE}/{repo}/discussions?p=0"
        detail_url = f"{huggingface.API_BASE}/{repo}/discussions/1"
        sleeps = []

        opener = ScriptedOpener({
            list_url: [
                http_error(list_url, 429, retry_after="4"),
                URLError("transient TLS EOF"),
                {"discussions": [make_discussion_summary(repo, 1, "Coding test on GLM-5.4")], "count": 1, "start": 0},
            ],
            detail_url: [
                http_error(detail_url, 503),
                make_discussion_detail(
                    repo, 1, "Coding test on GLM-5.4",
                    [make_comment_event(EV_ROOT, "coder1", "I used GLM-5.4 to refactor our Go service and it worked well!")],
                ),
            ],
        })
        client = huggingface.HubClient(opener=opener, sleep=sleeps.append, min_interval=0.25, base_backoff=1.0)
        repo_info = huggingface.classify_repo(repo, bound_model="glm-5-4")
        rows, records, stats, resume = huggingface.collect_repo(
            client, repo_info, PATTERNS, since="2026-12-01", today="2027-01-01"
        )
        self.assertEqual(stats["status"], "ok")
        self.assertEqual(len(rows), 1)
        self.assertEqual(records[0]["category"], "original_experience")
        self.assertTrue(resume["completed"])
        # Sleeps: 4.0s (Retry-After on 429), 2.0s (attempt 1 URLError), 0.25s (min_interval before detail), 1.0s (503 backoff)
        self.assertEqual(sleeps, [4.0, 2.0, 0.25, 1.0])
        self.assertTrue(all(h.get("user-agent") == huggingface.USER_AGENT for h in opener.headers_seen))

    def test_multi_page_breakpoint_resume_incremental_watermark_and_repo_isolation(self):
        good_repo = "moonshotai/Kimi-K3.1-Pro"
        bad_repo = "zai-org/GLM-5.4"
        bf16_repo = "zai-org/GLM-5.4-BF16"
        fp8_repo = "zai-org/GLM-5.4-FP8"

        p0_url = f"{huggingface.API_BASE}/{good_repo}/discussions?p=0"
        p1_url = f"{huggingface.API_BASE}/{good_repo}/discussions?p=1"
        d2_url = f"{huggingface.API_BASE}/{good_repo}/discussions/2"
        d1_url = f"{huggingface.API_BASE}/{good_repo}/discussions/1"
        bad_url = f"{huggingface.API_BASE}/{bad_repo}/discussions?p=0"

        # Page 0 has 50 items (1 real + 49 PRs) so collector advances to Page 1.
        prs = [make_discussion_summary(good_repo, 100 + i, f"PR {i}", is_pr=True) for i in range(49)]
        p0_payload = {
            "discussions": [make_discussion_summary(good_repo, 2, "Agent coding with Kimi K3.1 Pro", num_comments=1), *prs],
            "count": 51,
            "start": 0,
        }
        p1_payload = {
            "discussions": [make_discussion_summary(good_repo, 1, "Debugging with Kimi K3.1 Pro", num_comments=1)],
            "count": 51,
            "start": 50,
        }
        d2_detail_v1 = make_discussion_detail(
            good_repo, 2, "Agent coding with Kimi K3.1 Pro",
            [make_comment_event(EV_ROOT, "alice", "I used Kimi K3.1 Pro in OpenCode for Python refactoring and it worked well.")],
        )
        d1_detail = make_discussion_detail(
            good_repo, 1, "Debugging with Kimi K3.1 Pro",
            [make_comment_event(EV_REPLY_1, "bob", "I tried Kimi K3.1 Pro on a Rust bug fix and it failed repeatedly.", created_at="2026-12-20T09:00:00.000Z")],
            top_id=EV_REPLY_1,
        )

        # Run 1: good_repo succeeds on page 0 + discussion #2, then fails on page 1; bad_repo fails with 502.
        opener1 = ScriptedOpener({
            p0_url: [p0_payload],
            d2_url: [d2_detail_v1],
            p1_url: [http_error(p1_url, 502), http_error(p1_url, 502)],
            bad_url: [http_error(bad_url, 502), http_error(bad_url, 502)],
            f"{huggingface.API_BASE}/{bf16_repo}/discussions?p=0": [{"discussions": [], "count": 0, "start": 0}],
            f"{huggingface.API_BASE}/{fp8_repo}/discussions?p=0": [{"discussions": [], "count": 0, "start": 0}],
        })
        client1 = huggingface.HubClient(opener=opener1, sleep=lambda _: None, min_interval=0, max_retries=1)
        state1, bundle1, resume1 = huggingface.collect_discussions(
            TODAY, WATCH, CATALOG, client=client1,
            only_models=["kimi-k3-1-pro", "glm-5-4"], max_pages=2,
        )
        self.assertEqual(state1["sources"]["Hugging Face Discussions"]["status"], "partial")
        self.assertEqual(len(state1["rows"]), 1)
        self.assertEqual(resume1["repos"][good_repo]["next_page"], 1)
        self.assertFalse(resume1["repos"][good_repo]["completed"])
        self.assertIn("2", resume1["repos"][good_repo]["discussions"])

        # Run 2 (Resume from breakpoint): resumes directly at page 1 of good_repo without re-fetching d2_url!
        opener2 = ScriptedOpener({
            p1_url: [p1_payload],
            d1_url: [d1_detail],
            bad_url: [{"discussions": [], "count": 0, "start": 0}],
            f"{huggingface.API_BASE}/{bf16_repo}/discussions?p=0": [{"discussions": [], "count": 0, "start": 0}],
            f"{huggingface.API_BASE}/{fp8_repo}/discussions?p=0": [{"discussions": [], "count": 0, "start": 0}],
        })
        client2 = huggingface.HubClient(opener=opener2, sleep=lambda _: None, min_interval=0, max_retries=1)
        state2, bundle2, resume2 = huggingface.collect_discussions(
            TODAY, WATCH, CATALOG, previous=state1, resume=resume1, records_previous=bundle1,
            client=client2, only_models=["kimi-k3-1-pro", "glm-5-4"], max_pages=2,
        )
        self.assertEqual(state2["sources"]["Hugging Face Discussions"]["status"], "ok")
        self.assertEqual(len(state2["rows"]), 2)
        self.assertEqual(state2["added"], 1)
        self.assertTrue(resume2["repos"][good_repo]["completed"])
        self.assertNotIn(d2_url, [u for u, _ in opener2.calls])

        # Run 3 (Idempotent repeat with zero changes): 0 detail calls, 0 added rows!
        opener3 = ScriptedOpener({
            p0_url: [p0_payload],
            p1_url: [p1_payload],
            bad_url: [{"discussions": [], "count": 0, "start": 0}],
            f"{huggingface.API_BASE}/{bf16_repo}/discussions?p=0": [{"discussions": [], "count": 0, "start": 0}],
            f"{huggingface.API_BASE}/{fp8_repo}/discussions?p=0": [{"discussions": [], "count": 0, "start": 0}],
        })
        client3 = huggingface.HubClient(opener=opener3, sleep=lambda _: None, min_interval=0)
        state3, _, resume3 = huggingface.collect_discussions(
            TODAY, WATCH, CATALOG, previous=state2, resume=resume2, records_previous=bundle2,
            client=client3, only_models=["kimi-k3-1-pro", "glm-5-4"], max_pages=2,
        )
        self.assertEqual((state3["added"], state3["rows"]), (0, state2["rows"]))
        self.assertNotIn(d2_url, [u for u, _ in opener3.calls])
        self.assertNotIn(d1_url, [u for u, _ in opener3.calls])

        # Run 4 (Discussion #2 receives 1 new reply + 1 duplicate copy-paste reply): fetches #2 once, adds 1 unique row, counts 1 duplicate!
        p0_updated = dict(
            p0_payload,
            discussions=[make_discussion_summary(good_repo, 2, "Agent coding with Kimi K3.1 Pro", num_comments=3), *prs],
        )
        d2_detail_v2 = make_discussion_detail(
            good_repo, 2, "Agent coding with Kimi K3.1 Pro",
            [
                make_comment_event(EV_ROOT, "alice", "I used Kimi K3.1 Pro in OpenCode for Python refactoring and it worked well."),
                make_comment_event(EV_REPLY_2, "charlie", "I also tested Kimi K3.1 Pro on refactoring our SQL migrations and loved it!",
                                   created_at="2026-12-30T12:00:00.000Z"),
                make_comment_event("6b360a5c9461035655527077", "dave",
                                   "I also tested Kimi K3.1 Pro on refactoring our SQL migrations and loved it!",
                                   created_at="2026-12-30T13:00:00.000Z"),
            ],
        )
        opener4 = ScriptedOpener({
            p0_url: [p0_updated],
            d2_url: [d2_detail_v2],
            p1_url: [p1_payload],
            bad_url: [{"discussions": [], "count": 0, "start": 0}],
            f"{huggingface.API_BASE}/{bf16_repo}/discussions?p=0": [{"discussions": [], "count": 0, "start": 0}],
            f"{huggingface.API_BASE}/{fp8_repo}/discussions?p=0": [{"discussions": [], "count": 0, "start": 0}],
        })
        client4 = huggingface.HubClient(opener=opener4, sleep=lambda _: None, min_interval=0)
        state4, bundle4, _ = huggingface.collect_discussions(
            TODAY, WATCH, CATALOG, previous=state3, resume=resume3, records_previous=bundle2,
            client=client4, only_models=["kimi-k3-1-pro", "glm-5-4"], max_pages=2,
        )
        self.assertEqual(( len(state4["rows"]), state4["added"], state4["duplicates"] ), (3, 1, 1))
        self.assertEqual(bundle4["summary"]["eligible_original_experience"], 3)

    def test_snapshot_audit_contract_privacy_confirm_hf_and_cli_end_to_end(self):
        repo = "Qwen/Qwen4-35B-A3B"
        fp8_repo = "Qwen/Qwen4-35B-A3B-FP8"
        p0_url = f"{huggingface.API_BASE}/{repo}/discussions?p=0"
        d7_url = f"{huggingface.API_BASE}/{repo}/discussions/7"
        fp8_url = f"{huggingface.API_BASE}/{fp8_repo}/discussions?p=0"

        secret_body = "I tested Qwen4-35B-A3B in OpenCode on a private Rust compiler bug fix and it worked great!"
        detail = make_discussion_detail(
            repo, 7, "Rust coding experience",
            [
                make_comment_event(EV_ROOT, "SecretAuthor42", secret_body, created_at="2026-12-29T08:00:00.000Z"),
                make_comment_event(EV_REPLY_1, "ReplyUser99", "I ran Qwen4-35B-A3B GGUF Q4_K_M on llama.cpp and it looped.",
                                   created_at="2026-12-29T09:00:00.000Z"),
            ],
        )

        with tempfile.TemporaryDirectory() as tmp:
            out_dir = Path(tmp) / "hf-out"
            opener = ScriptedOpener({
                p0_url: [{"discussions": [make_discussion_summary(repo, 7, "Rust coding experience", num_comments=2)], "count": 1, "start": 0}],
                d7_url: [detail],
                fp8_url: [{"discussions": [], "count": 0, "start": 0}],
            })
            with patch.object(huggingface, "HubClient", return_value=huggingface.HubClient(
                opener=opener, sleep=lambda _: None, min_interval=0
            )):
                rc = huggingface.main(["--out", str(out_dir), "--model", "qwen4-35b-a3b"])
            self.assertEqual(rc, 0)

            state_bytes = (out_dir / "state.json").read_bytes()
            contract = huggingface.verify_snapshot_contract(state_bytes, latest=date(2099, 1, 1))
            parsed_state = audit.loads(state_bytes)
            self.assertEqual(contract["count"], 2)
            self.assertTrue(audit.is_digest(contract["snapshot_sha256"], 64))

            # Verify privacy: raw usernames and raw comment bodies must never appear in state.json or hf_records.json.
            records_bytes = (out_dir / "hf_records.json").read_bytes()
            for token in ("SecretAuthor42", "ReplyUser99", "private Rust compiler"):
                self.assertNotIn(token, state_bytes.decode("utf8"))
                self.assertNotIn(token, records_bytes.decode("utf8"))

            # Verify SHA-256 content digest prefix equals the 24-hex audit fingerprint.
            bundle = audit.loads(records_bytes)
            exp_rec = next(r for r in bundle["records"] if r["eligible_for_vote"])
            exp_row = next(r for r in parsed_state["rows"] if r["id"] == exp_rec["candidate_id"])
            self.assertEqual(exp_rec["content_sha256"][:24], exp_row["fingerprint"])
            expected_clean = plain("Rust coding experience\n\n" + secret_body)
            self.assertEqual(exp_rec["content_sha256"], hashlib.sha256(expected_clean.casefold().encode()).hexdigest())
            self.assertEqual(exp_row["account"], identity("Hugging Face", "SecretAuthor42"))
            self.assertEqual(exp_row["id"], digest("Hugging Face", exp_row["url"]))

            # Verify audit.checksum compatibility for future triage decision binding.
            review = dict(
                date=exp_row["day"], author="SecretAuthor42", task="Rust bug fix",
                verdict="positive", url=exp_row["url"], summary="本地复核通过",
            )
            audit_record = dict(
                candidate_id=exp_row["id"],
                source=exp_row["source"],
                snapshot_sha256=contract["snapshot_sha256"],
                snapshot_day=parsed_state["day"],
                reviewed_at="2027-01-01T12:00:00Z",
                fingerprint=exp_row["fingerprint"],
                check="not_applicable",
                method="manual",
                decision="positive",
                reason="已直接核对 Hugging Face 官方模型讨论原帖与具体版本",
            )
            audit_record["decision_sha256"] = audit.checksum(audit_record, "qwen4-35b-a3b", review)
            self.assertTrue(audit.is_digest(audit_record["decision_sha256"], 64))

            # Verify confirm_hf states: matched, changed, mismatch, missing.
            def check_with(detail_override):
                op = ScriptedOpener({d7_url: [detail_override]})
                cl = huggingface.HubClient(opener=op, sleep=lambda _: None, min_interval=0)
                return huggingface.confirm_hf(exp_row, client=cl)

            self.assertEqual(check_with(detail), "matched")
            edited = make_discussion_detail(
                repo, 7, "Rust coding experience",
                [make_comment_event(EV_ROOT, "SecretAuthor42", "Edited completely different text.", created_at="2026-12-29T08:00:00.000Z")],
            )
            self.assertEqual(check_with(edited), "changed")
            wrong_user = make_discussion_detail(
                repo, 7, "Rust coding experience",
                [make_comment_event(EV_ROOT, "Impostor", secret_body, created_at="2026-12-29T08:00:00.000Z")],
            )
            self.assertEqual(check_with(wrong_user), "mismatch")
            self.assertEqual(check_with(http_error(d7_url, 404)), "missing")

            # Verify grouping compatibility with reviews.intake.group.
            self.assertEqual(len(group(parsed_state["rows"])), 2)

    def test_permalink_validation_ability_thread_grouping_and_tampered_snapshots(self):
        root_url = "https://huggingface.co/Qwen/Qwen4-35B-A3B/discussions/42"
        reply_url = f"https://huggingface.co/Qwen/Qwen4-35B-A3B/discussions/42#{EV_REPLY_1}"
        self.assertEqual(huggingface.parse_permalink(root_url), ("Qwen/Qwen4-35B-A3B", 42, None))
        self.assertEqual(huggingface.parse_permalink(reply_url), ("Qwen/Qwen4-35B-A3B", 42, EV_REPLY_1))
        # Both root and #event_id reply share the exact same canonical thread key in reviews.ability.thread.
        self.assertEqual(ability.thread({"url": root_url}), ability.thread({"url": reply_url}))

        for bad_url in (
            "http://huggingface.co/Qwen/Qwen4-35B-A3B/discussions/42",
            "https://huggingface.co.evil.org/Qwen/Qwen4-35B-A3B/discussions/42",
            "https://huggingface.co/../etc/passwd/discussions/1",
            "https://huggingface.co/Qwen/Qwen4-35B-A3B/discussions/0",
            "https://huggingface.co/Qwen/Qwen4-35B-A3B/discussions/42#not24hex",
            "https://huggingface.co/Qwen/Qwen4-35B-A3B/pulls/42",
        ):
            with self.subTest(bad_url=bad_url), self.assertRaises(ValueError):
                huggingface.parse_permalink(bad_url)

        valid_row = dict(
            id=digest("Hugging Face", root_url),
            source="Hugging Face",
            url=root_url,
            day="2026-12-30",
            account=identity("Hugging Face", "alice"),
            models=["qwen4-35b-a3b"],
            lane="experience",
            explicit=True,
            fingerprint=digest("sample"),
            first_hand=True,
            service=False,
            sentiment="positive",
            tasks=["coding"],
            tags=[],
        )
        valid_state = dict(
            schema=1,
            day="2027-01-01",
            sources={"Hugging Face Discussions": dict(
                since="2026-12-01", queries=2, scanned=1, matched=1, capped=0, errors=[], status="ok"
            )},
            cursors={"Hugging Face Discussions": "2027-01-01"},
            added=1,
            duplicates=0,
            excluded=0,
            rows=[valid_row],
            checks={},
        )
        huggingface.verify_snapshot_contract(json.dumps(valid_state).encode("utf8"))

        for bad_state in (
            dict(valid_state, schema=2),
            dict(valid_state, unexpected_extra_key=True),
            dict(valid_state, checks={valid_row["id"]: "matched"}),
            dict(valid_state, rows=[valid_row, valid_row]),
            dict(valid_state, rows=[dict(valid_row, variant_kind="original")]),
            dict(valid_state, rows=[dict(valid_row, id=digest("other"))]),
            dict(valid_state, rows=[dict(valid_row, day="2027-01-05")]),
        ):
            with self.subTest(bad_state=bad_state), self.assertRaises(ValueError):
                huggingface.verify_snapshot_contract(json.dumps(bad_state).encode("utf8"))

    def test_feed_connector_adapter_and_list_targets_cli(self):
        repo = "moonshotai/Kimi-K3.1-Pro"
        p0_url = f"{huggingface.API_BASE}/{repo}/discussions?p=0"
        d1_url = f"{huggingface.API_BASE}/{repo}/discussions/1"
        opener = ScriptedOpener({
            p0_url: [{"discussions": [make_discussion_summary(repo, 1, "Coding with Kimi K3.1 Pro")], "count": 1, "start": 0}],
            d1_url: [make_discussion_detail(
                repo, 1, "Coding with Kimi K3.1 Pro",
                [
                    make_comment_event(EV_ROOT, "user_a",
                                       "I used Kimi K3.1 Pro in OpenCode to refactor our TypeScript API and it worked well!"),
                    make_comment_event(EV_REPLY_1, "user_b",
                                       "I ran Kimi K3.1 Pro GGUF Q4_K_M on llama.cpp and it crashed with CUDA OOM."),
                ],
            )],
        })
        client = huggingface.HubClient(opener=opener, sleep=lambda _: None, min_interval=0)
        mini_watch = {"models": {"kimi-k3-1-pro": WATCH["models"]["kimi-k3-1-pro"]}}
        stats = dict(queries=0, capped=0, errors=[])
        yielded = list(huggingface.feed(mini_watch, "2026-01-01", stats, compile_names(mini_watch), client=client))
        self.assertEqual(len(yielded), 1)
        self.assertEqual(yielded[0]["url"], f"https://huggingface.co/{repo}/discussions/1")
        self.assertEqual(stats["queries"], 2)

        buf = io.StringIO()
        with patch("sys.stdout", buf):
            rc = huggingface.main(["--list-targets", "--model", "glm-5-4"])
        self.assertEqual(rc, 0)
        listed = json.loads(buf.getvalue())
        self.assertEqual([t["model_id"] for t in listed["targets"]], ["glm-5-4"])


if __name__ == "__main__":
    unittest.main()
