"""Build the community catalog separately from AgentProbe trace scores."""
import json
import re
from collections import Counter
from datetime import date, timedelta
from pathlib import Path

from . import audit
from .intake import digest

SITE = "https://ben3892.github.io/agentprobe/reviews/"
LABELS = {"positive": "好评", "negative": "差评", "mixed": "有褒有贬", "unverified": "版本待核"}
MIN_VOTES = 30
RULES = (
    "每个平台的同一账号对同一版本只收一条，合并追评。好评率为好评数除以好评与差评之和，"
    "百分比向下取整。有褒有贬、版本待核的记录只展示。近 7 天含快照当天，按原帖日期统计。"
    f"少于 {MIN_VOTES} 条明确好评或差评时只展示条数，暂不定级。30 至 99 条为初步评价。"
    "好评率 80% 起为好评，70% 起为多半好评，40% 起为褒贬不一，20% 起为多半差评，其余为差评。"
    "至少 100 条且达到 80% 或低于 20% 时分别为特别好评、特别差评。"
    "至少 500 条且达到 95% 或低于 5% 时分别为好评如潮、差评如潮。"
)
NOTE = ("人工复核公开社区帖子，按作者对该次体验的态度标注。"
        "样本包含工具、服务渠道和订阅额度的影响，不能代表全站用户或模型能力排名。"
        "收录官方模型卡的版本附权重链接，使用许可请查阅原卡。未附链接的版本未作开放性判断。")
START, END = "<!-- reviews:start -->", "<!-- reviews:end -->"


def summarize(rows):
    counts = Counter(row["verdict"] for row in rows)
    n = counts["positive"] + counts["negative"]
    rate = counts["positive"] * 100 // n if n >= MIN_VOTES else None
    if rate is None:
        label = "评价不足"
    elif n >= 500 and rate >= 95:
        label = "好评如潮"
    elif rate >= 80:
        label = "特别好评" if n >= 100 else "好评"
    elif rate >= 70:
        label = "多半好评"
    elif rate >= 40:
        label = "褒贬不一"
    elif rate >= 20:
        label = "多半差评"
    elif n >= 500 and rate < 5:
        label = "差评如潮"
    else:
        label = "特别差评" if n >= 100 else "差评"
    if MIN_VOTES <= n < 100:
        label = "初步 · " + label
    return dict(label=label, n=n, rate=rate, **{key: counts[key] for key in LABELS})


def source(url):
    if re.fullmatch(r"https://linux\.do/t/topic/[1-9]\d*/[1-9]\d*", url):
        return "LINUX DO"
    if re.fullmatch(r"https://www\.reddit\.com/r/[\w-]+/comments/[a-z0-9]+/[\w-]+/(?:[a-z0-9]+/)?", url):
        return "Reddit"
    if re.fullmatch(r"https://news\.ycombinator\.com/item\?id=[1-9]\d*", url):
        return "Hacker News"
    if re.fullmatch(r"https://www\.v2ex\.com/t/[1-9]\d*(?:#reply[1-9]\d*)?", url):
        return "V2EX"
    raise ValueError(f"Expected a direct forum URL: {url}")


def require_text(record, keys):
    for key in keys:
        value = record.get(key)
        if not isinstance(value, str) or not value or value != value.strip() or len(value.splitlines()) != 1:
            raise ValueError(f"Missing or invalid {key}: {value!r}")


def prepare(data, ignored=()):
    """Reject duplicates instead of silently choosing a vote."""
    if not isinstance(data, dict) or not isinstance(data.get("models"), list):
        raise ValueError("Invalid catalog")
    snapshot = audit.day(data.get("as_of"))
    start = (snapshot - timedelta(days=6)).isoformat()
    models, ids, names = [], set(), set()
    posts, audited = set(), set()
    for model in data["models"]:
        if not isinstance(model, dict) or not isinstance(model.get("reviews"), list):
            raise ValueError("Invalid model or reviews")
        require_text(model, ("id", "name", "brief"))
        if "weights" in model:
            require_text(model, ("weights",))
            if not re.fullmatch(r"[A-Za-z0-9_-]+/[A-Za-z0-9][A-Za-z0-9_.-]*", model["weights"]):
                raise ValueError("Expected a Hugging Face organization/model identifier")
        key = model["id"]
        if (not re.fullmatch("[a-z0-9]+(-[a-z0-9]+)*", key)
                or key in ids or model["name"].casefold() in names):
            raise ValueError(f"Invalid or duplicate model: {key}")
        ids.add(key)
        names.add(model["name"].casefold())
        rows, accounts, floors = [], set(), set()
        for row in model["reviews"]:
            if not isinstance(row, dict):
                raise ValueError("Invalid catalog review")
            require_text(row, ("date", "author", "verdict", "task", "url", "summary"))
            day = date.fromisoformat(row["date"])
            if day > snapshot or day.isoformat() != row["date"] or row["verdict"] not in LABELS:
                raise ValueError(f"Invalid date or verdict: {row}")
            if "quote" in row:
                require_text(row, ("quote",))
            platform = source(row["url"])
            post = digest(platform, row["url"])
            if post in ignored or post in audited or ("audit" in row and post in posts):
                raise ValueError("Conflicting decisions for the same candidate")
            posts.add(post)
            if "audit" in row:
                audit.validate(row["audit"], post, model=key, review=row,
                               platform=platform, as_of=data["as_of"])
                audited.add(post)
                # Keep the evidence and manual notes out of the generated site.
                row = {k: v for k, v in row.items() if k != "audit"}
            account = (platform, row["author"].casefold())
            if account in accounts or (platform != "Reddit" and row["url"] in floors):
                raise ValueError(f"Merge duplicate reviews for {key}: {row['url']}")
            accounts.add(account)
            floors.add(row["url"])
            rows.append(dict(row, platform=platform, recent=row["date"] >= start))
        rows.sort(key=lambda r: r["date"], reverse=True)
        models.append(dict(model, reviews=rows, all=summarize(rows),
                           recent=summarize(r for r in rows if r["recent"])))
    if not models:
        raise ValueError("No models in catalog")
    return dict(models=models, as_of=snapshot.isoformat(), start=start, labels=LABELS,
                rules=RULES, note=NOTE, minVotes=MIN_VOTES)


def md(text):
    return re.sub(r"([\\\[\]_*`<>|])", r"\\\1", text)


def summary_table(data):
    lines = ["| 模型 | 记录 | 好评 / 差评 | 有褒有贬 | 版本待核 | 评级 | 官方权重 |",
             "|---|---:|---:|---:|---:|---|---|"]
    for model in data["models"]:
        stats = model["all"]
        rating = "暂不定级" if stats["rate"] is None else f"{stats['label']} {stats['rate']}%"
        weights = f"[模型卡](https://huggingface.co/{model['weights']})" if "weights" in model else "—"
        lines.append(f"| [{md(model['name'])}]({SITE}#{model['id']}) | {len(model['reviews'])} "
                     f"| {stats['positive']} / {stats['negative']} "
                     f"| {stats['mixed']} | {stats['unverified']} | {rating} | {weights} |")
    return "\n".join(lines)


def markdown(data):
    blocks = ["# 模型口碑 · 社区评论", f"[交互筛选]({SITE}) · [原始数据](catalog.json) · "
              f"[返回 AgentProbe](../README.md) · 快照 {data['as_of']}",
              "[每日采集与审核](collection.md) · [候选池](https://github.com/Ben3892/AgentProbe/tree/review-inbox) · [运行记录](https://github.com/Ben3892/AgentProbe/actions/workflows/community-reviews.yml)",
              NOTE, f"少于 {MIN_VOTES} 条明确好评或差评的版本只展示评论和条数。",
              summary_table(data), "## 怎么读这些评价", RULES,
              "这是 AgentProbe 的小样本分级。帖子标题和正文用于识别版本，未独立核验后端路由。"
              "论坛点赞、跑分和本站脚本回放不计入。引号内保留原文，其他内容是中文转述。"
              "链接指向原帖、楼层或 Reddit 讨论串，可按账号查找回复。",
              "2026-12-28 扩充时以模型版本名搭配「使用」「体验」「编程」「项目」等检索公开帖子，"
              "保留任务、渠道和作者后续补充。早期样本也包含定向查找的失败案例。"
              "收录范围受搜索结果影响，未遍历全部楼层。跨模型比较按涉及的版本分别记录，网页可展开同帖对照。"]
    for model in data["models"]:
        blocks.extend(["## " + md(model["name"]), md(model["brief"])])
        for row in model["reviews"]:
            platform = row["platform"]
            if platform == "LINUX DO":
                platform += " #" + row["url"].split("/")[-1]
            blocks.append(f"**{LABELS[row['verdict']]} · {md(row['task'])}**\n"
                          f"[{md(row['author'])} · {platform}]({row['url']}) · {row['date']}")
            if "quote" in row:
                blocks.append(f"> 「{md(row['quote'])}」")
            blocks.append(md(row["summary"]))
    blocks.extend(["## 更新方法", "编辑 [catalog.json](catalog.json) 的快照日期、模型简介和评论。"
                   "如有可核验的官方权重，可在模型的 `weights` 字段填入 Hugging Face 的 `组织名/仓库名`。"
                   "每条都应有作者、发帖日期、任务、原帖链接、转述和倾向，可选一小段原文。"
                   "以具体使用经历为主，保留反例和后续更正。正负倾向用 `positive`、`negative`，"
                   "难以归类用 `mixed`，版本不确定用 `unverified`。",
                   "在仓库根目录运行 `python3 build.py` 更新两个 README 和 [独立网页](../web/reviews.html)，"
                   "再运行 `python3 -m unittest`。发布时将该 HTML 同步至个人站的 `agentprobe/reviews/index.html`。"])
    return "\n\n".join(blocks) + "\n"


def build(root: Path):
    folder = root / "reviews"
    ignored = folder / "ignored.json"
    data = prepare(audit.loads((folder / "catalog.json").read_bytes()),
                   audit.ignored_posts(ignored) if ignored.exists() else ())
    payload = json.dumps(data, ensure_ascii=False, separators=(",", ":")).replace("<", r"\u003c")
    template = (root / "web/reviews.template.html").read_text(encoding="utf8")
    readme = (root / "README.md").read_text(encoding="utf8")
    if (template.count("__CATALOG__") != 1 or readme.count(START) != 1
            or readme.count(END) != 1 or readme.index(END) < readme.index(START)):
        raise ValueError("Missing or duplicate build markers")
    count = sum(len(m["reviews"]) for m in data["models"])
    intro = (f"\n快照 {data['as_of']} · {len(data['models'])} 个版本 · {count} 条记录 · "
             f"[浏览评论与原帖](reviews/) · [在线筛选]({SITE}) · [离线页面](web/reviews.html)\n\n"
             f"{NOTE}少于 {MIN_VOTES} 条明确好评或差评的版本暂不定级。\n\n")
    updated = readme.partition(START)[0] + START + intro + summary_table(data) + "\n" + END + readme.partition(END)[2]
    (root / "web/reviews.html").write_text(template.replace("__CATALOG__", payload), encoding="utf8")
    (folder / "README.md").write_text(markdown(data), encoding="utf8")
    (root / "README.md").write_text(updated, encoding="utf8")
