"""Full-funnel review coverage diagnostics, context verification, and priority ranking."""
import argparse
from collections import Counter, defaultdict
from datetime import date, datetime, timedelta, timezone
import json
from pathlib import Path
import re
import time
from urllib.error import HTTPError, URLError
from urllib.request import HTTPRedirectHandler, Request, build_opener

from . import ability, audit
from .build import ALL_TASKS, CORE_TASKS, MIN_VOTES, coverage_summary, prepare, source as catalog_source
from .collect import ROOT, shortlist
from .intake import (
    TASK_LABELS,
    assess_context_attribution,
    classify_tasks,
    detect_language,
    digest,
    group,
    identity,
    plain,
)

class _NoRedirect(HTTPRedirectHandler):
    def redirect_request(self, *args, **kwargs):
        return None


def fetch_json(url, *, token=None, retries=3, pause=time.sleep):
    """Bounded read-only JSON fetcher with transient SSL/rate-limit retries."""
    headers = {"User-Agent": "AgentProbe-reviews/1.0 (+https://github.com/Ben3892/AgentProbe)"}
    if token:
        headers["Authorization"] = "Bearer " + token
    req = Request(url, headers=headers)
    for attempt in range(retries):
        try:
            with build_opener(_NoRedirect).open(req, timeout=15) as resp:
                return json.loads(resp.read(8_000_000).decode("utf8"))
        except HTTPError as exc:
            if attempt + 1 >= retries or exc.code not in (429, 502, 503, 504):
                raise
            wait = min(int(exc.headers.get("Retry-After", str(2 ** attempt))), 30)
            pause(wait)
        except (URLError, TimeoutError, OSError):
            if attempt + 1 >= retries:
                raise
            pause(1.5 * (attempt + 1))


def fetch_hn_context(url, *, row=None, patterns=None, fetch=fetch_json, max_depth=8):
    """Fetch a Hacker News item and walk its parent chain up to the root story."""
    match = re.fullmatch(r"https://news\.ycombinator\.com/item\?id=([1-9]\d*)", url or "")
    if not match:
        raise ValueError(f"Expected Hacker News item URL: {url}")
    item_id = match.group(1)
    item = fetch(f"https://hacker-news.firebaseio.com/v0/item/{item_id}.json")
    if not item or item.get("deleted") or item.get("dead"):
        return dict(url=url, item_id=int(item_id), status="missing", item=item,
                    parents=[], story=None, story_id=None, story_title="",
                    check="missing", attribution=None)

    parents = []
    story = item if item.get("type") == "story" else None
    cursor = item.get("parent")
    depth = 0
    seen = {int(item_id)}
    while cursor and depth < max_depth and cursor not in seen:
        seen.add(cursor)
        parent = fetch(f"https://hacker-news.firebaseio.com/v0/item/{cursor}.json")
        if not parent:
            break
        if parent.get("type") == "story":
            story = parent
            break
        parents.append(parent)
        cursor = parent.get("parent")
        depth += 1

    day = datetime.fromtimestamp(item["time"], timezone.utc).date().isoformat() if item.get("time") else None
    body_text = item.get("text") or item.get("title") or ""
    body_clean = plain(body_text)
    check = "unchecked"
    if row is not None:
        if (str(item.get("id")) != item_id or item.get("type") not in ("comment", "story")
                or not item.get("by") or identity("Hacker News", item["by"]) != row["account"]
                or day != row["day"]):
            check = "mismatch"
        elif digest(plain(item.get("text")).casefold()) != row["fingerprint"]:
            check = "changed"
        else:
            check = "matched"

    story_title = (story or {}).get("title") or ""
    story_text = (story or {}).get("text") or ""
    story_id = (story or {}).get("id")
    parent_texts = [p.get("text") or "" for p in parents]
    if story_text and story is not item:
        parent_texts.append(story_text)
    attribution = (assess_context_attribution(body_text, parent_texts, story_title, patterns)
                   if patterns else None)
    return dict(
        url=url,
        item_id=int(item_id),
        status="ok",
        author=item.get("by"),
        day=day,
        type=item.get("type"),
        body_clean=body_clean,
        parents=[dict(id=p.get("id"), by=p.get("by"), text=plain(p.get("text"))) for p in parents],
        story_id=story_id,
        story_title=story_title,
        story_url=(story or {}).get("url") or "",
        story_text_clean=plain(story_text),
        check=check,
        attribution=attribution,
    )


def fetch_github_context(url, *, patterns=None, fetch=fetch_json, token=None):
    """Fetch a GitHub issue or issue-comment together with its parent issue context."""
    match = re.fullmatch(
        r"https://github\.com/([\w.-]+/[\w.-]+)/issues/([1-9]\d*)(?:#issuecomment-([1-9]\d*))?",
        url or "",
    )
    if not match:
        raise ValueError(f"Expected GitHub issue URL: {url}")
    repo, issue_no, comment_id = match.groups()
    api = f"https://api.github.com/repos/{repo}"
    issue = fetch(f"{api}/issues/{issue_no}", token=token)
    comment = fetch(f"{api}/issues/comments/{comment_id}", token=token) if comment_id else None
    target = comment or issue
    user = (target.get("user") or {}).get("login")
    body = target.get("body") or ""
    parent_texts = [issue.get("body") or ""] if comment else []
    title = issue.get("title") or ""
    attribution = (assess_context_attribution(body, parent_texts, title, patterns)
                   if patterns else None)
    return dict(
        url=url,
        repo=repo,
        issue_number=int(issue_no),
        comment_id=int(comment_id) if comment_id else None,
        author=user,
        day=(target.get("created_at") or "")[:10],
        title=title,
        body_clean=plain(body),
        issue_body_clean=plain(issue.get("body") or ""),
        attribution=attribution,
    )


def stratified_sample(groups, *, exclude_ids=(), per_stratum=1, max_total=None):
    """Deterministically sample candidate groups stratified by source/model/task/sentiment."""
    excluded = set(exclude_ids)
    strata = defaultdict(list)
    for bucket in groups:
        lead = bucket[0]
        if lead["id"] in excluded:
            continue
        model = lead["models"][0] if len(lead["models"]) == 1 else "_multi"
        primary_task = sorted(lead["tasks"])[0] if lead["tasks"] else "other"
        key = (lead["source"], model, primary_task, lead["sentiment"])
        strata[key].append(bucket)

    selected = []
    # Round-robin across strata sorted by stratum key so smaller/undercovered strata are included.
    ordered_keys = sorted(strata)
    for key in ordered_keys:
        strata[key].sort(key=lambda b: (b[0]["day"], b[0]["id"]), reverse=True)
    for idx in range(per_stratum):
        for key in ordered_keys:
            buckets = strata[key]
            if idx < len(buckets):
                selected.append(dict(stratum=dict(source=key[0], model=key[1],
                                                  task=key[2], sentiment=key[3]),
                                     bucket=buckets[idx]))
                if max_total is not None and len(selected) >= max_total:
                    return selected
    return selected


def _date_window(day_str, ref_day):
    delta = (ref_day - date.fromisoformat(day_str)).days
    if delta <= 6:
        return "last_7d"
    if delta <= 29:
        return "last_30d"
    return "older_than_30d"


def _review_id(review):
    return digest(catalog_source(review["url"]), review["url"])


def analyze(raw_catalog, state, *, ignored=(), deferred=(), probes=(), watch=None):
    """Produce a reproducible 5-dimension full-funnel report and priority queue."""
    ignored_map = ignored if isinstance(ignored, dict) else dict.fromkeys(ignored)
    deferred_map = deferred if isinstance(deferred, dict) else {}
    prepared = prepare(raw_catalog, ignored_map, deferred_map)

    rows = state.get("rows", []) if state else []
    checks = state.get("checks", {}) if state else {}
    sources_meta = state.get("sources", {}) if state else {}
    snapshot_day = state.get("day") if state else prepared["as_of"]
    ref_day = date.fromisoformat(max(snapshot_day, prepared["as_of"]))

    groups = group(rows)
    exp_groups = [b for b in groups if b[0]["lane"] == "experience"]
    prio54_leads = shortlist(groups)
    prio54_ids = {r["id"] for r in prio54_leads}

    # Index catalog reviews and audit status by model and candidate_id.
    raw_by_id = {m["id"]: m for m in raw_catalog["models"]}
    catalog_ids = set()
    catalog_accounts_by_model = defaultdict(set)
    for m in prepared["models"]:
        for r in m["reviews"]:
            cid = digest(r["platform"], r["url"])
            catalog_ids.add(cid)
            catalog_accounts_by_model[m["id"]].add((r["platform"], identity(r["platform"], r["author"])))

    deferred_only_ids = {k for k, v in deferred_map.items() if v["decision"] == "defer"}
    merged_ids = {k for k, v in deferred_map.items() if v["decision"] == "merge"}
    resolved_ids = catalog_ids | set(ignored_map) | merged_ids

    def is_pending_row(r):
        if r["id"] in resolved_ids or r["id"] in deferred_only_ids:
            return False
        if len(r["models"]) == 1 and (r["source"], r["account"]) in catalog_accounts_by_model[r["models"][0]]:
            return False
        return True

    # Exclusion reason counts across inbox + decisions + catalog.
    exclusions = Counter()
    for r in rows:
        if not r["explicit"]:
            exclusions["no_explicit_version"] += 1
        elif len(r["models"]) > 1 or r["lane"] == "attribution":
            exclusions["multi_model_or_comparison"] += 1
        elif r["lane"] == "context":
            exclusions["news_or_non_first_hand"] += 1
        elif r["lane"] == "service":
            exclusions["service_or_quota"] += 1
        elif r["lane"] == "engineering":
            exclusions["engineering_only"] += 1
    extra_group_posts = sum(len(b) - 1 for b in groups)
    exclusions["duplicate_author_or_text"] = extra_group_posts + int((state or {}).get("duplicates", 0))
    exclusions["ignored_by_human"] = len(ignored_map)
    exclusions["deferred_pending_context"] = len(deferred_only_ids)
    exclusions["merged_same_author"] = len(merged_ids)
    exclusions["hn_missing_or_mismatch"] = sum(
        1 for st in checks.values() if st in ("missing", "mismatch")
    )

    # Dimension 1: by_model
    inbox_by_model = defaultdict(list)
    multi_inbox_rows = []
    for r in rows:
        if len(r["models"]) == 1:
            inbox_by_model[r["models"][0]].append(r)
        else:
            multi_inbox_rows.append(r)
            for mid in r["models"]:
                inbox_by_model[f"_multi:{mid}"].append(r)

    groups_by_model = defaultdict(list)
    for b in groups:
        if len(b[0]["models"]) == 1:
            groups_by_model[b[0]["models"][0]].append(b)

    by_model = []
    total_non_voting_catalog = 0
    total_audited_catalog = 0
    for m in prepared["models"]:
        mid = m["id"]
        raw_m = raw_by_id[mid]
        audited_count = sum(1 for r in raw_m["reviews"] if "audit" in r)
        total_audited_catalog += audited_count
        m_rows = inbox_by_model[mid]
        m_multi = inbox_by_model[f"_multi:{mid}"]
        m_groups = groups_by_model[mid]
        m_exp_groups = [b for b in m_groups if b[0]["lane"] == "experience"]
        m_prio54_groups = [b for b in m_exp_groups if b[0]["id"] in prio54_ids]
        m_exp_pending = [b for b in m_exp_groups if is_pending_row(b[0])]
        m_prio54_pending = [b for b in m_prio54_groups if is_pending_row(b[0])]
        m_ctx_recoverable = [
            b for b in m_groups
            if b[0]["lane"] == "attribution" and not b[0]["explicit"]
            and b[0]["first_hand"] and not b[0]["service"] and is_pending_row(b[0])
        ]
        m_deferred = sum(1 for r in m_rows if r["id"] in deferred_only_ids)
        m_merged = sum(1 for r in m_rows if r["id"] in merged_ids)
        m_ignored = sum(1 for r in m_rows if r["id"] in ignored_map)

        m_exclusions = dict(
            no_explicit_version=sum(1 for r in m_rows if not r["explicit"]),
            multi_model_or_comparison=len(m_multi) + sum(
                1 for r in m_rows if r["explicit"] and r["lane"] == "attribution"
            ),
            news_or_non_first_hand=sum(1 for r in m_rows if r["lane"] == "context"),
            service_or_quota=sum(1 for r in m_rows if r["lane"] == "service"),
            engineering_only=sum(1 for r in m_rows if r["lane"] == "engineering"),
            duplicate_author_in_inbox=sum(len(b) - 1 for b in m_groups),
            ignored_in_snapshot=m_ignored,
            deferred_in_snapshot=m_deferred,
            merged_in_snapshot=m_merged,
            non_voting_catalog=m["all"]["mixed"] + m["all"]["unverified"],
        )
        total_non_voting_catalog += m_exclusions["non_voting_catalog"]

        cov = m["coverage"]
        ability_info = m["ability"]
        facets_covered = sum(1 for counts in ability_info["facets"].values() if any(counts.values()))
        by_model.append(dict(
            id=mid,
            name=m["name"],
            has_guide="guide" in m,
            inbox_fetched_single=len(m_rows),
            inbox_fetched_multi=len(m_multi),
            inbox_explicit_single=sum(1 for r in m_rows if r["explicit"]),
            inbox_inherited_only=sum(1 for r in m_rows if not r["explicit"]),
            unique_experience_authors=len(m_exp_groups),
            priority54_groups=len(m_prio54_groups),
            pending_experience_groups=len(m_exp_pending),
            pending_priority54_groups=len(m_prio54_pending),
            recoverable_context_groups=len(m_ctx_recoverable),
            deferred_count=m_deferred,
            merged_count=m_merged,
            cataloged=len(m["reviews"]),
            cataloged_audited=audited_count,
            counted_votes=m["all"]["n"],
            positive=m["all"]["positive"],
            negative=m["all"]["negative"],
            mixed=m["all"]["mixed"],
            unverified=m["all"]["unverified"],
            rating_label=m["all"]["label"],
            rating_rate=m["all"]["rate"],
            ability_level=ability_info["level"],
            ability_cases=ability_info["count"],
            ability_support=ability_info["support"],
            facets_covered=facets_covered,
            coverage=cov,
            exclusions=m_exclusions,
        ))
    exclusions["non_voting_catalog"] = total_non_voting_catalog

    # Dimension 2: by_platform
    plat_buckets = defaultdict(lambda: dict(
        inbox_rows=0, inbox_explicit=0, inbox_experience_groups=0,
        pending_experience_groups=0, cataloged=0, counted_votes=0,
        positive=0, negative=0, mixed=0, unverified=0,
        source_feeds={},
    ))
    for r in rows:
        p = plat_buckets[r["source"]]
        p["inbox_rows"] += 1
        if r["explicit"] and len(r["models"]) == 1:
            p["inbox_explicit"] += 1
    for b in exp_groups:
        p = plat_buckets[b[0]["source"]]
        p["inbox_experience_groups"] += 1
        if is_pending_row(b[0]):
            p["pending_experience_groups"] += 1
    for m in prepared["models"]:
        for r in m["reviews"]:
            p = plat_buckets[r["platform"]]
            p["cataloged"] += 1
            p[r["verdict"]] += 1
            if r["verdict"] in ("positive", "negative"):
                p["counted_votes"] += 1
    feed_to_platform = {
        "Hacker News": "Hacker News",
        "GitHub Issues": "GitHub",
        "GitHub Discussions": "GitHub",
        "Hugging Face": "Hugging Face",
        "Hugging Face Discussions": "Hugging Face",
        "V2EX": "V2EX",
    }
    for feed_name, meta in sources_meta.items():
        plat = feed_to_platform.get(feed_name, feed_name)
        plat_buckets[plat]["source_feeds"][feed_name] = dict(meta)
    by_platform = {k: plat_buckets[k] for k in sorted(plat_buckets)}

    # Dimension 3: by_date (monthly & rolling window)
    by_month = defaultdict(lambda: dict(inbox_rows=0, inbox_experience_groups=0,
                                        cataloged=0, counted_votes=0))
    by_window = {w: dict(inbox_rows=0, inbox_experience_groups=0, cataloged=0, counted_votes=0)
                 for w in ("last_7d", "last_30d", "older_than_30d")}
    for r in rows:
        by_month[r["day"][:7]]["inbox_rows"] += 1
        by_window[_date_window(r["day"], ref_day)]["inbox_rows"] += 1
    for b in exp_groups:
        by_month[b[0]["day"][:7]]["inbox_experience_groups"] += 1
        by_window[_date_window(b[0]["day"], ref_day)]["inbox_experience_groups"] += 1
    for m in prepared["models"]:
        for r in m["reviews"]:
            ym = r["date"][:7]
            win = _date_window(r["date"], ref_day)
            by_month[ym]["cataloged"] += 1
            by_window[win]["cataloged"] += 1
            if r["verdict"] in ("positive", "negative"):
                by_month[ym]["counted_votes"] += 1
                by_window[win]["counted_votes"] += 1
    by_date = dict(monthly={k: by_month[k] for k in sorted(by_month)}, windows=by_window)

    # Dimension 4: by_language
    by_language = {lang: dict(inbox_rows=0, inbox_experience_groups=0,
                              cataloged=0, counted_votes=0, platforms=Counter())
                   for lang in ("zh", "en")}
    for r in rows:
        lang = detect_language(r["source"])
        by_language[lang]["inbox_rows"] += 1
        by_language[lang]["platforms"][r["source"]] += 1
    for b in exp_groups:
        lang = detect_language(b[0]["source"])
        by_language[lang]["inbox_experience_groups"] += 1
    for m in prepared["models"]:
        for r in m["reviews"]:
            lang = detect_language(r["platform"], r.get("quote", ""))
            by_language[lang]["cataloged"] += 1
            by_language[lang]["platforms"][r["platform"]] += 1
            if r["verdict"] in ("positive", "negative"):
                by_language[lang]["counted_votes"] += 1
    for lang in by_language:
        by_language[lang]["platforms"] = dict(by_language[lang]["platforms"].most_common())

    # Dimension 5: by_task
    by_task = {t: dict(label=TASK_LABELS[t], inbox_rows=0, inbox_experience_groups=0,
                       cataloged=0, counted_votes=0) for t in ALL_TASKS}
    for r in rows:
        cats = sorted(set(r["tasks"]) & set(CORE_TASKS)) or ["other"]
        for c in cats:
            by_task[c]["inbox_rows"] += 1
    for b in exp_groups:
        cats = sorted(set(b[0]["tasks"]) & set(CORE_TASKS)) or ["other"]
        for c in cats:
            by_task[c]["inbox_experience_groups"] += 1
    for m in prepared["models"]:
        for r in m["reviews"]:
            for c in classify_tasks(r["task"]):
                by_task[c]["cataloged"] += 1
                if r["verdict"] in ("positive", "negative"):
                    by_task[c]["counted_votes"] += 1

    # Explicit unobservable gaps grounded in snapshot and catalog evidence.
    capped_feeds = {k: v.get("capped", 0) for k, v in sources_meta.items() if v.get("capped", 0) > 0}
    skipped_feeds = [k for k, v in sources_meta.items() if v.get("status") == "skipped"]
    hn_exp_count = sum(1 for b in exp_groups if b[0]["source"] == "Hacker News")
    earliest_inbox = min((r["day"] for r in rows), default=None)
    pre_window_models = [
        m["id"] for m in by_model
        if m["coverage"]["date_span"] and earliest_inbox
        and m["coverage"]["date_span"][1] < earliest_inbox
    ]
    unobservables = [
        dict(
            id="search_api_truncation",
            title="公共检索接口返回上限与截断",
            evidence=(f"当前快照触及上限：{capped_feeds or '本次增量窗口无新截断，但单页/单批上限仍存在'}"
                      "；HN 单次查询上限 80 条且仅展开至多 12 个故事，GitHub Issues 每词上限 8 帖末两页"),
            impact="热门或较早发布版本在高峰期与长讨论串中的深层回复未被取回，真实可核验总量被系统性低估。",
        ),
        dict(
            id="priority_check_cap",
            title="官方 API 复查 50 条上限",
            evidence=f"存量 HN 第一人称体验 {hn_exp_count} 组，优先池 {len(prio54_leads)} 组，但仅复查 {len(checks)} 条。",
            impact=f"至少 {max(0, len(prio54_leads) - len(checks))} 组优先候选及 {max(0, hn_exp_count - len(checks))} 组体验候选在快照中处于 unchecked 状态。",
        ),
        dict(
            id="parent_only_context",
            title="仅在父帖/主帖提及版本号的回复未自动归属",
            evidence=f"快照中共 {exclusions['no_explicit_version']} 条候选正文未重复写版本号（explicit=false），全部落入 attribution 通道。",
            impact="发布讨论串下的高质量实测回复无法进入优先审核，必须回溯父帖/主帖确认单版本语境后才能人工核验。",
        ),
        dict(
            id="skipped_and_restricted_platforms",
            title="受限或跳过平台的覆盖盲区",
            evidence=f"自动采集跳过源：{skipped_feeds or '无'}；LINUX DO 与 Reddit 因平台条款仅允许人工核验，未接入自动轮询。",
            impact="中文社区与 Reddit 增量依赖人工核验；V2EX 未配置令牌时持续 skipped，造成中英文来源结构性失衡。",
        ),
        dict(
            id="historical_window_cutoff",
            title="滚动时间窗之外的历史讨论不可观测",
            evidence=(f"快照最早覆盖日期 {earliest_inbox or '未知'}；"
                      f"目录中最后记录早于该窗口的模型共 {len(pre_window_models)} 个：{', '.join(pre_window_models) or '无'}。"),
            impact="早期发布版本的高峰讨论发生在 90 天或 30 天回看窗之外，常规增量采集无法补齐。",
        ),
        dict(
            id="bare_family_names_unattributable",
            title="裸系列名与未标快照号的评论不可强行归属",
            evidence="如 K3.2、Qwen4、Gemini 4、DeepSeek V4.1 Flash（无 1214/1017）等评论因缺乏明确版本证据被规则拦截。",
            impact="为守住零猜版本红线，这部分真实讨论无法计入具体版本有效票，属于不可观测的保守损失。",
        ),
    ]

    # Priority queue sorted by marginal value.
    priority_queue = []
    for m in by_model:
        cov = m["coverage"]
        gap_min = cov["votes_gap_min"]
        gap_goal = cov["votes_gap_goal"]
        pending_exp = m["pending_experience_groups"]
        pending_54 = m["pending_priority54_groups"]
        recoverable = m["recoverable_context_groups"]
        # Transparent marginal value score:
        # 1) Crossing MIN_VOTES=30 unlocks a legitimate preliminary rating without lowering thresholds.
        crossing_bonus = 35 - gap_min if (0 < gap_min <= 15 and (pending_exp + recoverable) > 0) else 0
        # 2) Severe undercoverage penalty / need (few votes, single source, or unassessed ability).
        undercov_need = min(30, gap_min) + (12 if cov["distinct_platforms"] < 2 else 0) + (
            10 if m["ability_level"] is None else 0
        )
        # 3) Immediately actionable verified/stock supply waiting in inbox.
        actionable_supply = min(35, pending_54 * 3 + pending_exp + recoverable // 2)
        score = crossing_bonus + undercov_need + actionable_supply

        reasons = []
        if 0 < gap_min <= 15:
            reasons.append(f"距 {MIN_VOTES} 票门槛仅差 {gap_min} 票")
        elif gap_min > 15:
            reasons.append(f"严重欠覆盖（仅 {m['counted_votes']} 票，差 {gap_min} 票达门槛）")
        else:
            reasons.append(f"已达初评门槛，距 {ability.GOAL} 票目标差 {gap_goal} 票")
        if cov["distinct_platforms"] < 2:
            reasons.append(f"仅单一来源（{cov['dominant_platform']} 100%）")
        elif cov["concentrated"]:
            reasons.append(f"来源集中（{cov['dominant_platform']} 占 {cov['dominant_share']}%）")
        if m["ability_level"] is None:
            reasons.append("尚无 S–D 任务能力初评")
        if pending_54 or pending_exp:
            reasons.append(f"存量待核体验 {pending_exp} 组（高优 {pending_54} 组）")
        if recoverable:
            reasons.append(f"父帖可复核线索 {recoverable} 组")

        if pending_54 >= 3:
            action = "优先逐条核验存量高优 54 组并补查同版本其余体验组"
        elif pending_exp >= 5:
            action = "重点抽核存量非 54 组第一人称体验（补正负倾向漏召）"
        elif recoverable >= 10:
            action = "回溯父帖/主帖单版本上下文，人工核验可归属实测回复"
        else:
            action = "存量公开候选稀缺，需依赖跨来源补采（V2EX/HF/人工检索）"

        priority_queue.append(dict(
            id=m["id"],
            name=m["name"],
            priority_score=score,
            votes=m["counted_votes"],
            votes_to_min=gap_min,
            votes_to_goal=gap_goal,
            distinct_platforms=cov["distinct_platforms"],
            dominant_platform=cov["dominant_platform"],
            dominant_share=cov["dominant_share"],
            ability_level=m["ability_level"],
            pending_priority54_groups=pending_54,
            pending_experience_groups=pending_exp,
            recoverable_context_groups=recoverable,
            missing_tasks=cov["missing_tasks"],
            rationale="；".join(reasons),
            recommended_action=action,
        ))
    priority_queue.sort(
        key=lambda x: (-x["priority_score"], x["votes_to_min"], -x["pending_experience_groups"], x["id"])
    )
    for rank, item in enumerate(priority_queue, 1):
        item["rank"] = rank

    summary = dict(
        snapshot_day=snapshot_day,
        catalog_as_of=prepared["as_of"],
        sources_scanned=sum(v.get("scanned", 0) for v in sources_meta.values()),
        sources_matched=sum(v.get("matched", 0) for v in sources_meta.values()),
        sources_capped_total=sum(v.get("capped", 0) for v in sources_meta.values()),
        inbox_rows=len(rows),
        inbox_groups=len(groups),
        inbox_explicit_single=sum(1 for r in rows if r["explicit"] and len(r["models"]) == 1),
        inbox_inherited_or_ambiguous=sum(1 for r in rows if not r["explicit"] or len(r["models"]) > 1),
        inbox_experience_groups=len(exp_groups),
        inbox_priority54_groups=len(prio54_leads),
        pending_experience_groups=sum(1 for b in exp_groups if is_pending_row(b[0])),
        pending_priority54_groups=sum(1 for r in prio54_leads if is_pending_row(r)),
        ignored_count=len(ignored_map),
        deferred_count=len(deferred_only_ids),
        merged_count=len(merged_ids),
        probes_count=len(probes),
        catalog_reviews=sum(len(m["reviews"]) for m in prepared["models"]),
        catalog_audited=total_audited_catalog,
        counted_votes=sum(m["all"]["n"] for m in prepared["models"]),
        positive=sum(m["all"]["positive"] for m in prepared["models"]),
        negative=sum(m["all"]["negative"] for m in prepared["models"]),
        mixed=sum(m["all"]["mixed"] for m in prepared["models"]),
        unverified=sum(m["all"]["unverified"] for m in prepared["models"]),
        models_reaching_min_votes=sum(1 for m in prepared["models"] if m["all"]["n"] >= MIN_VOTES),
        models_with_ability_level=sum(1 for m in prepared["models"] if m["ability"]["level"]),
        multi_model_inbox_rows=len(multi_inbox_rows),
    )

    return dict(
        summary=summary,
        by_model=by_model,
        by_platform=by_platform,
        by_date=by_date,
        by_language=by_language,
        by_task=by_task,
        exclusions=dict(exclusions),
        unobservables=unobservables,
        priority_queue=priority_queue,
    )


def compare_reports(before, after):
    """Compute a same-methodology before/after diff between two funnel reports."""
    b_map = {m["id"]: m for m in before["by_model"]}
    a_map = {m["id"]: m for m in after["by_model"]}
    rows = []
    for mid in a_map:
        b = b_map.get(mid, {})
        a = a_map[mid]
        b_cov = b.get("coverage", {})
        a_cov = a["coverage"]
        rows.append(dict(
            id=mid,
            name=a["name"],
            before_reviews=b.get("cataloged", 0),
            after_reviews=a["cataloged"],
            delta_reviews=a["cataloged"] - b.get("cataloged", 0),
            before_votes=b.get("counted_votes", 0),
            after_votes=a["counted_votes"],
            delta_votes=a["counted_votes"] - b.get("counted_votes", 0),
            before_platforms=b_cov.get("distinct_platforms", 0),
            after_platforms=a_cov["distinct_platforms"],
            before_tasks=b_cov.get("distinct_tasks", 0),
            after_tasks=a_cov["distinct_tasks"],
            before_gap_min=b_cov.get("votes_gap_min", MIN_VOTES),
            after_gap_min=a_cov["votes_gap_min"],
            before_level=b.get("ability_level"),
            after_level=a["ability_level"],
            before_rating=b.get("rating_label"),
            after_rating=a["rating_label"],
        ))
    return dict(
        before_summary=before["summary"],
        after_summary=after["summary"],
        delta_reviews=after["summary"]["catalog_reviews"] - before["summary"]["catalog_reviews"],
        delta_votes=after["summary"]["counted_votes"] - before["summary"]["counted_votes"],
        delta_models_reaching_min=(after["summary"]["models_reaching_min_votes"]
                                   - before["summary"]["models_reaching_min_votes"]),
        by_model=rows,
    )


def render_markdown(report):
    s = report["summary"]
    lines = [
        "# AgentProbe 评论全漏斗核算与缺口诊断报告",
        "",
        f"- 候选池快照日期：`{s['snapshot_day']}` · 正式目录快照日期：`{s['catalog_as_of']}`",
        f"- 全漏斗总览：候选池 **{s['inbox_rows']}** 条链接（{s['inbox_groups']} 组）→ 单版本明确 **{s['inbox_explicit_single']}** 条 → 第一人称体验 **{s['inbox_experience_groups']}** 组（高优 **{s['inbox_priority54_groups']}** 组）→ 待核体验 **{s['pending_experience_groups']}** 组 / 暂缓 **{s['deferred_count']}** / 合并 **{s['merged_count']}** / 忽略 **{s['ignored_count']}** → 正式入库 **{s['catalog_reviews']}** 条（含审核指纹 **{s['catalog_audited']}** 条）→ 有效计票 **{s['counted_votes']}** 票（+{s['positive']} / -{s['negative']}；不计票：有褒有贬 {s['mixed']}、版本待核 {s['unverified']}）",
        f"- 达标状态：已达 30 票口碑定级门槛 **{s['models_reaching_min_votes']} / {len(report['by_model'])}** 款；已有 S–D 任务能力初评 **{s['models_with_ability_level']} / {len(report['by_model'])}** 款",
        "",
        "## 一、分模型版本全漏斗",
        "",
        "| 模型版本 | 候选(单/多) | 明确版本 | 体验作者组 | 高优54组 | 待核体验 | 父帖线索 | 暂缓/合并 | 入库(含审) | 有效票(+/-) | 距30票缺口 | 来源数(主源占比) | 能力初评 |",
        "|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|---|",
    ]
    for m in report["by_model"]:
        c = m["coverage"]
        dom = f"{c['distinct_platforms']} ({c['dominant_platform']} {c['dominant_share']}%)" if c["dominant_platform"] else "0"
        lines.append(
            f"| {m['name']} | {m['inbox_fetched_single']}/{m['inbox_fetched_multi']} | {m['inbox_explicit_single']} "
            f"| {m['unique_experience_authors']} | {m['priority54_groups']} | {m['pending_experience_groups']} "
            f"| {m['recoverable_context_groups']} | {m['deferred_count']}/{m['merged_count']} "
            f"| {m['cataloged']} ({m['cataloged_audited']}) | {m['counted_votes']} (+{m['positive']}/-{m['negative']}) "
            f"| {c['votes_gap_min']} | {dom} | {m['ability_level'] or '待补证据'} |"
        )

    lines += [
        "",
        "## 二、分平台来源漏斗",
        "",
        "| 平台 | 候选池链接 | 单版本明确 | 体验作者组 | 待核体验 | 正式入库 | 有效票 | 采集状态与上限 |",
        "|---|---:|---:|---:|---:|---:|---:|---|",
    ]
    for plat, info in report["by_platform"].items():
        feeds_desc = "；".join(
            f"{k}:{v.get('status')} (读{v.get('scanned',0)}/中{v.get('matched',0)}/限{v.get('capped',0)})"
            for k, v in info["source_feeds"].items()
        ) or "人工核验通道"
        lines.append(
            f"| {plat} | {info['inbox_rows']} | {info['inbox_explicit']} | {info['inbox_experience_groups']} "
            f"| {info['pending_experience_groups']} | {info['cataloged']} | {info['counted_votes']} | {feeds_desc} |"
        )

    lines += [
        "",
        "## 三、分日期区间漏斗",
        "",
        "| 区间 | 候选池链接 | 体验作者组 | 正式入库 | 有效票 |",
        "|---|---:|---:|---:|---:|",
    ]
    win_labels = {"last_7d": "近 7 天", "last_30d": "近 30 天", "older_than_30d": "30 天以前"}
    for key, label in win_labels.items():
        w = report["by_date"]["windows"][key]
        lines.append(f"| {label} | {w['inbox_rows']} | {w['inbox_experience_groups']} | {w['cataloged']} | {w['counted_votes']} |")
    for month, w in report["by_date"]["monthly"].items():
        lines.append(f"| {month} | {w['inbox_rows']} | {w['inbox_experience_groups']} | {w['cataloged']} | {w['counted_votes']} |")

    lines += [
        "",
        "## 四、分语言漏斗",
        "",
        "| 语言 | 候选池链接 | 体验作者组 | 正式入库 | 有效票 | 涉及平台 |",
        "|---|---:|---:|---:|---:|---|",
    ]
    for lang, label in (("zh", "中文"), ("en", "英文")):
        info = report["by_language"][lang]
        plats = ", ".join(f"{k}({v})" for k, v in info["platforms"].items()) or "—"
        lines.append(f"| {label} | {info['inbox_rows']} | {info['inbox_experience_groups']} | {info['cataloged']} | {info['counted_votes']} | {plats} |")

    lines += [
        "",
        "## 五、分任务类别漏斗",
        "",
        "| 任务类别 | 候选池链接 | 体验作者组 | 正式入库 | 有效票 |",
        "|---|---:|---:|---:|---:|",
    ]
    for key in ALL_TASKS:
        info = report["by_task"][key]
        lines.append(f"| {info['label']} ({key}) | {info['inbox_rows']} | {info['inbox_experience_groups']} | {info['cataloged']} | {info['counted_votes']} |")

    lines += [
        "",
        "## 六、主要排除与流失原因",
        "",
        "| 排除/流失类别 | 计数 |",
        "|---|---:|",
    ]
    exc_labels = {
        "no_explicit_version": "正文无明确版本号（仅继承主帖/父帖）",
        "multi_model_or_comparison": "多模型混谈或含未收录对照模型（需人工剥离）",
        "news_or_non_first_hand": "新闻/公告/跑分转发或非第一人称体验",
        "service_or_quota": "订阅额度、限流、路由或渠道服务问题",
        "engineering_only": "GitHub 工程/接口缺陷线索（非体验计票源）",
        "duplicate_author_or_text": "同作者重复发帖或同文去重",
        "ignored_by_human": "人工审定永久忽略/拒绝（ignored.json）",
        "deferred_pending_context": "人工暂缓待核（deferred.json: defer）",
        "merged_same_author": "同作者追评合并（deferred.json: merge）",
        "non_voting_catalog": "已入库但不计票（有褒有贬 + 版本待核）",
        "hn_missing_or_mismatch": "HN 官方接口核对缺失或元数据不符",
    }
    for k, label in exc_labels.items():
        lines.append(f"| {label} | {report['exclusions'].get(k, 0)} |")

    lines += ["", "## 七、显式标注的不可观测环节", ""]
    for item in report["unobservables"]:
        lines.append(f"- **{item['title']}**：{item['evidence']} 影响：{item['impact']}")

    lines += [
        "",
        "## 八、扩量与审核优先队列（按边际价值排序）",
        "",
        "| 排序 | 模型版本 | 价值分 | 当前有效票 | 距30票 | 距50票 | 待核高优/体验 | 父帖线索 | 缺失任务类 | 建议动作 |",
        "|---:|---|---:|---:|---:|---:|---:|---:|---|---|",
    ]
    for item in report["priority_queue"]:
        missing = ", ".join(item["missing_tasks"]) or "全覆盖"
        lines.append(
            f"| {item['rank']} | {item['name']} | {item['priority_score']} | {item['votes']} "
            f"| {item['votes_to_min']} | {item['votes_to_goal']} "
            f"| {item['pending_priority54_groups']}/{item['pending_experience_groups']} "
            f"| {item['recoverable_context_groups']} | {missing} | {item['recommended_action']} |"
        )
    return "\n".join(lines) + "\n"


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--snapshot", type=Path, help="Optional path to review-inbox state.json")
    parser.add_argument("--probes", type=Path, help="Optional path to probes.json")
    parser.add_argument("--catalog", type=Path, default=ROOT / "catalog.json")
    parser.add_argument("--ignored", type=Path, default=ROOT / "ignored.json")
    parser.add_argument("--deferred", type=Path, default=ROOT / "deferred.json")
    parser.add_argument("--watchlist", type=Path, default=ROOT / "watchlist.json")
    parser.add_argument("--out-json", type=Path)
    parser.add_argument("--out-md", type=Path)
    args = parser.parse_args(argv)

    raw_catalog = audit.loads(args.catalog.read_bytes())
    ignored = audit.ignored_posts(args.ignored) if args.ignored.exists() else {}
    deferred = audit.deferred_posts(args.deferred) if args.deferred.exists() else {}
    state = audit.loads(args.snapshot.read_bytes()) if args.snapshot is not None else None
    probes = audit.loads(args.probes.read_bytes()) if args.probes and args.probes.exists() else []
    watch = audit.loads(args.watchlist.read_bytes()) if args.watchlist.exists() else None
    report = analyze(raw_catalog, state, ignored=ignored, deferred=deferred, probes=probes, watch=watch)
    md_text = render_markdown(report)
    if args.out_json:
        args.out_json.parent.mkdir(parents=True, exist_ok=True)
        args.out_json.write_text(json.dumps(report, ensure_ascii=False, indent=2) + "\n", encoding="utf8")
    if args.out_md:
        args.out_md.parent.mkdir(parents=True, exist_ok=True)
        args.out_md.write_text(md_text, encoding="utf8")
    if not args.out_json and not args.out_md:
        print(md_text)


if __name__ == "__main__":
    main()
