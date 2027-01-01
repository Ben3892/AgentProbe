"""Bounded, read-only Hugging Face Hub Discussions collector and variant disambiguator."""
import argparse
from collections import Counter
from datetime import date, datetime, timedelta, timezone
from http.client import HTTPException
import hashlib
import html
import json
from pathlib import Path
import re
import ssl
import time
from urllib.error import HTTPError, URLError
from urllib.parse import urlencode, urlsplit
from urllib.request import Request, build_opener

from . import ability, audit
from .build import md, prepare
from .intake import TAGS, TASKS, classify, compile_names, digest, group, identity, mentions, plain
from .sources import NoRedirect

ROOT = Path(__file__).resolve().parent
SOURCE = "Hugging Face"
API_BASE = "https://huggingface.co/api/models"
WEB_BASE = "https://huggingface.co"
USER_AGENT = "AgentProbe-reviews/1.0 (+https://github.com/Ben3892/AgentProbe)"

REPO_ID_RE = re.compile(r"^[A-Za-z0-9_-]+/[A-Za-z0-9][A-Za-z0-9_.-]*$")
EVENT_ID_RE = re.compile(r"^[0-9a-f]{24}$")
PERMALINK_RE = re.compile(
    r"^https://huggingface\.co/([A-Za-z0-9_-]+/[A-Za-z0-9][A-Za-z0-9_.-]*)/discussions/([1-9]\d*)(?:#([0-9a-f]{24}))?$"
)

# Verified upstream model organizations on Hugging Face Hub.
OFFICIAL_ORGS = {
    "deepseek-ai": "deepseek-ai",
    "qwen": "Qwen",
    "zai-org": "zai-org",
    "thudm": "THUDM",
    "moonshotai": "moonshotai",
    "minimaxai": "MiniMaxAI",
    "stepfun-ai": "stepfun-ai",
    "meta-llama": "meta-llama",
    "mistralai": "mistralai",
    "xai-org": "xai-org",
    "google": "google",
    "microsoft": "microsoft",
    "allenai": "allenai",
    "coherelabs": "CohereLabs",
    "01-ai": "01-ai",
    "baichuan-inc": "baichuan-inc",
    "internlm": "internlm",
    "opengvlab": "OpenGVLab",
    "nvidia": "nvidia",
}

COMMUNITY_QUANT_ORGS = frozenset({
    "bartowski",
    "unsloth",
    "thebloke",
    "mlx-community",
    "quanttrio",
    "redhatai",
    "neuralmagic",
    "maziyarpanahi",
    "lmstudio-community",
    "turboderp",
    "lonestriker",
    "matatonic",
    "mradermacher",
    "second-state",
    "ggml-org",
})

# Exact version-pinned official upstream Hub repositories for watchlist open-weights models.
# Unpinned multi-version repos (e.g. deepseek-ai/DeepSeek-V4.1-Flash) and Flash/Preview siblings
# (e.g. zai-org/GLM-5.3-Flash, stepfun-ai/Step-5-Preview) are intentionally excluded.
OFFICIAL_MODEL_REPOS = {
    "deepseek-v4-1-flash-1017": (
        "deepseek-ai/DeepSeek-V4.1-Flash-1017",
    ),
    "deepseek-v4-1-flash-1214": (
        "deepseek-ai/DeepSeek-V4.1-Flash-1214",
    ),
    "glm-5-3": (
        "zai-org/GLM-5.3",
        "zai-org/GLM-5.3-BF16",
    ),
    "glm-5-4": (
        "zai-org/GLM-5.4",
        "zai-org/GLM-5.4-BF16",
        "zai-org/GLM-5.4-FP8",
    ),
    "kimi-k3-1-pro": (
        "moonshotai/Kimi-K3.1-Pro",
    ),
    "qwen3-8-27b": (
        "Qwen/Qwen3.8-27B",
        "Qwen/Qwen3.8-27B-FP8",
    ),
    "qwen4-35b-a3b": (
        "Qwen/Qwen4-35B-A3B",
        "Qwen/Qwen4-35B-A3B-FP8",
    ),
}

# Open-vendor models in watchlist.json without official exact-version Hub weights yet.
UNMAPPED_WATCHLIST_NOTES = {
    "kimi-k3-2-flash": "moonshotai 尚未在 Hugging Face 发布 Kimi-K3.2-Flash 官方权重仓库",
    "minimax-m4": "MiniMaxAI 尚未在 Hugging Face 发布 MiniMax-M4 官方权重仓库",
    "step-5": "stepfun-ai 仅发布 Step-5-Preview 预览版仓库，按版本规则不与正式版 Step-5 混同",
}

REPO_QUANT_RE = re.compile(
    r"(?i)(?:^|[-_.])(gguf|ggml|awq|gptq|exl2|exl3|hqq|aqlm|autoround|"
    r"bnb[-_.]?[48]bit|mlx[-_.]?[23468]bit|int[48]|nvfp4|mxfp4|fp4|nf4|w4a16|"
    r"iq[1-4](?:_[A-Za-z]+)?|q[2-8]_[01k](?:_[sml])?)(?:$|[-_.])"
)
REPO_DERIVATIVE_RE = re.compile(
    r"(?i)(?:^|[-_.])(lora|qlora|peft|sft|dpo|orpo|grpo|rlhf|merge|merged|franken|"
    r"abliterated|uncensored|heretic|ortho|distill|distilled|finetune|fine[-_.]?tuned)(?:$|[-_.])"
)

QUANTIZED_RULES = (
    ("gguf", re.compile(r"(?i)\b(?:gguf|ggml)s?\b")),
    ("k_or_i_quant", re.compile(
        r"(?i)\b(?:q[2-8]_[01k](?:_[A-Za-z]+)?|iq[1-4](?:_(?:xxs|xs|s|m|nl))?|"
        r"q[2-8]\s*\((?:balanced|fast|quality)\))\b"
    )),
    ("awq_gptq_exl", re.compile(r"(?i)\b(?:awq|gptq|exl2|exl3|hqq|aqlm|autoround|quip#?)\b")),
    ("bnb_or_mlx_bit", re.compile(r"(?i)\b(?:bnb[-_ ]?[48][-_ ]?bit|bitsandbytes|load_in_[48]bit|mlx[-_ ]?[23468][-_ ]?bit)\b")),
    ("low_bit_format", re.compile(
        r"(?i)\b(?:nvfp4|mxfp4|nf4|int4|int8|w4a16|w4a8|w8a8|[1-8](?:\.\d+)?\s*bpw|"
        r"[23468][-_ ]?bits?\s*(?:quant\w*|port|weights?|version|model)?|"
        r"(?:running|ran|tested|using|serve[ds]?|serving)\s+(?:at|in)\s+[23468][-_ ]?bits?|"
        r"\([23468][-_ ]?bits?\))\b"
    )),
    ("quant_community", re.compile(
        r"(?i)\b(?:bartowski|thebloke|mlx-community|quanttrio|litert-community|imatrix|k-quants?|"
        r"unsloth[-_ ]*(?:dynamic|gguf|quant\w*|ud-)|dynamic\s+quant\w*|fp8\s+quant\w*|"
        r"quantiz(?:ed|ation|er|ers)|quantis(?:ed|ation)|this\s+quant)\b|\.litertl?m\b|"
        r"量化(?:版|模型|精度|失真|退化|权重|格式)|低比特"
    )),
)

DERIVATIVE_RULES = (
    ("lora_finetune", re.compile(
        r"(?i)\b(?:qlora|lora|peft|adapter\s+weights?|fine[-_ ]?tun(?:e|ed|ing)|finetun(?:e|ed|ing)|"
        r"sft\s+(?:model|checkpoint|version|weights?|run)|dpo[-_ ]?(?:tuned|model)|"
        r"grpo\s+train\w*|rlhf\s+checkpoint|ms-swift|llamafactory|axolotl)\b|"
        r"微调(?:版|后|模型|权重|训练)"
    )),
    ("model_merge", re.compile(
        r"(?i)\b(?:mergekit|model\s+merge|merged\s+(?:model|weights?|checkpoint|with)|"
        r"frankenmerge|slerp|ties[-_ ]merge|dare[-_ ]ties|passthru\s+merge)\b|"
        r"合并(?:模型|权重|版本)"
    )),
    ("distill", re.compile(
        r"(?i)\b(?:distill(?:ed|ation|ates?|ing)|distiliated)\b|蒸馏(?:版|模型|权重)"
    )),
    ("abliterated_uncensored", re.compile(
        r"(?i)\b(?:abliterat(?:ed|ion|ing)|uncensored|de[-_ ]?censored|heretic|"
        r"ortho(?:gonalized)?|refusal[-_ ]?(?:removed|ablated))\b|"
        r"去审查|破限(?:版|模型)"
    )),
)

DEPLOYMENT_HARD_RULES = (
    ("startup_or_runtime_error", re.compile(
        r"(?i)\b(?:traceback\s*\(most recent call last\)|keyerror|valueerror|attributeerror|"
        r"importerror|modulenotfounderror|runtimeerror|notimplementederror|"
        r"segmentation\s+fault|segfault|cuda\s+error|cudnn\s+error|nccl\s+error|"
        r"torch\.cuda\.outofmemoryerror|cuda\s+out\s+of\s+memory|"
        r"fails?\s+to\s+(?:load|start|launch|initialize|compile|import)|"
        r"cannot\s+(?:load|import|initialize)|error\s+(?:loading|starting|launching|running))\b|"
        r"启动报错|加载报错|加载失败|无法启动|无法加载|显存溢出|爆显存"
    )),
    ("template_or_config_missing", re.compile(
        r"(?i)\b(?:tokenizer_config\.json|tokenizer\.json|chat_template(?:\.jinja)?|"
        r"generation_config\.json|preprocessor_config\.json|modeling_[a-z0-9_]+\.py|"
        r"config\.json|auto_map|trust_remote_code|rope_scaling|architectures?\s+not\s+supported|"
        r"wrong\s+pipeline\s+tag|pipeline_tag|misleading\s+[\"']?text-generation[\"']?\s+tag|"
        r"enable_thinking\s*=\s*false)\b|"
        r"模板缺失|分词器配置|配置文件缺失"
    )),
    ("oom_or_memory_sizing", re.compile(
        r"(?i)\b(?:out\s+of\s+memory|\boom\b|(?:vram|memory|ram)\s+sizing|"
        r"from\s+this\s+repo'?s\s+file\s+sizes|how\s+much\s+(?:vram|ram|memory)|"
        r"minimum\s+(?:vram|gpu\s+memory))\b|"
        r"显存(?:不足|占用|估算|需求)|需要多少显存"
    )),
    ("weights_download_or_request", re.compile(
        r"(?i)\b(?:corrupt(?:ed)?\s+(?:weights?|safetensors|shard|download)|"
        r"safetensors\s+(?:error|header|corrupt\w*)|lfs\s+(?:error|quota|pointer)|"
        r"sha256\s+mismatch|repo\s+is\s+404|is\s+it\s+going\s+to\s+be\s+published|"
        r"please\s+(?:upload|release|publish|provide|add)\s+.*?(?:weights?|fp8|bf16|safetensors|gguf|mlx))\b|"
        r"权重(?:损坏|下载失败|缺失)|求上传|什么时候开源权重"
    )),
    ("engine_or_throughput_artifact", re.compile(
        r"(?i)\b(?:speculative\s+decoding|n-gram\s+speculation|greedy\s+decoding|"
        r"draft\s+models?\s+targeting|litert-lm|model\s+artifacts?\s+and\s+one\s+command|"
        r"converted\s+this\s+[\w .-]{0,40}?checkpoint|single-file\s+artifact|"
        r"from-scratch\s+[\w+/ .-]{0,30}?engine\s+for\s+[\w -]{0,30}?inference|"
        r"general\s+serving\s+engines?)\b"
    )),
)

DEPLOYMENT_SERVING_RE = re.compile(
    r"(?i)\b(?:vllm|sglang|transformers|llama\.cpp|llama-server|ollama|lm\s*studio|"
    r"mlx[-_ ]?lm|tensorrt[-_ ]?llm|trt[-_ ]?llm|ktransformers|exllamav2|aphrodite|"
    r"safetensors|tensor\s+parallel(?:ism)?|tp\d+|pp\d+|prefill|decode|"
    r"\d+(?:\.\d+)?\s*(?:tok(?:ens)?/s(?:ec)?|t/s)|deployment\s+guide|production\s+recipe|"
    r"local[-_ ]serving\s+report|serving\s+engine|metal\s+engine)\b|"
    r"本地部署|推理框架|吞吐量|生成速度"
)

OUTPUT_QUALITY_RE = re.compile(
    r"(?i)\b(?:cod(?:ed|ing)|implement(?:ed|ing)|refactor(?:ed|ing)|debugg?(?:ed|ing)|solv(?:ed|ing)|"
    r"bug[-_ ]?fix\w*|built\s+(?:a|an|my|our|the)\b|fixed\s+(?:a|an|my|the|our)\b|"
    r"wrote\s+(?:a|an|the|working|clean|broken|self-contained)\b|"
    r"one[-_ ]prompt|one[-_ ]shot\s+prompt|browser\s+game|html\s+game|"
    r"code\s+(?:review|generation|quality|edits?)|unit\s+tests?|test\s+suite|"
    r"tool[-_ ]?calls?|tool[-_ ]?calling|function[-_ ]?calls?|agentic\s+workflows?|"
    r"instruction[-_ ]following|persona[-_ ]level|hallucinat\w*|concedes\s+even\s+when|"
    r"destruct\w+\s+tool[-_ ]?call|loop(?:ing|s|ed)\b|over[-_ ]?refusal|safety\s+maxxed|"
    r"tested\s+(?:it|this\s+model)\s+(?:on|for|with|in)|"
    r"in\s+(?:opencode|claude\s+code|codex|aider|cline|cursor|roo\s*code|kilo\s*code))\b|"
    r"代码(?:质量|生成|重构|审查|推理|修复)|工具调用|指令遵循|跨模块|回归分析|多轮(?:对话|修改|代理|开发)|"
    r"写(?:了|出|代码|前端|后端|游戏|脚本)|修(?:好了|复了|bug)|实测|亲测|用下来|幻觉|死循环|打转|偷懒|漏改"
)

HF_FIRST_HAND_RE = re.compile(
    r"真实项目开发经历|实际遇到的情况|在使用\s*[^\n]{1,40}?(?:开发|测试|重构|调试)|我的项目|我们项目|在项目中实测"
)

PROMO_SPAM_RE = re.compile(
    r"(?i)(?:referral\s+code|affiliate\s+link|utm_(?:source|medium|campaign|content)=|"
    r"/campaign/ai-landing|邀请码|返利链接|加群领)"
)

BENCHMARK_PROMO_RE = re.compile(
    r"(?i)\b(?:benchsaas|swe-bench|mini-swe|deepswe|livecodebench|xdev-bench|mmlu|gpqa|aime\s+202\d|"
    r"solves\s+\d+(?:\.\d+)?%\s+of\s+problems\s+at\s+pass@\d+|"
    r"eval\s+results?:|evaluation\s+request\s+for|leaderboard|#\d+\s+overall|"
    r"preserved\s+in\s+the\s+openface\s+archive)\b"
)

SEO_SPAM_RE = re.compile(
    r"(?i)\b(?:telefoonnummer|telefonnummer|tel[eé]fono|kundenservice|klantenservice|"
    r"flug\s+stornieren|lufthansa|transavia|brussels\s+airlines|austrian\s+airlines|"
    r"avianca|volaris|tui\s+fly|swiss\s+air|umbuchung)\b"
)

EXTERNAL_COMPARISON_RE = re.compile(
    r"(?i)\b(?:opus[ .-]*5\.\d+|claude[ .-]*(?:opus|sonnet|haiku|\d)|sonnet[ .-]*\d*(?:\.\d+)?|"
    r"fable|carbon|hydrogen|glimmer|muse[ ._-]*ember|gpt[ .-]*[456](?:\.\d+)?|"
    r"o[134][-_ ](?:mini|pro|preview)|gemini[ .-]*[234](?:\.\d+)?|grok[ .-]*[234](?:\.\d+)?|"
    r"llama[ .-]*[34](?:\.\d+)?|mistral[ .-]*large|devstral)\b"
)

# Model-specific sibling/generation/size conflict rules to prevent cross-version misattribution.
SIBLING_CONFLICT_PATTERNS = {
    "glm-5-4": re.compile(
        r"(?i)\b(?:glm[ ._-]*(?:4(?:\.\d+)?|5\.[012356789]\d*|5(?![ ._-]*\d|\.\d)|5\.4[ ._-]*(?:flash|preview|\d+b))|"
        r"(?:out\s*performs?|vs\.?|versus|compared\s+(?:to|with)|better\s+than|worse\s+than)\s*(?:glm[ ._-]*)?5\.3|"
        r"5\.4\s+does\s+not\s+out\s*perform\s+5\.3|"
        r"(?:30b|32b|60b|70b|9b)\s+(?:model|version|glm|variant)|with\s+[0-9]+b\s+parameters)\b"
    ),
    "glm-5-3": re.compile(
        r"(?i)\b(?:glm[ ._-]*(?:4(?:\.\d+)?|5\.[012456789]\d*|5(?![ ._-]*\d|\.\d)|5\.3[ ._-]*(?:flash|preview|\d+b))|"
        r"(?:vs\.?|versus|compared\s+(?:to|with))\s*(?:glm[ ._-]*)?5\.[24])\b"
    ),
    "deepseek-v4-1-flash-1214": re.compile(
        r"(?i)\b(?:deepseek[ ._-]*v4(?:\.1)?[ ._-]*(?:pro|flash[ ._-]*(?:1017|0731|0813|base|dspark|vision))|"
        r"deepseek[ ._-]*(?:v3|r1|r2)|dspark|all\s+v4\.1\s+flash|1017)\b"
    ),
    "deepseek-v4-1-flash-1017": re.compile(
        r"(?i)\b(?:deepseek[ ._-]*v4(?:\.1)?[ ._-]*(?:pro|flash[ ._-]*(?:1214|0731|0813|base|dspark|vision))|"
        r"deepseek[ ._-]*(?:v3|r1|r2)|dspark|all\s+v4\.1\s+flash|1214)\b"
    ),
    "qwen4-35b-a3b": re.compile(
        r"(?i)\b(?:qwen[ ._-]*(?:2\.5|3(?:\.\d+)?|vl|omni|audio)|"
        r"qwen[ ._-]*4[ ._-]*(?!35b[ ._-]*a3b)(?:\d+(?:\.\d+)?[bt]|flash|max|plus|coder|vl|omni))\b"
    ),
    "qwen3-8-27b": re.compile(
        r"(?i)\b(?:qwen[ ._-]*(?:2\.5|3(?!\.8)(?:[ ._-]*(?:vl|omni|audio|\d+(?:\.\d+)?b))|3\.[0-79]|4(?:\.\d+)?|omni|vl)|"
        r"qwen[ ._-]*3\.8[ ._-]*(?!27b)(?:\d+(?:\.\d+)?[bt]|flash|max|plus|coder|vl|omni))\b"
    ),
    "kimi-k3-1-pro": re.compile(
        r"(?i)\b(?:kimi[ ._-]*(?:k1\.5|k2(?:\.\d+)?|k3\.2|k3[ ._-]*flash|linear|vl|dev|audio)|"
        r"k3\.2\s*flash|qwen[ ._-]*\d|deepseek[ ._-]*v\d|glm[ ._-]*\d)\b"
    ),
}

CONTEXTUAL_TARGET_PATTERNS = {
    "glm-5-4": re.compile(r"(?i)\b(?:glm[ ._-]*5\.4|this\s+(?:model|checkpoint|release))\b|本模型|这(?:个|款)模型"),
    "glm-5-3": re.compile(r"(?i)\b(?:glm[ ._-]*5\.3|this\s+(?:model|checkpoint|release))\b|本模型|这(?:个|款)模型"),
    "deepseek-v4-1-flash-1214": re.compile(
        r"(?i)\b(?:1214|v4\.1[ ._-]*flash|deepseek|this\s+(?:model|checkpoint|release))\b|本模型|这(?:个|款)模型"
    ),
    "deepseek-v4-1-flash-1017": re.compile(
        r"(?i)\b(?:1017|v4\.1[ ._-]*flash|deepseek|this\s+(?:model|checkpoint|release))\b|本模型|这(?:个|款)模型"
    ),
    "qwen4-35b-a3b": re.compile(
        r"(?i)\b(?:qwen[ ._-]*4|35b[ ._-]*a3b|this\s+(?:model|checkpoint|release))\b|本模型|这(?:个|款)模型"
    ),
    "qwen3-8-27b": re.compile(
        r"(?i)\b(?:qwen[ ._-]*3\.8|27b|this\s+(?:model|checkpoint|release))\b|本模型|这(?:个|款)模型"
    ),
    "kimi-k3-1-pro": re.compile(
        r"(?i)\b(?:kimi|k3\.1|3\.1[ ._-]*pro|this\s+(?:model|checkpoint|release))\b|本模型|这(?:个|款)模型"
    ),
}


def read_json(path: Path):
    return audit.loads(path.read_bytes())


def save_json(path: Path, obj):
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(obj, ensure_ascii=False, indent=2, allow_nan=False) + "\n", encoding="utf8")


def content_sha256(cleaned_body: str) -> str:
    return hashlib.sha256(cleaned_body.casefold().encode("utf8")).hexdigest()


def unquoted_raw(body: str) -> str:
    """Keep code fences and inline code tokens for technical/quant/error detection, but drop user quotes."""
    text = re.sub(r"(?is)<blockquote\b[^>]*>.*?</blockquote>", " ", body or "")
    text = html.unescape(re.sub(r"<[^>]*>", " ", text))
    text = re.sub(r"(?m)^\s*>.*$", " ", text)
    return " ".join(text.split())[:32000]


def parse_permalink(url: str):
    if not isinstance(url, str) or not url.isascii():
        raise ValueError(f"Invalid Hugging Face permalink: {url!r}")
    match = PERMALINK_RE.fullmatch(url)
    if not match:
        raise ValueError(f"Invalid Hugging Face permalink: {url!r}")
    return match.group(1), int(match.group(2)), match.group(3)


def classify_repo(repo_id: str, *, bound_model=None, official_override=None):
    """Classify a Hugging Face repository as official original, quantized, or derivative."""
    if not isinstance(repo_id, str) or not REPO_ID_RE.fullmatch(repo_id):
        raise ValueError(f"Invalid Hugging Face repository ID: {repo_id!r}")
    org, name = repo_id.split("/", 1)
    org_key = org.casefold()
    is_official_org = org_key in OFFICIAL_ORGS
    is_quant_org = org_key in COMMUNITY_QUANT_ORGS
    quant_match = REPO_QUANT_RE.search(name)
    deriv_match = REPO_DERIVATIVE_RE.search(name)

    whitelisted_models = [
        model_id for model_id, repos in OFFICIAL_MODEL_REPOS.items()
        if any(r.casefold() == repo_id.casefold() for r in repos)
    ]
    resolved_model = bound_model or (whitelisted_models[0] if len(whitelisted_models) == 1 else None)

    if official_override is not None:
        official = bool(official_override)
    else:
        official = bool(is_official_org and not is_quant_org and not quant_match and not deriv_match)

    if is_quant_org or quant_match:
        repo_variant = "quantized"
        official = False
    elif not official or deriv_match:
        repo_variant = "derivative"
        official = False
    else:
        repo_variant = "original"

    precision = "fp8" if re.search(r"(?i)(?:^|[-_.])fp8(?:$|[-_.])", name) else (
        "bf16" if re.search(r"(?i)(?:^|[-_.])bf16(?:$|[-_.])", name) else "native"
    )
    return dict(
        repo_id=repo_id,
        org=org,
        name=name,
        official=official,
        repo_variant=repo_variant,
        precision=precision,
        bound_model=resolved_model,
    )


def discover_targets(watch, catalog_data, *, max_votes=ability.GOAL, extra_repos=None,
                     only_models=None, allow_unofficial=False):
    """Identify under-covered open-weights watchlist versions and map official Hub repositories."""
    prepared = catalog_data if ("goal" in catalog_data and "minVotes" in catalog_data) else prepare(catalog_data)
    watch_ids = set(watch["models"])
    catalog_by_id = {m["id"]: m for m in prepared["models"]}
    if watch_ids != set(catalog_by_id):
        raise ValueError("Update watchlist.json and catalog.json together")

    selected_filter = set(only_models) if only_models else None
    if selected_filter and (selected_filter - watch_ids):
        unknown = ", ".join(sorted(selected_filter - watch_ids))
        raise ValueError(f"Unknown watchlist model ID(s): {unknown}")

    extra_map = {}
    for model_id, repos in (extra_repos or {}).items():
        if model_id not in watch_ids:
            raise ValueError(f"Unknown watchlist model ID in repo mapping: {model_id}")
        extra_map[model_id] = list(repos)

    targets = []
    unmapped = []
    for model_id in watch["models"]:
        if selected_filter and model_id not in selected_filter:
            continue
        model = catalog_by_id[model_id]
        votes = model["all"]["n"]
        repo_candidates = []
        if model.get("weights"):
            repo_candidates.append(model["weights"])
        for repo_id in OFFICIAL_MODEL_REPOS.get(model_id, ()):
            if repo_id.casefold() not in {r.casefold() for r in repo_candidates}:
                repo_candidates.append(repo_id)
        for repo_id in extra_map.get(model_id, ()):
            if repo_id.casefold() not in {r.casefold() for r in repo_candidates}:
                repo_candidates.append(repo_id)

        if not repo_candidates:
            if model_id in UNMAPPED_WATCHLIST_NOTES:
                unmapped.append(dict(
                    model_id=model_id,
                    name=model["name"],
                    votes=votes,
                    deficit=max(0, max_votes - votes),
                    note=UNMAPPED_WATCHLIST_NOTES[model_id],
                ))
            continue

        if votes >= max_votes and model_id not in extra_map and not selected_filter:
            continue

        repos = []
        for repo_id in repo_candidates:
            info = classify_repo(repo_id, bound_model=model_id)
            if not info["official"] and not allow_unofficial:
                raise ValueError(
                    f"Refusing non-official or variant repository {repo_id!r} for {model_id} "
                    f"(detected {info['repo_variant']})"
                )
            repos.append(info)

        targets.append(dict(
            model_id=model_id,
            name=model["name"],
            votes=votes,
            reviews_total=len(model["reviews"]),
            deficit=max(0, max_votes - votes),
            ability_level=model["ability"]["level"],
            ability_count=model["ability"]["count"],
            weights=model.get("weights"),
            repos=repos,
        ))

    targets.sort(key=lambda item: (item["votes"], item["model_id"]))
    return dict(targets=targets, unmapped=unmapped, goal=max_votes)


class HubClient:
    """Polite, read-only Hugging Face Hub Discussions REST client with 429/5xx backoff."""

    def __init__(self, *, opener=None, sleep=time.sleep, min_interval=0.5,
                 timeout=15, max_retries=3, base_backoff=1.5, user_agent=USER_AGENT):
        self.opener = opener if opener is not None else build_opener(NoRedirect)
        self.sleep = sleep
        self.min_interval = max(0.0, float(min_interval))
        self.timeout = timeout
        self.max_retries = max(0, int(max_retries))
        self.base_backoff = max(0.1, float(base_backoff))
        self.user_agent = user_agent
        self._requests_made = 0

    def get_json(self, url: str, params=None):
        if params:
            url = f"{url}?{urlencode(params)}"
        if self._requests_made > 0 and self.min_interval > 0:
            self.sleep(self.min_interval)
        self._requests_made += 1

        req = Request(url, headers={
            "User-Agent": self.user_agent,
            "Accept": "application/json",
        })
        for attempt in range(self.max_retries + 1):
            try:
                with self.opener.open(req, timeout=self.timeout) as resp:
                    payload = resp.read(8_000_000)
                return audit.loads(payload)
            except HTTPError as exc:
                retryable = exc.code in (429, 500, 502, 503, 504)
                retry_after = exc.headers.get("Retry-After") if exc.headers else None
                if not retryable or attempt >= self.max_retries:
                    exc.close()
                    raise
                exc.close()
                wait = self.base_backoff * (2 ** attempt)
                if retry_after is not None:
                    try:
                        wait = max(wait, min(float(retry_after), 60.0))
                    except ValueError:
                        pass
                self.sleep(wait)
            except (URLError, TimeoutError, ssl.SSLError, HTTPException):
                if attempt >= self.max_retries:
                    raise
                self.sleep(self.base_backoff * (2 ** attempt))

    def discussions_page(self, repo_id: str, page: int = 0):
        if not REPO_ID_RE.fullmatch(repo_id):
            raise ValueError(f"Invalid repo_id: {repo_id!r}")
        if type(page) is not int or page < 0:
            raise ValueError(f"Invalid page index: {page!r}")
        data = self.get_json(f"{API_BASE}/{repo_id}/discussions", params={"p": page})
        if not isinstance(data, dict) or not isinstance(data.get("discussions"), list):
            raise ValueError("Invalid Hugging Face discussions page payload")
        return data

    def discussion_detail(self, repo_id: str, num: int):
        if not REPO_ID_RE.fullmatch(repo_id):
            raise ValueError(f"Invalid repo_id: {repo_id!r}")
        if type(num) is not int or num < 1:
            raise ValueError(f"Invalid discussion number: {num!r}")
        data = self.get_json(f"{API_BASE}/{repo_id}/discussions/{num}")
        if not isinstance(data, dict) or not isinstance(data.get("events"), list):
            raise ValueError("Invalid Hugging Face discussion detail payload")
        return data


def extract_comment_events(repo_id: str, detail: dict):
    """Extract comment events from a discussion detail payload, ignoring status/title/commit events."""
    if not REPO_ID_RE.fullmatch(repo_id):
        raise ValueError(f"Invalid repo_id: {repo_id!r}")
    num = detail.get("num")
    if type(num) is not int or num < 1:
        raise ValueError("Invalid discussion number")
    if detail.get("isPullRequest") or detail.get("isReport"):
        return [], 0

    title = (detail.get("title") or "").strip()
    top_id = detail.get("_id")
    discussion_url = f"{WEB_BASE}/{repo_id}/discussions/{num}"
    comments = []
    ignored_events = 0
    seen_first_comment = False
    root_raw_context = ""

    for event in detail.get("events", []):
        if not isinstance(event, dict) or event.get("type") != "comment":
            ignored_events += 1
            continue
        data = event.get("data") or {}
        if data.get("hidden") or data.get("isReport"):
            ignored_events += 1
            continue

        event_id = str(event.get("id") or "")
        if not EVENT_ID_RE.fullmatch(event_id):
            ignored_events += 1
            continue

        is_root = (not seen_first_comment) and (top_id in (None, "", event_id))
        seen_first_comment = True

        author_obj = event.get("author") or {}
        author_name = (author_obj.get("name") or author_obj.get("username") or "").strip()
        is_bot = bool(
            author_obj.get("type") == "bot"
            or author_obj.get("isBot")
            or author_name.lower().endswith("[bot]")
        )

        created_at = str(event.get("createdAt") or detail.get("createdAt") or "")
        if len(created_at) < 10:
            ignored_events += 1
            continue
        event_day = created_at[:10]
        audit.day(event_day)

        latest = data.get("latest") if isinstance(data.get("latest"), dict) else {}
        raw_text = latest.get("raw") if isinstance(latest.get("raw"), str) else (
            data.get("raw") if isinstance(data.get("raw"), str) else ""
        )
        if is_root:
            root_raw_context = raw_text
        # For the opening post, the author wrote both title and opening body.
        if is_root and title and not raw_text.lstrip().startswith(title):
            canonical_raw = f"{title}\n\n{raw_text}".strip() if raw_text.strip() else title
        else:
            canonical_raw = raw_text

        url = discussion_url if is_root else f"{discussion_url}#{event_id}"
        event_url = f"{discussion_url}#{event_id}"
        comments.append(dict(
            repo_id=repo_id,
            discussion_num=num,
            event_id=event_id,
            is_root=is_root,
            url=url,
            discussion_url=discussion_url,
            event_url=event_url,
            title=title,
            root_context="" if is_root else root_raw_context,
            raw_comment=raw_text,
            body=canonical_raw,
            author=author_name,
            bot=is_bot,
            created_at=created_at,
            day=event_day,
        ))
    return comments, ignored_events


def _match_rules(rules, *texts):
    joined = "\n".join(t for t in texts if t)
    return [label for label, pattern in rules if pattern.search(joined)]


def classify_event(item: dict, repo_info: dict, patterns: dict):
    """Classify a single Hugging Face comment event with explicit variant/deployment/version disambiguation."""
    author = (item.get("author") or "").strip()
    cleaned = plain(item.get("body") or "")
    cleaned_title = plain(item.get("title") or "")
    tech_body = unquoted_raw(item.get("body") or "")
    tech_title = unquoted_raw(item.get("title") or "")

    raw_combined = f"{item.get('title') or ''}\n{item.get('body') or ''}"
    if (not author or item.get("bot") or len(cleaned) < 12
            or re.match(r"(?i)^(potential duplicates detected|/duplicate|\+1\b)", cleaned)
            or PROMO_SPAM_RE.search(raw_combined)
            or (SEO_SPAM_RE.search(f"{cleaned_title} {cleaned}")
                and not OUTPUT_QUALITY_RE.search(cleaned)
                and not DEPLOYMENT_SERVING_RE.search(tech_body))):
        return None

    explicit_mentions = mentions(cleaned, patterns)
    title_mentions = mentions(cleaned_title, patterns)
    bound_model = repo_info.get("bound_model")

    # Determine candidate model attributions and check every version-conflict vector.
    combined_plain = f"{cleaned_title}\n{cleaned}".strip()
    external_cmp = bool(EXTERNAL_COMPARISON_RE.search(combined_plain))
    target_for_sibling = (
        bound_model if bound_model else (explicit_mentions[0] if len(explicit_mentions) == 1 else None)
    )
    sibling_re = SIBLING_CONFLICT_PATTERNS.get(target_for_sibling or "")
    sibling_cmp = bool(sibling_re and sibling_re.search(combined_plain))

    reasons = []
    if bound_model:
        mentioned_set = set(explicit_mentions) | set(title_mentions)
        conflicting_watchlist = mentioned_set - {bound_model}
        if conflicting_watchlist:
            models = sorted(mentioned_set | {bound_model})
            version_confirmed = False
            version_basis = "conflicting_watchlist_mentions"
            reasons.append("watchlist_version_conflict")
        elif external_cmp or sibling_cmp:
            models = [bound_model]
            version_confirmed = False
            version_basis = "cross_model_or_sibling_comparison"
            reasons.append("external_comparison" if external_cmp else "sibling_version_conflict")
        elif explicit_mentions == [bound_model]:
            models = [bound_model]
            version_confirmed = True
            version_basis = "repo_and_explicit_alias"
        else:
            ctx_re = CONTEXTUAL_TARGET_PATTERNS.get(bound_model)
            has_target_cue = bool(
                (ctx_re and ctx_re.search(combined_plain))
                or title_mentions == [bound_model]
                or (item.get("is_root") and (OUTPUT_QUALITY_RE.search(cleaned) or DEPLOYMENT_SERVING_RE.search(tech_body)))
                or (not item.get("is_root") and title_mentions == [bound_model] and OUTPUT_QUALITY_RE.search(cleaned))
            )
            models = [bound_model]
            version_confirmed = has_target_cue
            version_basis = "repo_bound_contextual" if has_target_cue else "repo_only_unconfirmed"
            if not has_target_cue:
                reasons.append("missing_target_cue_in_body")
    else:
        models = explicit_mentions or title_mentions
        if not models:
            return None
        if len(models) == 1 and explicit_mentions == models and not external_cmp and not sibling_cmp:
            version_confirmed = True
            version_basis = "explicit_alias_unpinned_repo"
        else:
            version_confirmed = False
            version_basis = "ambiguous_unpinned_repo"
            reasons.append("unpinned_or_multi_model")

    # Technical variant & deployment disambiguation inspects cleaned prose, unfenced technical tokens,
    # thread title, and opening-post variant setup (so replies to a GGUF/IQ1_S/LoRA recipe inherit the variant hazard).
    tech_root = unquoted_raw(item.get("root_context") or "")
    quant_hits = _match_rules(QUANTIZED_RULES, tech_body, tech_title, tech_root)
    deriv_hits = _match_rules(DERIVATIVE_RULES, tech_body, tech_title, tech_root)
    deploy_hard_hits = _match_rules(DEPLOYMENT_HARD_RULES, tech_body, tech_title)
    has_serving_cue = bool(DEPLOYMENT_SERVING_RE.search(f"{tech_title}\n{tech_body}"))
    has_quality_cue = bool(OUTPUT_QUALITY_RE.search(cleaned))
    is_benchmark_promo = bool(BENCHMARK_PROMO_RE.search(combined_plain))

    if repo_info["repo_variant"] == "quantized":
        variant_kind = "quantized"
        reasons.append("quantized_repository")
    elif not repo_info["official"] or repo_info["repo_variant"] == "derivative" or deriv_hits:
        variant_kind = "derivative"
        reasons.extend(f"derivative:{h}" for h in (deriv_hits or ["unofficial_repository"]))
    elif quant_hits:
        variant_kind = "quantized"
        reasons.extend(f"quantized:{h}" for h in quant_hits)
    else:
        variant_kind = "original"

    flags = classify(cleaned)
    first_hand = bool(flags["first_hand"] or HF_FIRST_HAND_RE.search(cleaned))
    flags["first_hand"] = first_hand
    # Prevent loader/compiler/engine words ("bug", "compile", "design point") in pure deployment/artifact threads
    # from spoofing task experience.
    has_engine_artifact_hit = "engine_or_throughput_artifact" in deploy_hard_hits
    is_pure_deployment = bool(
        has_engine_artifact_hit
        or (deploy_hard_hits and not (has_quality_cue and first_hand))
        or (has_serving_cue and not has_quality_cue and not flags["service"])
    )

    if variant_kind == "derivative":
        category = "derivative"
        issue_kind = "deployment_only" if is_pure_deployment else "other"
        lane = "engineering"
        eligible = False
    elif variant_kind == "quantized":
        category = "quantized"
        issue_kind = "deployment_only" if is_pure_deployment else "other"
        lane = "engineering"
        eligible = False
    elif is_pure_deployment:
        category = "deployment_only"
        issue_kind = "deployment_only"
        lane = "engineering"
        eligible = False
        reasons.extend(f"deployment:{h}" for h in (deploy_hard_hits or ["serving_or_throughput_only"]))
    elif not version_confirmed or len(models) != 1:
        category = "attribution"
        issue_kind = "attribution"
        lane = "attribution"
        eligible = False
    elif flags["service"]:
        category = "service"
        issue_kind = "service"
        lane = "service"
        eligible = False
        reasons.append("service_or_channel_issue")
    elif flags["first_hand"] and has_quality_cue and not is_benchmark_promo and (flags["tasks"] or has_quality_cue):
        category = "original_experience"
        issue_kind = "capability"
        lane = "experience"
        eligible = True
        if not flags["tasks"]:
            # Ensure concrete quality experience without a matched TASKS regex is still labeled conservatively.
            category = "context"
            issue_kind = "other"
            lane = "context"
            eligible = False
            reasons.append("no_specific_task_domain")
    else:
        category = "context"
        issue_kind = "other"
        lane = "context"
        eligible = False
        if is_benchmark_promo:
            reasons.append("benchmark_or_leaderboard_report")
        elif not flags["first_hand"]:
            reasons.append("not_first_person")
        else:
            reasons.append("no_concrete_task_quality_experience")

    sentiment = "unknown" if lane in ("attribution", "context") else flags["sentiment"]
    explicit_flag = bool(version_confirmed and len(models) == 1) if lane == "experience" else bool(explicit_mentions)
    fp = digest(cleaned.casefold())
    sha256_hex = content_sha256(cleaned)
    cid = digest(SOURCE, item["url"])
    acct = identity(SOURCE, author)

    # Exact 14-field row matching reviews/triage.py validate_row schema.
    row = dict(
        id=cid,
        source=SOURCE,
        url=item["url"],
        day=item["day"],
        account=acct,
        models=models,
        lane=lane,
        explicit=explicit_flag,
        fingerprint=fp,
        first_hand=flags["first_hand"],
        service=flags["service"],
        sentiment=sentiment,
        tasks=flags["tasks"],
        tags=flags["tags"],
    )

    record = dict(
        candidate_id=cid,
        source=SOURCE,
        url=item["url"],
        discussion_url=item["discussion_url"],
        event_url=item["event_url"],
        repo_id=item["repo_id"],
        official_repo=repo_info["official"],
        repo_precision=repo_info["precision"],
        repo_bound_model=bound_model,
        discussion_num=item["discussion_num"],
        event_id=item["event_id"],
        is_root=item["is_root"],
        day=item["day"],
        created_at=item["created_at"],
        account=acct,
        fingerprint=fp,
        content_sha256=sha256_hex,
        models=models,
        text_explicit=bool(explicit_mentions),
        version_confirmed=version_confirmed,
        version_basis=version_basis,
        category=category,
        variant_kind=variant_kind,
        issue_kind=issue_kind,
        eligible_for_vote=eligible,
        lane=lane,
        first_hand=flags["first_hand"],
        service=flags["service"],
        sentiment=sentiment,
        tasks=flags["tasks"],
        tags=flags["tags"],
        signals=dict(
            quantized=quant_hits,
            derivative=deriv_hits,
            deployment_hard=deploy_hard_hits,
            serving_cue=has_serving_cue,
            quality_cue=has_quality_cue,
            benchmark_promo=is_benchmark_promo,
        ),
        reasons=reasons,
    )
    return row, record


def collect_repo(client: HubClient, repo_info: dict, patterns: dict, *,
                 since: str, today: str, max_pages: int = 2, max_discussions: int = 50,
                 repo_resume: dict | None = None):
    """Collect and classify discussions for a single Hub repository with breakpoint resume."""
    repo_id = repo_info["repo_id"]
    prior = deepcopy_resume_repo(repo_resume)
    known_discussions = prior["discussions"]
    start_page = prior["next_page"] if not prior["completed"] else 0

    stats = dict(
        repo_id=repo_id,
        bound_model=repo_info["bound_model"],
        official=repo_info["official"],
        since=since,
        queries=0,
        pages_scanned=0,
        discussions_listed=0,
        discussions_fetched=0,
        discussions_skipped_unchanged=0,
        prs_skipped=0,
        events_comments=0,
        events_ignored_non_comment=0,
        noise_filtered=0,
        matched=0,
        capped=0,
        categories=Counter(),
        errors=[],
        status="ok",
    )
    rows_out = []
    records_out = []
    fetched_details = 0
    page = start_page
    reached_end = False

    try:
        while page < start_page + max_pages:
            payload = client.discussions_page(repo_id, page=page)
            stats["queries"] += 1
            stats["pages_scanned"] += 1
            discussions = payload.get("discussions") or []
            total_count = int(payload.get("count") or 0)
            page_start = int(payload.get("start") or (page * 50))
            if not discussions:
                reached_end = True
                break

            older_only = True
            for summary in discussions:
                if not isinstance(summary, dict):
                    continue
                stats["discussions_listed"] += 1
                if summary.get("isPullRequest") or summary.get("isReport"):
                    stats["prs_skipped"] += 1
                    continue
                summary_title = str(summary.get("title") or "")
                if SEO_SPAM_RE.search(summary_title) and not OUTPUT_QUALITY_RE.search(summary_title):
                    stats["noise_filtered"] += 1
                    continue
                num = summary.get("num")
                if type(num) is not int or num < 1:
                    continue
                created_day = str(summary.get("createdAt") or "")[:10]
                if created_day and created_day >= since:
                    older_only = False

                num_key = str(num)
                num_comments = int(summary.get("numComments") or 0)
                disc_status = str(summary.get("status") or "")
                prev_entry = known_discussions.get(num_key)
                if (prev_entry and prev_entry.get("complete")
                        and prev_entry.get("num_comments") == num_comments
                        and prev_entry.get("status") == disc_status):
                    stats["discussions_skipped_unchanged"] += 1
                    continue

                # Skip fetching old single-post threads created before `since` when there are no replies.
                if created_day and created_day < since and num_comments <= 1:
                    known_discussions[num_key] = dict(
                        num_comments=num_comments,
                        status=disc_status,
                        last_event_id=prev_entry.get("last_event_id") if prev_entry else None,
                        last_event_at=created_day,
                        seen_event_ids=prev_entry.get("seen_event_ids", []) if prev_entry else [],
                        complete=True,
                    )
                    continue

                if fetched_details >= max_discussions:
                    stats["capped"] += 1
                    prior["next_page"] = page
                    prior["completed"] = False
                    stats["categories"] = dict(stats["categories"])
                    return rows_out, records_out, stats, prior

                detail = client.discussion_detail(repo_id, num)
                stats["queries"] += 1
                stats["discussions_fetched"] += 1
                fetched_details += 1

                comments, ignored_count = extract_comment_events(repo_id, detail)
                stats["events_comments"] += len(comments)
                stats["events_ignored_non_comment"] += ignored_count

                seen_ids = set(prev_entry.get("seen_event_ids", [])) if prev_entry else set()
                last_event_id = prev_entry.get("last_event_id") if prev_entry else None
                last_event_at = prev_entry.get("last_event_at") if prev_entry else None

                for comment in comments:
                    eid = comment["event_id"]
                    last_event_id = eid
                    last_event_at = comment["created_at"]
                    if eid in seen_ids:
                        continue
                    seen_ids.add(eid)
                    if not (since <= comment["day"] <= today):
                        continue
                    classified = classify_event(comment, repo_info, patterns)
                    if classified is None:
                        stats["noise_filtered"] += 1
                        continue
                    row, record = classified
                    rows_out.append(row)
                    records_out.append(record)
                    stats["matched"] += 1
                    stats["categories"][record["category"]] += 1

                known_discussions[num_key] = dict(
                    num_comments=num_comments,
                    status=disc_status,
                    last_event_id=last_event_id,
                    last_event_at=last_event_at,
                    seen_event_ids=sorted(seen_ids),
                    complete=True,
                )
                prior["max_discussion_num"] = max(prior["max_discussion_num"], num)

            page += 1
            prior["next_page"] = page
            if page_start + len(discussions) >= total_count or len(discussions) < 50:
                reached_end = True
                break
            if older_only:
                reached_end = True
                break

        if not reached_end:
            stats["capped"] += 1
            prior["completed"] = False
        else:
            prior["completed"] = True
            prior["next_page"] = 0
    except (OSError, ValueError, KeyError, TypeError, HTTPException) as exc:
        err_label = f"HTTP {exc.code}" if isinstance(exc, HTTPError) else type(exc).__name__
        stats["errors"].append(err_label)
        stats["status"] = "partial" if stats["queries"] > 0 else "failed"
        prior["next_page"] = page
        prior["completed"] = False

    stats["categories"] = dict(stats["categories"])
    prior["updated_at"] = today
    return rows_out, records_out, stats, prior


def deepcopy_resume_repo(entry: dict | None) -> dict:
    if not isinstance(entry, dict):
        return dict(next_page=0, completed=False, max_discussion_num=0, updated_at=None, discussions={})
    discussions = {}
    for num_key, info in (entry.get("discussions") or {}).items():
        if isinstance(info, dict):
            discussions[str(num_key)] = dict(
                num_comments=int(info.get("num_comments") or 0),
                status=str(info.get("status") or ""),
                last_event_id=info.get("last_event_id"),
                last_event_at=info.get("last_event_at"),
                seen_event_ids=list(info.get("seen_event_ids") or []),
                complete=bool(info.get("complete", False)),
            )
    return dict(
        next_page=max(0, int(entry.get("next_page") or 0)),
        completed=bool(entry.get("completed", False)),
        max_discussion_num=max(0, int(entry.get("max_discussion_num") or 0)),
        updated_at=entry.get("updated_at"),
        discussions=discussions,
    )


def collect_discussions(today: date, watch: dict, catalog_data: dict, ignored=(), *,
                        previous: dict | None = None, resume: dict | None = None,
                        records_previous: dict | None = None, client: HubClient | None = None,
                        since: str | None = None, max_pages: int = 2, max_discussions: int = 50,
                        max_votes: int = ability.GOAL, extra_repos: dict | None = None,
                        only_models=None, allow_unofficial: bool = False):
    """Collect, disambiguate, and build a triage/audit-compatible snapshot plus HF metadata."""
    if previous and previous.get("schema") != 1:
        raise ValueError("Unrecognized prior snapshot")
    patterns = compile_names(watch)
    prepared = catalog_data if ("goal" in catalog_data and "minVotes" in catalog_data) else prepare(catalog_data, ignored)
    if set(patterns) != {m["id"] for m in prepared["models"]}:
        raise ValueError("Update watchlist.json and catalog.json together")

    hub = client if client is not None else HubClient()
    today_str = today.isoformat()
    since_str = since if since is not None else (today - timedelta(days=365)).isoformat()
    audit.day(since_str)
    if audit.day(since_str) > today:
        raise ValueError("--since cannot be after snapshot day")

    discovery = discover_targets(
        watch, prepared, max_votes=max_votes, extra_repos=extra_repos,
        only_models=only_models, allow_unofficial=allow_unofficial,
    )

    known_urls = {r["url"] for m in prepared["models"] for r in m["reviews"]}
    reviewed_accounts = {
        (r["platform"], identity(r["platform"], r["author"]), m["id"])
        for m in prepared["models"] for r in m["reviews"]
    }

    rows_by_id = {
        r["id"]: r for r in (previous or {}).get("rows", [])
        if r["day"] >= since_str
    }
    old_ids = set(rows_by_id)
    records_by_id = {
        rec["candidate_id"]: rec
        for rec in (records_previous or {}).get("records", [])
        if rec.get("day", "") >= since_str
    }

    resume_repos = dict((resume or {}).get("repos") or {})
    new_resume_repos = dict(resume_repos)
    cursors = dict((previous or {}).get("cursors") or {})

    agg_source = dict(since=since_str, queries=0, scanned=0, matched=0, capped=0, errors=[], status="skipped")
    repo_reports = []
    seen_repos = set()

    for target in discovery["targets"]:
        for repo_info in target["repos"]:
            repo_id = repo_info["repo_id"]
            if repo_id.casefold() in seen_repos:
                continue
            seen_repos.add(repo_id.casefold())

            repo_rows, repo_records, repo_stats, updated_resume = collect_repo(
                hub, repo_info, patterns,
                since=since_str, today=today_str,
                max_pages=max_pages, max_discussions=max_discussions,
                repo_resume=resume_repos.get(repo_id),
            )
            new_resume_repos[repo_id] = updated_resume
            repo_reports.append(repo_stats)

            agg_source["queries"] += repo_stats["queries"]
            agg_source["scanned"] += repo_stats["events_comments"]
            agg_source["matched"] += repo_stats["matched"]
            agg_source["capped"] += repo_stats["capped"]
            for err in repo_stats["errors"]:
                agg_source["errors"].append(f"{repo_id}:{err}")

            for row, rec in zip(repo_rows, repo_records):
                rows_by_id[row["id"]] = row
                records_by_id[rec["candidate_id"]] = rec

    if not repo_reports:
        agg_source["status"] = "skipped"
    elif agg_source["errors"]:
        agg_source["status"] = "partial" if any(r["status"] == "ok" or r["queries"] > 0 for r in repo_reports) else "failed"
    else:
        agg_source["status"] = "ok"
        cursors["Hugging Face Discussions"] = today_str

    unique_rows = {}
    fingerprints = set()
    excluded = duplicates = 0
    for row in sorted(rows_by_id.values(), key=lambda r: (r["day"], r["url"])):
        if (row["id"] in ignored or row["url"] in known_urls
                or (len(row["models"]) == 1
                    and (row["source"], row["account"], row["models"][0]) in reviewed_accounts)):
            excluded += 1
            continue
        fp_key = (row["source"], row["fingerprint"], tuple(row["models"]))
        if fp_key in fingerprints:
            duplicates += 1
            continue
        fingerprints.add(fp_key)
        unique_rows[row["id"]] = row

    state = dict(
        schema=1,
        day=today_str,
        sources={"Hugging Face Discussions": agg_source},
        cursors=cursors,
        added=len(set(unique_rows) - old_ids),
        duplicates=duplicates,
        excluded=excluded,
        rows=list(unique_rows.values()),
        checks={},
    )

    kept_records = [
        records_by_id[cid] for cid in unique_rows
        if cid in records_by_id
    ]
    category_totals = Counter(rec["category"] for rec in kept_records)
    variant_totals = Counter(rec["variant_kind"] for rec in kept_records)
    issue_totals = Counter(rec["issue_kind"] for rec in kept_records)

    hf_bundle = dict(
        schema=1,
        day=today_str,
        since=since_str,
        goal=discovery["goal"],
        targets=discovery["targets"],
        unmapped=discovery["unmapped"],
        repositories=repo_reports,
        summary=dict(
            total_records=len(kept_records),
            eligible_original_experience=sum(1 for r in kept_records if r["eligible_for_vote"]),
            by_category=dict(category_totals),
            by_variant_kind=dict(variant_totals),
            by_issue_kind=dict(issue_totals),
        ),
        records=kept_records,
    )
    resume_state = dict(schema=1, day=today_str, repos=new_resume_repos)
    return state, hf_bundle, resume_state


def feed(watch: dict, since: str, stats: dict, patterns: dict, *,
         client: HubClient | None = None, max_pages: int = 2, max_discussions: int = 30,
         today: str | None = None):
    """Stream-compatible connector adapter for integration into reviews.collect.feeds."""
    hub = client if client is not None else HubClient()
    today_str = today or datetime.now(timezone.utc).date().isoformat()
    for model_id, repos in OFFICIAL_MODEL_REPOS.items():
        if model_id not in watch.get("models", {}):
            continue
        for repo_id in repos:
            repo_info = classify_repo(repo_id, bound_model=model_id)
            repo_rows, records, repo_stats, _ = collect_repo(
                hub, repo_info, patterns,
                since=since, today=today_str,
                max_pages=max_pages, max_discussions=max_discussions,
            )
            stats["queries"] += repo_stats["queries"]
            stats["capped"] += repo_stats["capped"]
            stats["errors"].extend(f"{repo_id}:{e}" for e in repo_stats["errors"])
            eligible_pairs = [(row, rec) for row, rec in zip(repo_rows, records) if rec["eligible_for_vote"]]
            if "scanned" in stats:
                stats["scanned"] += max(0, repo_stats["events_comments"] - len(eligible_pairs))
            for row, rec in eligible_pairs:
                yield dict(
                    source=SOURCE,
                    url=rec["url"],
                    day=rec["day"],
                    context=rec["repo_id"],
                    body=None,
                    row=row,
                    record=rec,
                )


def confirm_hf(row: dict, client: HubClient | None = None):
    """Verify a Hugging Face candidate row against the live official Hub Discussions record."""
    hub = client if client is not None else HubClient()
    repo_id, num, target_event_id = parse_permalink(row["url"])
    try:
        detail = hub.discussion_detail(repo_id, num)
    except HTTPError as exc:
        code = exc.code
        exc.close()
        if code == 404:
            return "missing"
        raise
    comments, _ = extract_comment_events(repo_id, detail)
    match = None
    for item in comments:
        if target_event_id is None and item["is_root"]:
            match = item
            break
        if target_event_id is not None and item["event_id"] == target_event_id:
            match = item
            break
    if match is None or not match["author"]:
        return "missing"
    if (identity(SOURCE, match["author"]) != row["account"]
            or match["day"] != row["day"]):
        return "mismatch"
    if digest(plain(match["body"]).casefold()) != row["fingerprint"]:
        return "changed"
    return "matched"


def verify_snapshot_contract(raw_bytes: bytes, *, latest: date | None = None):
    """Validate snapshot bytes against reviews.audit and reviews.triage schema invariants."""
    state = audit.loads(raw_bytes)
    snapshot_sha256 = hashlib.sha256(raw_bytes).hexdigest()
    if not audit.is_digest(snapshot_sha256, 64):
        raise ValueError("Invalid snapshot SHA-256")

    allowed = {"schema", "day", "sources", "cursors", "added", "excluded", "duplicates", "rows", "checks"}
    if (not isinstance(state, dict) or set(state) - allowed
            or type(state.get("schema")) is not int or state["schema"] != 1
            or not isinstance(state.get("rows"), list)
            or not isinstance(state.get("checks", {}), dict)
            or state.get("checks", {}) != {}
            or any(not isinstance(state.get(k, {}), dict) for k in ("sources", "cursors"))
            or any(type(state.get(k, 0)) is not int or state.get(k, 0) < 0
                   for k in ("added", "duplicates", "excluded"))):
        raise ValueError("Invalid Hugging Face inbox snapshot structure")

    snap_day = audit.day(state.get("day"))
    bound = latest if latest is not None else snap_day
    if snap_day > bound or any(audit.day(d) > snap_day for d in state.get("cursors", {}).values()):
        raise ValueError("Invalid snapshot or cursor date")

    for info in state.get("sources", {}).values():
        if (not isinstance(info, dict)
                or info.get("status") not in ("ok", "partial", "failed", "skipped")
                or audit.day(info.get("since")) > snap_day
                or not isinstance(info.get("errors"), list)
                or any(not isinstance(e, str) for e in info["errors"])
                or any(type(info.get(k)) is not int or info[k] < 0
                       for k in ("queries", "scanned", "matched", "capped"))):
            raise ValueError("Invalid inbox source statistics")

    required_fields = {
        "source", "url", "id", "account", "day", "fingerprint", "models", "lane",
        "first_hand", "explicit", "service", "sentiment", "tasks", "tags",
    }
    allowed_lanes = {"experience", "engineering", "service", "attribution", "context"}
    seen_ids = set()
    for row in state["rows"]:
        if not isinstance(row, dict) or set(row) != required_fields:
            raise ValueError("Invalid candidate row fields")
        if row["source"] != SOURCE:
            raise ValueError("Unexpected candidate source")
        parse_permalink(row["url"])
        if (row["id"] != digest(SOURCE, row["url"])
                or row["id"] in seen_ids
                or not audit.is_digest(row["id"], 24)
                or not audit.is_digest(row["account"], 24)
                or not audit.is_digest(row["fingerprint"], 24)
                or audit.day(row["day"]) > snap_day):
            raise ValueError("Invalid candidate digest or date")
        seen_ids.add(row["id"])
        if (any(type(row[k]) is not bool for k in ("explicit", "first_hand", "service"))
                or row["lane"] not in allowed_lanes
                or row["sentiment"] not in ("positive", "negative", "mixed", "unknown")
                or not isinstance(row["models"], list) or not row["models"]
                or len(set(row["models"])) != len(row["models"])
                or any(not isinstance(m, str) or not re.fullmatch(r"[a-z0-9]+(-[a-z0-9]+)*", m)
                       for m in row["models"])):
            raise ValueError("Invalid candidate classification fields")
        for key, allowed_tags in (("tags", TAGS), ("tasks", TASKS)):
            if (not isinstance(row[key], list)
                    or len(set(row[key])) != len(row[key])
                    or any(not isinstance(v, str) or v not in allowed_tags for v in row[key])):
                raise ValueError("Invalid candidate task or behavior tags")

    return dict(snapshot_sha256=snapshot_sha256, day=state["day"], count=len(state["rows"]))


def render_report(state: dict, hf_bundle: dict) -> str:
    """Render a concise Markdown funnel and candidate audit summary."""
    lines = [
        "# Hugging Face Hub Discussions · 开源模型采集与消歧报告",
        "",
        f'- 快照日期：`{state["day"]}`（检索下界 `{hf_bundle["since"]}`）',
        f'- 当前保留记录：`{len(state["rows"])}` 条（新增 `{state["added"]}` · 同文去重 `{state["duplicates"]}` · 已收录/忽略排除 `{state["excluded"]}`）',
        f'- 高置信原版体验候选（`original_experience`）：**`{hf_bundle["summary"]["eligible_original_experience"]}` 条**（归为 `{len([b for b in group(state["rows"]) if b[0]["lane"] == "experience"])}` 组）',
        "",
        "## 欠覆盖开源模型与官方仓库映射",
        "",
        "| 版本 ID | 名称 | 现有明确票 | 距 50 票缺口 | 能力初评 | 映射官方 Hub 仓库 |",
        "|---|---|---:|---:|---|---|",
    ]
    for target in hf_bundle["targets"]:
        repos_str = ", ".join(f'`{r["repo_id"]}`' for r in target["repos"])
        lines.append(
            f'| `{target["model_id"]}` | {md(target["name"])} | {target["votes"]} | {target["deficit"]} | '
            f'{target["ability_level"] or "待补证据"} | {repos_str} |'
        )
    if hf_bundle["unmapped"]:
        lines.extend(["", "### 暂未映射官方权重仓库的开放厂商版本", ""])
        for item in hf_bundle["unmapped"]:
            lines.append(f'- `{item["model_id"]}`（{md(item["name"])}，现有 {item["votes"]} 票）：{item["note"]}')

    lines.extend([
        "",
        "## 各官方仓库实采与消歧漏斗",
        "",
        "| 官方仓库 | 绑定版本 | 状态 | API 请求 | 扫描评论 | PR 跳过 | 非评论事件忽略 | 原版体验 | 量化排除 | 衍生排除 | 纯部署排除 | 版本待核 | 其他上下文 |",
        "|---|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|",
    ])
    for repo in hf_bundle["repositories"]:
        cats = repo.get("categories") or {}
        status = repo["status"] + (" " + ",".join(repo["errors"]) if repo["errors"] else "")
        other_ctx = cats.get("context", 0) + cats.get("service", 0)
        lines.append(
            f'| `{repo["repo_id"]}` | `{repo["bound_model"]}` | {status} | {repo["queries"]} | '
            f'{repo["events_comments"]} | {repo["prs_skipped"]} | {repo["events_ignored_non_comment"]} | '
            f'{cats.get("original_experience", 0)} | {cats.get("quantized", 0)} | {cats.get("derivative", 0)} | '
            f'{cats.get("deployment_only", 0)} | {cats.get("attribution", 0)} | {other_ctx} |'
        )

    eligible_records = [r for r in hf_bundle["records"] if r["eligible_for_vote"]]
    lines.extend(["", f"## 原版真实任务体验待审候选（`original_experience`，共 {len(eligible_records)} 条）", ""])
    if eligible_records:
        lines.extend([
            "| 日期 | 版本 | 任务 | 倾向初筛 | 版本依据 | 原帖链接 | 候选编号 |",
            "|---|---|---|---|---|---|---|",
        ])
        for rec in sorted(eligible_records, key=lambda r: (r["day"], r["url"]), reverse=True):
            tasks = ", ".join(rec["tasks"] + rec["tags"]) or "—"
            lines.append(
                f'| {rec["day"]} | `{rec["models"][0]}` | {tasks} | {rec["sentiment"]} | '
                f'`{rec["version_basis"]}` | [{rec["repo_id"]}#{rec["discussion_num"]}]({rec["url"]}) | `{rec["candidate_id"]}` |'
            )
    else:
        lines.append("本次检索窗口内暂无命中的原版任务体验候选。")
    return "\n".join(lines) + "\n"


def parse_repo_overrides(pairs, config_path: Path | None):
    mapping = {}
    if config_path is not None:
        loaded = read_json(config_path)
        if not isinstance(loaded, dict):
            raise ValueError("--repo-config must be a JSON object mapping model_id to [org/repo, ...]")
        for model_id, repos in loaded.items():
            if not isinstance(repos, list) or any(not isinstance(r, str) for r in repos):
                raise ValueError(f"Invalid repo list for {model_id!r} in --repo-config")
            mapping.setdefault(model_id, []).extend(repos)
    for item in pairs or ():
        if "=" not in item:
            raise ValueError(f"Expected MODEL_ID=ORG/REPO for --repo, got {item!r}")
        model_id, repo_id = item.split("=", 1)
        mapping.setdefault(model_id.strip(), []).append(repo_id.strip())
    return mapping


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__, allow_abbrev=False)
    parser.add_argument("--out", type=Path, default=Path("build/hf-inbox"))
    parser.add_argument("--previous", type=Path, help="Prior triage-compatible state.json snapshot")
    parser.add_argument("--resume", type=Path, help="Prior hf_resume.json pagination/event watermark file")
    parser.add_argument("--records-previous", type=Path, help="Prior hf_records.json metadata bundle")
    parser.add_argument("--repo", action="append", default=[], metavar="MODEL_ID=ORG/REPO",
                        help="Extend target official repository list for a watchlist model")
    parser.add_argument("--repo-config", type=Path, help="JSON file mapping model_id to [org/repo, ...]")
    parser.add_argument("--model", action="append", default=[], help="Restrict collection to specific watchlist model ID(s)")
    parser.add_argument("--since", help="Earliest UTC date YYYY-MM-DD (default: 365 days before today)")
    parser.add_argument("--max-pages", type=int, default=2, help="Max 50-item discussion pages per repository")
    parser.add_argument("--max-discussions", type=int, default=40, help="Max discussion details fetched per repository")
    parser.add_argument("--below-votes", type=int, default=ability.GOAL, help="Target models below this explicit vote count")
    parser.add_argument("--min-interval", type=float, default=0.6, help="Polite pause in seconds between Hub API calls")
    parser.add_argument("--allow-unofficial", action="store_true", help="Allow scanning non-official repos (still tagged derivative/quantized)")
    parser.add_argument("--list-targets", action="store_true", help="Print under-covered open-weights target mapping and exit")
    args = parser.parse_args(argv)

    watch = read_json(ROOT / "watchlist.json")
    ignored = audit.ignored_posts(ROOT / "ignored.json")
    catalog = prepare(read_json(ROOT / "catalog.json"), ignored)
    extra_repos = parse_repo_overrides(args.repo, args.repo_config)

    if args.list_targets:
        info = discover_targets(
            watch, catalog, max_votes=args.below_votes, extra_repos=extra_repos,
            only_models=args.model or None, allow_unofficial=args.allow_unofficial,
        )
        print(json.dumps(info, ensure_ascii=False, indent=2))
        return 0

    previous = read_json(args.previous) if args.previous and args.previous.exists() else None
    resume = read_json(args.resume) if args.resume and args.resume.exists() else None
    records_prev = read_json(args.records_previous) if args.records_previous and args.records_previous.exists() else None

    client = HubClient(min_interval=args.min_interval)
    today = datetime.now(timezone.utc).date()
    state, hf_bundle, resume_state = collect_discussions(
        today, watch, catalog, ignored,
        previous=previous, resume=resume, records_previous=records_prev,
        client=client, since=args.since,
        max_pages=max(1, args.max_pages),
        max_discussions=max(1, args.max_discussions),
        max_votes=args.below_votes,
        extra_repos=extra_repos,
        only_models=args.model or None,
        allow_unofficial=args.allow_unofficial,
    )

    args.out.mkdir(parents=True, exist_ok=True)
    state_path = args.out / "state.json"
    records_path = args.out / "hf_records.json"
    resume_path = args.out / "hf_resume.json"
    report_path = args.out / "README.md"

    save_json(state_path, state)
    contract = verify_snapshot_contract(state_path.read_bytes(), latest=today)
    hf_bundle["snapshot_sha256"] = contract["snapshot_sha256"]
    save_json(records_path, hf_bundle)
    save_json(resume_path, resume_state)
    md_report = render_report(state, hf_bundle)
    report_path.write_text(md_report, encoding="utf8")

    print(
        f'Hugging Face Discussions snapshot {state["day"]}: '
        f'rows={len(state["rows"])} original_experience={hf_bundle["summary"]["eligible_original_experience"]} '
        f'sha256={contract["snapshot_sha256"]}'
    )
    if not any(r["status"] in ("ok", "partial") for r in hf_bundle["repositories"]) and hf_bundle["repositories"]:
        raise SystemExit("All Hugging Face repository fetches failed")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
