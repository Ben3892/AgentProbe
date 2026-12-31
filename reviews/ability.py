"""Infer the best corroborated task level from annotated community reports only."""
from itertools import combinations
from urllib.parse import urlsplit

FACETS = {"coding": "编程", "reasoning": "推理", "instructions": "指令遵循",
          "endurance": "长程执行", "reliability": "可靠性"}
SIGNALS = {"strength": "做到了", "mixed": "有得有失", "limit": "遇到问题"}
LEVELS = {
    "S": "能独立完成复杂项目或长程疑难任务，有外部验收记录",
    "A": "能承担主要开发工作，少量监督即可交付",
    "B": "能完成边界明确的功能或独立交付物",
    "C": "适合局部修改、辅助编码和拆好的子任务",
    "D": "简单任务也需反复纠正，仍难可靠交付",
}
METHOD = ("按用户报告的任务难度和介入程度初评。S 至 C 取至少两位作者在不同主题中"
          "达到或超过的最高档。单次出彩不升档。D 需要至少两位作者在不同主题中报告简单任务反复纠正"
          "仍失败，且没有 C 或以上的交付案例。证据不足就暂缓定级。五维记录每条评论中的具体表现，可跨维，不能相加或当作成功率。"
          "口碑票数不参与能力计算。")
GOAL = 50


def thread(row):
    """Canonical discussion key, independent of floor, slug, subreddit and reply ID."""
    url = urlsplit(row["url"])
    if url.hostname == "www.reddit.com":
        return ("reddit", url.path.split("/comments/")[1].split("/")[0])
    if url.hostname == "linux.do":
        return ("linux", url.path.split("/")[3])
    if url.hostname == "news.ycombinator.com":
        # HN permalinks identify comments, not their parents. Require the story ID.
        return ("hn", row["case"]["story"])
    return (url.hostname, url.path)


def corroborated(rows):
    return any(a["author"].casefold() != b["author"].casefold() and thread(a) != thread(b)
               for a, b in combinations(rows, 2))


def assess(notes, rows):
    """Attach validated notes to prepared copies. Never infer ability from sentiment."""
    if not isinstance(notes, list):
        raise ValueError("Expected a list of task assessments")
    index = {(r["url"], r["author"]): r for r in rows}
    counts = {k: dict.fromkeys(SIGNALS, 0) for k in FACETS}
    cases = []
    for note in notes:
        if not isinstance(note, dict) or set(note) - {"url", "author", "tier", "facets", "basis", "story", "validation"}:
            raise ValueError("Unexpected case fields")
        if any(not isinstance(note.get(k), str) or not note[k].strip() for k in ("url", "author", "basis")):
            raise ValueError("Expected attributed task and rationale")
        row = index.get((note["url"], note["author"]))
        if row is None or "case" in row or row["verdict"] == "unverified":
            raise ValueError("Expected one verified, same-version review per case")
        if row["platform"] == "Hacker News" and not (type(note.get("story")) is int and note["story"] > 0):
            raise ValueError("Missing HN story ID")
        tier, facets = note.get("tier"), note.get("facets")
        if tier not in (*LEVELS, None) or not isinstance(facets, dict) or not facets:
            raise ValueError("Invalid task tier or empty evidence")
        if tier in ("S", "A") and (not isinstance(note.get("validation"), str) or not note["validation"].strip()):
            raise ValueError("Specify delivery, supervision and acceptance for upper tiers")
        if tier == "D" and facets.get("reliability") != "limit":
            raise ValueError("D requires repeated basic delivery failures")
        if tier in ("S", "A", "B", "C") and "strength" not in facets.values():
            raise ValueError("Claimed result lacks a demonstrated strength")
        for key, signal in facets.items():
            if key not in FACETS or signal not in tuple(SIGNALS):
                raise ValueError("Unknown ability dimension or signal")
            counts[key][signal] += 1
        row["case"] = {k: v for k, v in note.items() if k not in ("url", "author")}
        cases.append(row)

    level, support = None, []
    for tier in LEVELS:
        if tier == "D" and support:
            break
        support.extend(r for r in cases if r["case"].get("tier") == tier)
        if corroborated(support):
            level = tier
            for row in support:
                row["case"]["supports"] = True
            break
    return dict(level=level, count=len(cases), support=len(support) if level else 0, facets=counts)
