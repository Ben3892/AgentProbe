"""Collect links for human review; always leave the published catalog untouched."""
import argparse
from collections import Counter
from datetime import date, datetime, timedelta, timezone
import json
import os
from pathlib import Path
from urllib.error import HTTPError
from urllib.parse import urlencode

from . import ability, audit, huggingface, sources, v2ex
from .build import md, prepare, summarize
from .intake import candidate, compile_names, digest, group, identity

ROOT = Path(__file__).resolve().parent
LANES = {"experience": "第一人称体验待核", "engineering": "工程问题", "service": "服务与渠道",
         "attribution": "版本或比较对象待核", "context": "其他讨论"}


def read(path):
    return path.read_text(encoding="utf8")


def save(path, obj):
    path.write_text(json.dumps(obj, ensure_ascii=False, indent=2) + "\n", encoding="utf8")


def feeds(watch, patterns, *, today=None, previous=None):
    gh = os.getenv("GH_TOKEN")
    v2 = v2ex.resolve_token()
    today_str = today.isoformat() if isinstance(today, date) else None
    return {
        "GitHub Issues": lambda d, s: sources.issues(watch, d, s, gh),
        "GitHub Discussions": (lambda d, s: sources.discussions(watch, d, s, gh)) if gh else None,
        "Hacker News": lambda d, s: sources.hn(watch, d, s, patterns),
        "Hugging Face": lambda d, s: huggingface.feed(watch, d, s, patterns, today=today_str),
        "V2EX": (lambda d, s: sources.v2ex(watch, d, s, v2, patterns, previous=previous)) if v2 else None,
    }


def collect(today, previous, watch, catalog, ignored, connectors=None):
    """Keep 90 days in the current snapshot. Resume each successful feed independently."""
    if previous and previous.get("schema") != 1:
        raise ValueError("Unrecognized prior snapshot")
    patterns = compile_names(watch)
    v2_patterns = v2ex.compile_v2ex_patterns(watch)
    if set(patterns) != {m["id"] for m in catalog["models"]}:
        raise ValueError("Update watchlist.json and catalog.json together")
    if connectors is None:
        connectors = feeds(watch, patterns, today=today, previous=previous)
    cutoff = (today - timedelta(days=89)).isoformat()
    cursors = previous.get("cursors", {}).copy()
    known = {r["url"] for m in catalog["models"] for r in m["reviews"]}
    reviewed = {(r["platform"], identity(r["platform"], r["author"]), m["id"])
                for m in catalog["models"] for r in m["reviews"]}
    rows = {r["id"]: r for r in previous.get("rows", []) if r["day"] >= cutoff}
    old = set(rows)
    stats = {}
    for name, feed in connectors.items():
        start = (date.fromisoformat(cursors[name]) - timedelta(days=2) if name in cursors
                 else today - timedelta(days=29))
        # Backfill newly searchable aliases once. Only mark the revision on success.
        revision = None
        if name in ("Hacker News", "GitHub Issues"):
            revision = digest("aliases-v1", *sources.search_terms(watch),
                              *(watch["repositories"] if name == "GitHub Issues" else []))
            if previous.get("sources", {}).get(name, {}).get("revision") != revision:
                start = min(start, today - timedelta(days=29))
        since = max(cutoff, start.isoformat())
        info = stats[name] = dict(since=since, queries=0, scanned=0, matched=0, capped=0,
                                  errors=[], status="skipped")
        if feed is None:
            if name == "V2EX":
                info["reason"] = "skipped_missing_token"
                prior_resume = v2ex.extract_resume_from_previous(previous)
                if prior_resume.in_progress or prior_resume.topic_watermarks or prior_resume.node_watermarks:
                    info["resume"] = prior_resume.to_dict()
            continue
        try:
            for post in feed(since, info):
                info["scanned"] += 1
                if not since <= post["day"] <= today.isoformat():
                    continue
                key = digest(post["source"], post["url"])
                rows.pop(key, None)  # latest edit wins, even when the model name was removed
                if isinstance(post.get("row"), dict):
                    result = post["row"]
                elif isinstance(post.get("record"), dict):
                    rec = post["record"]
                    result = dict(
                        id=rec["candidate_id"],
                        source=rec["source"],
                        url=rec["url"],
                        day=rec["day"],
                        account=rec["account"],
                        models=rec["models"],
                        lane=rec["lane"],
                        explicit=(bool(rec["version_confirmed"] and len(rec["models"]) == 1)
                                  if rec["lane"] == "experience" else bool(rec["text_explicit"])),
                        fingerprint=rec["fingerprint"],
                        first_hand=rec["first_hand"],
                        service=rec["service"],
                        sentiment=rec["sentiment"],
                        tasks=rec["tasks"],
                        tags=rec["tags"],
                    )
                elif post["source"] == "V2EX":
                    result = v2ex.v2ex_candidate(post, v2_patterns)
                else:
                    result = candidate(post, patterns)
                if result:
                    rows[key] = result
                    info["matched"] += 1
        except (OSError, ValueError, KeyError, TypeError, IndexError) as exc:
            # Never include remote bodies, tokens or request payloads in logs/artifacts.
            info["errors"].append(f"HTTP {exc.code}" if isinstance(exc, HTTPError) else type(exc).__name__)
        if info["errors"]:
            info["status"] = "partial" if info["queries"] else "failed"
        else:
            info["status"] = "ok"
            cursors[name] = today.isoformat()
            if revision:
                info["revision"] = revision

    unique, fingerprints = {}, set()
    excluded = duplicates = 0
    for row in sorted(rows.values(), key=lambda r: (r["day"], r["url"])):
        if (row["id"] in ignored or row["url"] in known
                or (len(row["models"]) == 1 and (row["source"], row["account"], row["models"][0]) in reviewed)):
            excluded += 1
            continue
        key = (row["source"], row["fingerprint"], tuple(row["models"]))
        if key in fingerprints:
            duplicates += 1
            continue
        fingerprints.add(key)
        unique[row["id"]] = row

    return dict(schema=1, day=today.isoformat(), sources=stats, cursors=cursors,
                added=len(set(unique) - old), duplicates=duplicates, excluded=excluded,
                rows=list(unique.values()))


def shortlist(groups):
    return [b[0] for b in groups if b[0]["lane"] == "experience"
            and b[0]["tasks"] and b[0]["sentiment"] in ("negative", "positive")]


def confirm_priority(rows, check=sources.confirm_hn):
    results = {}
    failures = 0
    for row in shortlist(group(rows)):
        if row["source"] != "Hacker News":
            continue
        if len(results) >= 50 or failures >= 3:
            break
        try:
            results[row["id"]] = check(row)
            failures = 0
        except (OSError, ValueError, TypeError, KeyError, OverflowError):
            results[row["id"]] = "unavailable"
            failures += 1
    return results


def report(state, catalog, run):
    rows = state["rows"]
    groups = group(rows)
    counts = Counter(b[0]["lane"] for b in groups)
    summary = ["# AgentProbe · 社区评论候选池", "",
               f'{state["day"]} UTC · 新增 {state["added"]} 条 · 合并同文 {state["duplicates"]} 条 · '
               f'已处理 {state["excluded"]} 条 · 当前 {len(rows)} 个链接，归为 {len(groups)} 组', "",
               f'**{counts["experience"]} 组第一人称体验待核**。自动标签仅供查找，所有候选均未计票。', "",
               "[审核说明](https://github.com/Ben3892/AgentProbe/blob/main/reviews/collection.md) · "
               "[滚动周报](weekly.md) · [行为线索](probes.json) · [快照](state.json)" +
               (f" · [运行记录]({run})" if run else ""), "",
               "| 来源 | 从何日检索 | 状态 | 查询 | 读取 | 命中 | 触及上限 |",
               "|---|---|---|---:|---:|---:|---:|"]
    for name, info in state["sources"].items():
        status = info["status"] + " " + " ".join(info["errors"])
        summary.append(f'| {name} | {info["since"]} | {status} | {info["queries"]} | '
                       f'{info["scanned"]} | {info["matched"]} | {info["capped"]} |')
    summary += ["", "读取和命中按去重前的帖子与回复统计。触及上限说明只读取了部分结果。"
                "skipped 表示未配置，partial 或 failed 表示有请求失败。"]
    priority = shortlist(groups)
    checks = state.get("checks", {})
    labels = {"matched": "一致", "changed": "正文有差异", "mismatch": "元数据不符",
              "missing": "不可用", "unavailable": "请求失败", "unchecked": "未查"}
    matched = sum(status == "matched" for status in checks.values())
    summary += ["", f"有任务且有正负倾向的体验共 {len(priority)} 组。Hacker News 官方接口复查了 "
                f"{len(checks)} 条，其中 {matched} 条作者、日期、编号与清洗后正文均一致。倾向仍需人工判断。"]
    lines = summary.copy()
    if priority:
        lines += ["", "## 优先审核", "", "按每组最新一条筛选，最多列出 50 组，已复查一致的排在前面。"
                  "本表是下方体验组的子集。初筛会漏掉含蓄、讽刺或褒贬并存的评价。", "",
                  "| 版本 | 任务 | 倾向初筛 | 官方接口复查 | 原帖 | 编号 |", "|---|---|---|---|---|---|"]
        priority.sort(key=lambda r: checks.get(r["id"]) != "matched")
        for row in priority[:50]:
            status = labels[checks.get(row["id"], "unchecked")]
            lines.append(f'| {row["models"][0]} | {", ".join(row["tasks"])} | {row["sentiment"]} | '
                         f'{status} | [{row["source"]} · {row["day"]}]({row["url"]}) | {row["id"]} |')
    lines.extend(["", "## 重点版本补样", "", "下列链接打开英文检索页，需阅读原帖。每版先收集 50 条明确评价。"
                  "案例数单独统计，含有褒有贬的任务报告。", "",
                  "| 版本 | 明确评价 | 待补 | 已标任务案例 | 第一人称待核组 | 手动检索 |", "|---|---:|---:|---:|---:|---|"])
    for model in catalog["models"]:
        if "guide" not in model:
            continue
        votes = model["all"]["n"]
        pending = sum(b[0]["lane"] == "experience" and b[0]["models"] == [model["id"]] for b in groups)
        query = urlencode({"q": '"' + model["name"] + '"', "sort": "new", "type": "comments"})
        lines.append(f'| {md(model["name"])} | {votes} | {max(0, ability.GOAL - votes)} | '
                     f'{model["ability"]["count"]} | {pending} | [Reddit 回复](https://www.reddit.com/search/?{query}) |')
    for lane, label in LANES.items():
        lines += ["", f"## {label} · {counts[lane]} 组"]
        if not counts[lane]:
            continue
        lines += ["", "| 日期 | 版本线索 | 任务与行为 | 倾向初筛 | 原帖与追评 | 编号 |",
                  "|---|---|---|---|---|---|"]
        for bucket in groups:
            row = bucket[0]
            if row["lane"] != lane:
                continue
            tags = ", ".join(row["tasks"] + row["tags"]) or "—"
            links = " ".join(f'[{r["source"]}]({r["url"]})' for r in bucket)
            lines.append(f'| {row["day"]} | {", ".join(row["models"])} | {tags} | '
                         f'{row["sentiment"]} | {links} | {row["id"]} |')

    end = date.fromisoformat(state["day"])
    week, last, month = [(end - timedelta(days=n)).isoformat() for n in (6, 13, 29)]
    weekly = [f'# 社区周报 · {week} 至 {state["day"]} UTC', "",
              f'按原帖日期统计。正式选集截至 {catalog["as_of"]}。前两列是待核体验组数，其余列仅统计已审核记录。'
              "同账号多条体验按最近一条归周，跨周移动会改变上周数。", "",
              "| 版本 | 本周待核 | 上周待核 | 近 7 天好 / 差 | 近 30 天好 / 差 | 近 30 天评级 | 累计有效票 |",
              "|---|---:|---:|---:|---:|---|---:|"]
    for model in catalog["models"]:
        days = [b[0]["day"] for b in groups if b[0]["lane"] == "experience" and b[0]["models"] == [model["id"]]]
        current, prior = sum(d >= week for d in days), sum(last <= d < week for d in days)
        short, long = [summarize(r for r in model["reviews"] if since <= r["date"] <= state["day"])
                       for since in (week, month)]
        rating = long["label"] + (f' {long["rate"]}%' if long["rate"] is not None else "")
        weekly.append(f'| {md(model["name"])} | {current} | {prior} | {short["positive"]} / {short["negative"]} | '
                      f'{long["positive"]} / {long["negative"]} | {rating} | {model["all"]["n"]} |')
    for key, name in [("tasks", "任务"), ("tags", "行为")]:
        tally = Counter(tag for b in groups if b[0]["day"] >= week for tag in b[0][key])
        weekly += ["", f"## 本周所有候选组的{name}标签", "",
                   " · ".join(f"{t} {n}" for t, n in tally.most_common()) or "暂无命中"]
    probes = [dict(post=r["url"], versions=r["models"], tags=r["tags"], status="unverified")
              for r in rows if r["tags"] and r["lane"] in ("experience", "engineering")]
    return "\n".join(lines) + "\n", "\n".join(weekly) + "\n", probes, "\n".join(summary)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--previous", type=Path)
    parser.add_argument("--out", type=Path, default=Path("build/inbox"))
    args = parser.parse_args()
    previous = json.loads(read(args.previous)) if args.previous else {}
    watch = json.loads(read(ROOT / "watchlist.json"))
    ignored = audit.ignored_posts(ROOT / "ignored.json")
    catalog = prepare(audit.loads((ROOT / "catalog.json").read_bytes()), ignored)
    state = collect(datetime.now(timezone.utc).date(), previous, watch, catalog, ignored)
    state["checks"] = confirm_priority(state["rows"])
    run = os.getenv("GITHUB_RUN_ID", "")
    url = f"https://github.com/Ben3892/AgentProbe/actions/runs/{run}" if run.isdigit() else ""
    inbox, weekly, probes, summary = report(state, catalog, url)
    args.out.mkdir(exist_ok=True, parents=True)
    save(args.out / "state.json", state)
    save(args.out / "probes.json", probes)
    (args.out / "README.md").write_text(inbox, encoding="utf8")
    (args.out / "weekly.md").write_text(weekly, encoding="utf8")
    print(summary)
    if os.getenv("GITHUB_STEP_SUMMARY"):
        with open(os.environ["GITHUB_STEP_SUMMARY"], "a", encoding="utf8") as stream:
            print(summary, file=stream)
    if not any(i["status"] in ("ok", "partial") for i in state["sources"].values()):
        raise SystemExit("No source succeeded, keeping the previous inbox")


if __name__ == "__main__":
    main()
