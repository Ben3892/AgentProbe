"""Classify public references as review leads. No network or writes here."""
from collections import defaultdict
import hashlib
import html
import re

# Do not pass quoted or fenced material to the classifier as the writer's view.
def plain(body):
    value = re.sub(r"(?is)<(pre|blockquote|code)\b[^>]*>.*?</\1>", " ", body or "")
    value = html.unescape(re.sub(r"<[^>]*>", " ", value))
    value = re.sub(r"(?ms)^ *(?:~~~|```).*?(?:^ *(?:~~~|```)|\Z)", " ", value)
    value = re.sub(r"(?m)^\s*>.*$|https?://\S+", " ", value)
    return " ".join(value.split())[:24000]


def digest(*parts):
    return hashlib.sha256("\x00".join(parts).encode()).hexdigest()[:24]


def identity(platform, author):
    return digest(platform, author.strip().casefold())


def compile_names(watch):
    result = {}
    for model, aliases in watch["models"].items():
        # Optional punctuation between names, mandatory separator between digits.
        terms = []
        for alias in aliases:
            words = re.findall(r"[A-Za-z]+|\d+", alias)
            term = words[0]
            for prev, word in zip(words, words[1:]):
                sep = r"[._ -]+" if prev.isdigit() and word.isdigit() else r"[._ -]*"
                term += sep + word
            terms.append(term)
        result[model] = re.compile(r"(?<![a-z0-9])(?:" + "|".join(terms) + r")(?![a-z0-9]|\.\d)", re.I)
    return result


def mentions(text, patterns):
    found = []
    for name, pattern in patterns.items():
        if not pattern.search(text):
            continue
        if name == "step-5" and not re.search(r"stepfun|stepcode|阶跃|模型|LLM|step-5(?![\s:：]*\d)", text, re.I):
            continue
        # Similar names are not interchangeable with Flash / Preview variants.
        if name.startswith(("step-", "glm-", "minimax-")):
            if all(re.match(r"^[ _.-]*(?:preview|flash|预览)", text[m.end():], re.I)
                   for m in pattern.finditer(text)):
                continue
        found.append(name)
    return sorted(found)


TAGS = {
    "incomplete": r"skipp?ed|left out|missed (?:files|steps|records)|omitted|漏掉|漏了|跳过|未完成|偷懒",
    "verification": r"without (?:checking|testing)|didn.t (?:check|test)|unverified|未验证|没跑测试|假通过|虚假验证",
    "oscillation": r"loop(?:ing|ed|s)?\b|over and over|keeps? (?:reading|retrying)|反复|打转|循环|重复读取",
    "scope": r"without (?:my )?(?:permission|asking)|unrelated changes|擅自|改了无关|越权",
    "instructions": r"ignor(?:ed|es|ing) .*?(?:instruction|rule|prompt)|不听指令|不遵循|不按要求",
    "hallucination": r"hallucinat|fabricat|made up|幻觉|捏造|编造",
}
SERVICE = r"rate.limit|endpoint is unavailable|unauthorized|permission denied|model picker|cache miss|subscription|routing|routed to|quota|HTTP [45]\d\d|限流|订阅|路由|额度|客户端"
FIRST = r"\b(?:i|we|my|our|i've|we've)\b|我|亲测|实测|用下来|试了"
GOOD = r"\b(?:great|excellent|impressive|useful|recommend|worked well|love|satisfied|reliable)\b|好用|满意|推荐|一次通过|很稳|不错"
BAD = r"\b(?:terrible|awful|unusable|disappointing|fails?|failed|broken|worse|useless|unreliable)\b|难用|失望|垃圾|不行|失败|不稳定|不好用|不推荐"
TASKS = {
    "agent": r"agent|tool call|harness|工具调用|子代理|工作流",
    "coding": r"code|coding|refactor|debug|compile|bug|pull request|代码|编程|重构|编译|修复",
    "research": r"math|science|research|paper|数学|科研|文献|论文",
    "design": r"svg|blender|design|three\.js|animation|设计|绘图|动画",
}


def classify(body):
    def matches(pattern):
        return bool(re.search(pattern, body, re.I))

    tags = [name for name, pattern in TAGS.items() if matches(pattern)]
    good, bad = matches(GOOD), matches(BAD)
    if re.search(r"(?i)不推荐|不好用|\b(?:not|never) (?:great|reliable|recommend|useful)\b", body):
        good, bad = False, True
    sentiment = ("mixed" if good and bad else "positive" if good else
                 "negative" if bad else "unknown")
    return dict(first_hand=matches(FIRST), service=matches(SERVICE), tags=tags,
                sentiment=sentiment, tasks=[k for k, v in TASKS.items() if matches(v)])


def candidate(post, patterns):
    """Return only structured diagnostics and a source permalink, never raw text."""
    author = post.get("author") or ""
    body = plain(post.get("body"))
    if (not author or author.lower().endswith("[bot]") or post.get("bot")
            or len(body) < 12 or re.match(r"(?i)^(potential duplicates detected|/duplicate|\+1\b)", body)
            or re.search(r"(?i)referral code|affiliate link|邀请码|返利链接|加群领", body)):
        return None
    explicit = mentions(body, patterns)
    inherited = mentions(plain(post.get("context", "")), patterns)
    models = explicit or inherited
    if not models:
        return None
    flags = classify(body)
    source = post["source"]
    # Comparisons with versions outside the watchlist can invert the target sentiment.
    other = re.search(r"\b(?:opus[ .-]*5\.6|fable|sonnet|carbon|hydrogen|glimmer|muse.ember)\b", body, re.I)
    # A parent name or a multi-model post is insufficient for single-model polarity.
    if other or not explicit or len(models) != 1 or len(set(inherited) - set(models)):
        lane = "attribution"
    elif flags["service"]:
        lane = "service"
    elif source == "GitHub":
        lane = "engineering"
    elif flags["first_hand"]:
        lane = "experience"
    else:
        lane = "context"
    if lane in ("attribution", "context"):
        flags["sentiment"] = "unknown"
    return dict(id=digest(source, post["url"]), source=source, url=post["url"],
                day=post["day"], account=identity(source, author), models=models,
                lane=lane, explicit=bool(explicit), fingerprint=digest(body.casefold()), **flags)


def group(rows):
    """One potential experience per source/account/model. Keep follow-ups for review."""
    buckets = defaultdict(list)
    for row in rows:
        key = (row["source"], row["account"], tuple(row["models"]), row["lane"])
        buckets[key].append(row)
    for bucket in buckets.values():
        bucket.sort(key=lambda row: (row["day"], row["id"]), reverse=True)
    return sorted(buckets.values(), key=lambda b: (b[0]["day"], b[0]["id"]), reverse=True)
