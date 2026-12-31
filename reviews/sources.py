"""Bounded, read-only connectors for public posts. No user-provided URLs are fetched."""
from datetime import datetime, timezone
from itertools import zip_longest
import json
import re
import time
from urllib.error import HTTPError, URLError
from urllib.parse import urlencode
from urllib.request import HTTPRedirectHandler, Request, build_opener

from .intake import digest, identity, mentions, plain


class NoRedirect(HTTPRedirectHandler):
    def redirect_request(self, *args, **kwargs):
        return None


def request(url, params=None, token=None, payload=None):
    headers = {"User-Agent": "AgentProbe-reviews/1.0 (+https://github.com/Ben3892/AgentProbe)"}
    if token:
        headers["Authorization"] = "Bearer " + token
    if params:
        url += "?" + urlencode(params)
    if payload:
        headers["Content-Type"] = "application/json"
    req = Request(url, json.dumps(payload).encode() if payload else None, headers)
    for attempt in range(2):
        try:
            with build_opener(NoRedirect).open(req, timeout=12) as response:
                return json.loads(response.read(8_000_000))
        except HTTPError as exc:
            if attempt or exc.code not in (429, 502, 503, 504):
                raise
            time.sleep(min(int(exc.headers.get("Retry-After", "3")), 30))
        except (URLError, TimeoutError):
            if attempt:
                raise
            time.sleep(2)


def number(value):
    if not re.fullmatch(r"[1-9]\d*", str(value)):
        raise ValueError("Invalid post ID")
    return str(value)


def github_post(raw, url, title):
    user = raw.get("user") or raw.get("author") or {}
    return dict(source="GitHub", url=url, context=title, body=raw.get("body"),
                day=(raw.get("created_at") or raw["createdAt"])[:10],
                author=user.get("login"), bot=user.get("type", user.get("__typename")) == "Bot")


def search_terms(watch, *, normalized=False):
    """Keep canonical queries first. Search each alias once per source."""
    seen = set()
    for group in zip_longest(*watch["models"].values()):
        for alias in group:
            if alias:
                term = alias.replace("-", " ") if normalized else alias
                if term.casefold() not in seen:
                    seen.add(term.casefold())
                    yield term


def issues(watch, since, stats, token, fetch=request, pause=time.sleep):
    repos = {r.lower(): r for r in watch["repositories"]}
    seen = set()
    api = "https://api.github.com"
    # Keep issue searches below GitHub's per-minute search budget.
    for i, term in enumerate(search_terms(watch)):
        if i:
            pause(2.1 if token else 6.1)
        q = " ".join(f"repo:{repo}" for repo in repos.values())
        query = f'"{term}" in:title,body,comments is:issue is:public updated:>={since} {q}'
        result = fetch(api + "/search/issues", dict(q=query, sort="updated", order="desc",
                                                    per_page=8), token)
        stats["queries"] += 1
        hits = result["items"]
        if result.get("incomplete_results") or result["total_count"] > len(hits):
            stats["capped"] += 1
        for item in hits:
            repo = repos.get(item["repository_url"].removeprefix(api + "/repos/").lower())
            if not repo or "pull_request" in item:
                continue
            path = f'{repo}/issues/{number(item["number"])}'
            if path in seen:
                continue
            seen.add(path)
            url = "https://github.com/" + path
            yield github_post(item, url, item["title"])
            pages = (item["comments"] + 99) // 100
            if pages > 2:
                stats["capped"] += 1
            for page in range(pages, max(0, pages - 2), -1):
                for reply in fetch(f"{api}/repos/{path}/comments", dict(per_page=100, page=page), token):
                    yield github_post(reply, url + "#issuecomment-" + number(reply["id"]), item["title"])


DISCUSSIONS = """
query Threads($owner: String!, $name: String!) {
  repository(owner: $owner, name: $name) {
    discussions(first: 10, orderBy: {field: UPDATED_AT, direction: DESC}) {
      pageInfo { hasNextPage }
      nodes {
        number title body createdAt updatedAt author { login __typename }
        comments(last: 16) {
          pageInfo { hasPreviousPage }
          nodes {
            databaseId body createdAt author { login __typename }
            replies(last: 8) {
              pageInfo { hasPreviousPage }
              nodes { databaseId body createdAt author { login __typename } }
            }
          }
        }
      }
    }
  }
}"""


def discussions(watch, since, stats, token, fetch=request):
    for repo in watch["discussion_repositories"]:
        owner, name = repo.split("/")
        result = fetch("https://api.github.com/graphql", token=token,
                       payload=dict(query=DISCUSSIONS, variables=dict(owner=owner, name=name)))
        if result.get("errors"):
            stats["errors"].append("GraphQL " + repo)
            continue
        stats["queries"] += 1
        threads = result["data"]["repository"]["discussions"]
        if threads["pageInfo"]["hasNextPage"] and threads["nodes"][-1]["updatedAt"][:10] >= since:
            stats["capped"] += 1
        for thread in threads["nodes"]:
            if thread["updatedAt"][:10] < since:
                continue
            url = f'https://github.com/{repo}/discussions/{number(thread["number"])}'
            yield github_post(thread, url, thread["title"])
            comments = thread["comments"]
            stats["capped"] += int(comments["pageInfo"]["hasPreviousPage"])
            for comment in comments["nodes"]:
                replies = comment["replies"]
                stats["capped"] += int(replies["pageInfo"]["hasPreviousPage"])
                for reply in [comment, *replies["nodes"]]:
                    anchor = number(reply["databaseId"])
                    yield github_post(reply, url + "#discussioncomment-" + anchor, thread["title"])


def hn(watch, since, stats, patterns, fetch=request):
    base = "https://hn.algolia.com/api/v1/"
    timestamp = int(datetime.fromisoformat(since).replace(tzinfo=timezone.utc).timestamp())
    seen = set()
    expanded = set()

    def post(item, title):
        key = number(item.get("objectID") or item["id"])
        if key in seen or not item.get("author") or item.get("deleted") or item.get("dead"):
            return
        seen.add(key)
        yield dict(source="Hacker News", url="https://news.ycombinator.com/item?id=" + key,
                   author=item["author"], day=item["created_at"][:10], context=title,
                   body=item.get("comment_text") or item.get("story_text") or item.get("text"))

    for term in search_terms(watch, normalized=True):
        params = dict(query=term, tags="(story,comment)",
                      numericFilters=f"created_at_i>={timestamp}", hitsPerPage=80)
        result = fetch(base + "search_by_date", params)
        stats["queries"] += 1
        if result["nbHits"] > len(result["hits"]):
            stats["capped"] += 1
        for hit in result["hits"]:
            title = hit.get("story_title") or hit.get("title") or ""
            yield from post(hit, title)
            if "story" not in hit.get("_tags", []) or not mentions(plain(title), patterns):
                continue
            story = number(hit["objectID"])
            if story in expanded:
                continue
            if len(expanded) >= 12:
                stats["capped"] += 1
                continue
            expanded.add(story)
            pending = list(fetch(base + "items/" + story)["children"])
            while pending:
                child = pending.pop()
                yield from post(child, title)
                pending.extend(child.get("children") or [])


def v2ex(watch, since, stats, token, patterns, fetch=request, pause=time.sleep):
    def get(path, page=1):
        pause(1)
        result = fetch("https://www.v2ex.com/api/v2/" + path, dict(p=page), token)
        if not result.get("success") or not isinstance(result.get("result"), list):
            raise ValueError("V2EX API")
        return result["result"]

    def post(raw, url, title):
        day = datetime.fromtimestamp(raw["created"], timezone.utc).date().isoformat()
        return dict(source="V2EX", url=url, author=raw["member"]["username"],
                    context=title, day=day, body=raw["content"])

    for node in watch["v2ex_nodes"]:
        topics = get(f"nodes/{node}/topics")
        stats["queries"] += 1
        if topics:
            stats["capped"] += 1  # latest topics only
        for topic in topics:
            title = topic["title"]
            tid = number(topic["id"])
            url = "https://www.v2ex.com/t/" + tid
            yield post(topic, url, title)
            if not topic["replies"] or not mentions(plain(title + " " + topic["content"]), patterns):
                continue
            count = 0
            for page in (1, 2):
                replies = get(f"topics/{tid}/replies", page)
                for reply in replies:
                    yield post(reply, url + "#reply" + number(reply["id"]), title)
                count += len(replies)
                if not replies or count >= topic["replies"]:
                    break
            if count < topic["replies"]:
                stats["capped"] += 1


def confirm_hn(row, fetch=request):
    """Check the indexed copy against the official HN record, without persisting its text."""
    item_id = number(row["url"].split("?id=")[-1])
    item = fetch(f"https://hacker-news.firebaseio.com/v0/item/{item_id}.json")
    if not item or item.get("deleted") or item.get("dead"):
        return "missing"
    if (str(item["id"]) != item_id or item["type"] not in ("comment", "story")
            or identity("Hacker News", item["by"]) != row["account"]
            or datetime.fromtimestamp(item["time"], timezone.utc).date().isoformat() != row["day"]):
        return "mismatch"
    if digest(plain(item.get("text")).casefold()) != row["fingerprint"]:
        return "changed"
    return "matched"
