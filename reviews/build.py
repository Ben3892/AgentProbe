"""Build the community catalog separately from AgentProbe trace scores."""
import json
import re
from collections import Counter
from datetime import date, timedelta
from pathlib import Path

from . import ability, audit
from .intake import TASK_LABELS, classify_tasks, detect_language, digest

CORE_TASKS = ("coding", "agent", "research", "design")
ALL_TASKS = (*CORE_TASKS, "other")

SITE = "https://ben3892.github.io/agentprobe/reviews/"
LABELS = {"positive": "好评", "negative": "差评", "mixed": "有褒有贬", "unverified": "版本待核"}
MIN_VOTES = 30
RULES = (
    "每个平台的同一账号对同一版本只收一条，合并追评。好评率为好评数除以好评与差评之和，"
    "百分比向下取整。有褒有贬、版本待核的记录只展示。近 7 天含快照当天，按原帖日期统计。"
    f"少于 {MIN_VOTES} 条明确好评或差评时只展示条数，口碑暂不定级。30 至 99 条为初步评价。"
    "好评率 80% 起为好评，70% 起为多半好评，40% 起为褒贬不一，20% 起为多半差评，其余为差评。"
    "至少 100 条且达到 80% 或低于 20% 时分别为特别好评、特别差评。"
    "至少 500 条且达到 95% 或低于 5% 时分别为好评如潮、差评如潮。"
)
NOTE = ("选取公开社区的实际使用反馈，按作者对该次体验的态度标注。"
        "样本包含工具、服务渠道和订阅额度的影响，不能代表全站用户或模型能力排名。"
        "收录官方模型卡的版本附权重链接，使用许可请查阅原卡。未附链接的版本未作开放性判断。")
GUIDE_NOTE = ("任务建议来自社区个案，未做统一环境对测。每款选两例展示用户报告的成果和局限。"
              "建议不计票，也不改变口碑分级。")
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
    if re.fullmatch(r"https://huggingface\.co/[A-Za-z0-9_-]+/[A-Za-z0-9][A-Za-z0-9_.-]*/discussions/[1-9]\d*(?:#[0-9a-f]{24})?", url):
        return "Hugging Face"
    raise ValueError(f"Expected a direct forum URL: {url}")


def require_text(record, keys):
    for key in keys:
        value = record.get(key)
        if not isinstance(value, str) or not value or value != value.strip() or len(value.splitlines()) != 1:
            raise ValueError(f"Missing or invalid {key}: {value!r}")


def validate_guide(guide, rows):
    """Only link examples from the same model with attributable version-specific feedback."""
    if not isinstance(guide, dict) or set(guide) != {"role", "success", "limit", "check"}:
        raise ValueError("Invalid task guide")
    require_text(guide, ("role", "check"))
    used = set()
    for field in ("success", "limit"):
        case = guide[field]
        if not isinstance(case, dict) or set(case) != {"text", "url", "author"}:
            raise ValueError("Invalid guide case")
        require_text(case, ("text", "url", "author"))
        allowed = ("positive", "mixed") if field == "success" else ("negative", "mixed")
        if case["url"] in used or not any(
                row["author"] == case["author"] and row["url"] == case["url"]
                and row["verdict"] in allowed for row in rows):
            raise ValueError("Guide example needs a distinct matching review for this version")
        used.add(case["url"])


def coverage_summary(rows, stats):
    """Compute transparent sample-size, platform/language bias, and threshold-gap metrics."""
    platforms = Counter(r["platform"] for r in rows)
    ordered = dict(platforms.most_common())
    total = len(rows)
    dom_platform, dom_count = platforms.most_common(1)[0] if platforms else (None, 0)
    dom_share = (dom_count * 100 // total) if total else 0
    languages = Counter(detect_language(r["platform"], r.get("quote", "")) for r in rows)
    zh, en = languages["zh"], languages["en"]
    tasks = Counter()
    for r in rows:
        for cat in classify_tasks(r["task"]):
            tasks[cat] += 1
    votes = stats["n"]
    dates = [r["date"] for r in rows]
    return dict(
        total=total,
        votes=votes,
        votes_gap_min=max(0, MIN_VOTES - votes),
        votes_gap_goal=max(0, ability.GOAL - votes),
        platforms=ordered,
        distinct_platforms=len(ordered),
        dominant_platform=dom_platform,
        dominant_share=dom_share,
        concentrated=(total > 0 and (dom_share >= 75 or len(ordered) < 2)),
        languages={"zh": zh, "en": en},
        zh_share=(zh * 100 // total) if total else 0,
        en_share=(en * 100 // total) if total else 0,
        tasks={k: tasks[k] for k in ALL_TASKS},
        distinct_tasks=sum(1 for k in CORE_TASKS if tasks[k] > 0),
        missing_tasks=[k for k in CORE_TASKS if tasks[k] == 0],
        date_span=[min(dates), max(dates)] if dates else None,
    )


def prepare(data, ignored=(), deferred=()):
    """Reject duplicates instead of silently choosing a vote."""
    if not isinstance(data, dict) or not isinstance(data.get("models"), list):
        raise ValueError("Invalid catalog")
    snapshot = audit.day(data.get("as_of"))
    start = (snapshot - timedelta(days=6)).isoformat()
    models, ids, names = [], set(), set()
    posts, audited, urls = set(), set(), set()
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
            if not isinstance(row, dict) or "case" in row:
                raise ValueError("Invalid catalog review or precomputed case")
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
            urls.add(row["url"])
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
        if "guide" in model:
            validate_guide(model["guide"], rows)
        profile = ability.assess(model.get("assessments", []), rows)
        public = {k: v for k, v in model.items() if k != "assessments"}
        rows.sort(key=lambda r: r["date"], reverse=True)
        all_stats = summarize(rows)
        models.append(dict(public, reviews=rows, ability=profile, all=all_stats,
                           recent=summarize(r for r in rows if r["recent"]),
                           coverage=coverage_summary(rows, all_stats)))
    if not models:
        raise ValueError("No models in catalog")
    if isinstance(deferred, dict):
        for key, record in deferred.items():
            if key in posts or key in ignored:
                raise ValueError("Conflicting deferred or merged candidate")
            if record["decision"] == "merge" and record["merged_into"] not in urls:
                raise ValueError("Merged candidate references a missing review")
    return dict(models=models, as_of=snapshot.isoformat(), start=start, labels=LABELS,
                facets=ability.FACETS, signals=ability.SIGNALS, levels=ability.LEVELS,
                taskLabels=TASK_LABELS, method=ability.METHOD, goal=ability.GOAL,
                rules=RULES, note=NOTE, guideNote=GUIDE_NOTE, minVotes=MIN_VOTES)


def md(text):
    return re.sub(r"([\\\[\]_*`<>|])", r"\\\1", text)


def summary_table(data):
    lines = ["| 模型 | 记录 | 好评 / 差评 | 有褒有贬 | 版本待核 | 口碑 | 能力初评 | 官方权重 |",
             "|---|---:|---:|---:|---:|---|---|---|"]
    for model in data["models"]:
        stats = model["all"]
        rating = "暂不定级" if stats["rate"] is None else f"{stats['label']} {stats['rate']}%"
        weights = f"[模型卡](https://huggingface.co/{model['weights']})" if "weights" in model else "—"
        lines.append(f"| [{md(model['name'])}]({SITE}#{model['id']}) | {len(model['reviews'])} "
                     f"| {stats['positive']} / {stats['negative']} "
                     f"| {stats['mixed']} | {stats['unverified']} | {rating} | {model['ability']['level'] or '待补证据'} | {weights} |")
    return "\n".join(lines)


def guide_table(data):
    focus = [m for m in data["models"] if "guide" in m]
    if not focus:
        return ""
    lines = ["### 按任务选模型", "", "每行展示一组用户报告的成果与局限。能力由 AI 按任务标注，未做统一环境复现。点击版本可筛选定级依据和五维表现。", "",
             "| 版本 | 能力初评 | 适合先试 | 有人做到了什么 | 哪一步可能卡住 |",
             "|---|---|---|---|---|"]
    for model in focus:
        guide = model["guide"]
        good, bad = guide["success"], guide["limit"]
        lines.append(f"| [{md(model['name'])}]({SITE}#{model['id']}) | {model['ability']['level'] or '待补证据'} | {md(guide['role'])} "
                     f"| [{md(good['text'])}]({good['url']}) | [{md(bad['text'])}]({bad['url']}) |")
    lines.extend(["", ability.METHOD, "", "　".join(f"**{k}** {v}" for k, v in ability.LEVELS.items())])
    return "\n".join(lines) + "\n\n"


def dimension_table(data):
    lines = ["### 五维任务证据", "", "依次为做到了 / 有得有失 / 遇到问题的案例数，— 表示未收录。"
             "点版本查看分项原帖。目标为每版 50–100 条明确评价，能力证据另外标注。", "",
             "| 版本 | " + " | ".join(ability.FACETS.values()) + " | 明确评价 |",
             "|---|" + "---:|" * (len(ability.FACETS) + 1)]
    for m in data["models"]:
        if not m["ability"]["count"]:
            continue
        cells = [" / ".join(map(str, counts.values())) if any(counts.values()) else "—"
                 for counts in m["ability"]["facets"].values()]
        lines.append(f"| [{md(m['name'])}]({SITE}#{m['id']}) | " + " | ".join(cells)
                     + f" | {m['all']['n']} / {ability.GOAL} |")
    return "\n".join(lines) + "\n\n"


def bias_table(data):
    lines = ["### 样本规模与来源偏差", "",
             f"口碑与能力评价均受样本量、社区来源和语言构成影响。单一来源占比 ≥ 75% 或不足 2 个独立来源时标出集中度提示；"
             f"口碑初评门槛为 {MIN_VOTES} 票明确正负评价，长期采样目标为 {ability.GOAL} 票。", "",
             "| 版本 | 总记录 / 有效票 | 距 30 / 50 票缺口 | 来源分布 | 来源集中度 | 中 / 英占比 | 覆盖核心任务 |",
             "|---|---:|---:|---|---|---:|---|"]
    for m in data["models"]:
        c = m["coverage"]
        plats = " · ".join(f"{k} {v}" for k, v in c["platforms"].items()) or "—"
        if c["distinct_platforms"] < 2:
            bias = f"单一来源（{c['dominant_platform']} 100%）" if c["dominant_platform"] else "无样本"
        elif c["concentrated"]:
            bias = f"偏集中（{c['dominant_platform']} {c['dominant_share']}%）"
        else:
            bias = f"{c['distinct_platforms']} 源分散（主源 {c['dominant_share']}%）"
        covered = [TASK_LABELS[k] for k in CORE_TASKS if c["tasks"][k] > 0]
        task_cell = f"{c['distinct_tasks']}/4（{'、'.join(covered)}）" if covered else "0/4"
        lines.append(
            f"| [{md(m['name'])}]({SITE}#{m['id']}) | {c['total']} / {c['votes']} "
            f"| {c['votes_gap_min']} / {c['votes_gap_goal']} | {md(plats)} | {md(bias)} "
            f"| {c['zh_share']}% / {c['en_share']}% | {md(task_cell)} |"
        )
    return "\n".join(lines) + "\n\n"


def markdown(data):
    blocks = ["# 模型能力与口碑 · 社区评论", f"[交互筛选]({SITE}) · [原始数据](catalog.json) · "
              f"[返回 AgentProbe](../README.md) · 快照 {data['as_of']}",
              "[每日采集与审核](collection.md) · [候选池](https://github.com/Ben3892/AgentProbe/tree/review-inbox) · [运行记录](https://github.com/Ben3892/AgentProbe/actions/workflows/community-reviews.yml)",
              NOTE, f"少于 {MIN_VOTES} 条明确好评或差评的版本暂不定口碑等级。",
              guide_table(data) + dimension_table(data) + "### 各版本口碑\n\n" + summary_table(data) + "\n\n" + bias_table(data).rstrip(), "## 怎么读这些评价", RULES,
              "这是 AgentProbe 的小样本分级。帖子标题和正文用于识别版本，未独立核验后端路由。"
              "论坛点赞、跑分和本站脚本回放不计入。引号内保留原文，其他内容是中文转述。"
              "链接指向原帖、楼层或 Reddit 讨论串，可按账号查找回复。",
              "2026-12-31 补充的五款模型案例由 AI 逐帖阅读 LINUX DO 和 Reddit 后转述。"
              "明确限定版本的主题内，直接回应同一模型的评论按主题归类。区分不清的版本只作线索。"
              "相同作者的跨模型对照可出现在多个版本下。候选池的自动倾向标签不参与计票。",
              "2026-12-28 扩充时以模型版本名搭配「使用」「体验」「编程」「项目」等检索公开帖子，"
              "保留任务、渠道和作者后续补充。早期样本也包含定向查找的失败案例。"
              "收录范围受搜索结果影响，未遍历全部楼层。跨模型比较按涉及的版本分别记录，网页可展开同帖对照。"]
    for model in data["models"]:
        blocks.extend(["## " + md(model["name"]), md(model["brief"])])
        if "guide" in model:
            blocks.append("**建议验收方式**　" + md(model["guide"]["check"]))
        for row in model["reviews"]:
            platform = row["platform"]
            if platform == "LINUX DO":
                platform += " #" + row["url"].split("/")[-1]
            blocks.append(f"**{LABELS[row['verdict']]} · {md(row['task'])}**\n"
                          f"[{md(row['author'])} · {platform}]({row['url']}) · {row['date']}")
            if "quote" in row:
                blocks.append(f"> 「{md(row['quote'])}」")
            blocks.append(md(row["summary"]))
            if "case" in row:
                case = row["case"]
                marks = " · ".join(ability.FACETS[k] + " " + ability.SIGNALS[v] for k, v in case["facets"].items())
                level = "单例 " + case["tier"] if case.get("tier") else "观察"
                blocks.append(f"*{level} · {marks}*　{md(case['basis'])}" + md(case.get("validation", "")))
    blocks.extend(["## 更新方法", "编辑 [catalog.json](catalog.json) 的快照日期、模型简介和评论。"
                   "如有可核验的官方权重，可在模型的 `weights` 字段填入 Hugging Face 的 `组织名/仓库名`。"
                   "每条都应有作者、发帖日期、任务、原帖链接、转述和倾向，可选一小段原文。"
                   "以具体使用经历为主，保留反例和后续更正。正负倾向用 `positive`、`negative`，"
                   "难以归类用 `mixed`，版本不确定用 `unverified`。",
                   "能力案例按[五维证据说明](collection.md#五维证据与口碑)关联已有评论，不能直接填写总等级。",
                   "在仓库根目录运行 `python3 build.py` 更新两个 README 和 [独立网页](../web/reviews.html)，"
                   "再运行 `python3 -m unittest`。发布时将该 HTML 同步至个人站的 `agentprobe/reviews/index.html`。"])
    return "\n\n".join(blocks) + "\n"


def build(root: Path):
    folder = root / "reviews"
    ignored = folder / "ignored.json"
    deferred = folder / "deferred.json"
    data = prepare(audit.loads((folder / "catalog.json").read_bytes()),
                   audit.ignored_posts(ignored) if ignored.exists() else (),
                   audit.deferred_posts(deferred) if deferred.exists() else ())
    payload = json.dumps(data, ensure_ascii=False, separators=(",", ":")).replace("<", r"\u003c")
    template = (root / "web/reviews.template.html").read_text(encoding="utf8")
    readme = (root / "README.md").read_text(encoding="utf8")
    if (template.count("__CATALOG__") != 1 or readme.count(START) != 1
            or readme.count(END) != 1 or readme.index(END) < readme.index(START)):
        raise ValueError("Missing or duplicate build markers")
    count = sum(len(m["reviews"]) for m in data["models"])
    intro = (f"\n快照 {data['as_of']} · {len(data['models'])} 个版本 · {count} 条记录 · "
             f"[浏览评论与原帖](reviews/) · [在线筛选]({SITE}) · [离线页面](web/reviews.html)\n\n"
             f"{NOTE}少于 {MIN_VOTES} 条明确好评或差评的版本暂不定口碑等级。\n\n")
    overview = guide_table(data)
    if overview:
        intro += overview + dimension_table(data) + "### 各版本口碑\n\n"
    updated = (readme.partition(START)[0] + START + intro + summary_table(data) + "\n\n"
               + bias_table(data).rstrip() + "\n" + END + readme.partition(END)[2])
    (root / "web/reviews.html").write_text(template.replace("__CATALOG__", payload), encoding="utf8")
    (folder / "README.md").write_text(markdown(data), encoding="utf8")
    (root / "README.md").write_text(updated, encoding="utf8")


if __name__ == "__main__":
    build(Path(__file__).resolve().parents[1])
