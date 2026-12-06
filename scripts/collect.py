#!/usr/bin/env python3
"""주간 1차 소스 수집기. 표준 라이브러리만 사용. 소스별 실패는 기록만 하고 계속 진행."""
import json, os, re, sys, html, time, urllib.parse, urllib.request
import xml.etree.ElementTree as ET
from datetime import datetime, timedelta, timezone
from email.utils import parsedate_to_datetime
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
KST = timezone(timedelta(hours=9))
NOW = datetime.now(timezone.utc)
SINCE = NOW - timedelta(days=8)
UA = "weekly-trend-collector/1.0 (github actions; python-urllib)"
errors = []


def get(url, headers=None, timeout=30):
    req = urllib.request.Request(url, headers={"User-Agent": UA, **(headers or {})})
    for attempt in range(3):
        try:
            with urllib.request.urlopen(req, timeout=timeout) as r:
                return r.read()
        except Exception as e:
            # 차단·없음 응답은 다시 시도해도 같으므로 바로 실패 처리한다
            if attempt == 2 or getattr(e, "code", None) in (403, 404, 429):
                raise
            time.sleep(3 * (attempt + 1))


def get_json(url, headers=None):
    return json.loads(get(url, headers))


def safe(name, fn):
    try:
        out = fn()
        print(f"ok   {name}: {len(out)}", file=sys.stderr)
        return out
    except Exception as e:
        errors.append({"source": name, "error": f"{type(e).__name__}: {e}"[:300]})
        print(f"FAIL {name}: {e}", file=sys.stderr)
        return []


def clean(text, n=280):
    text = html.unescape(re.sub(r"<[^>]+>", " ", text or ""))
    text = re.sub(r"\s+", " ", text).strip()
    return text[:n] + ("…" if len(text) > n else "")


def parse_date(s):
    if not s:
        return None
    s = s.strip()
    try:
        d = datetime.fromisoformat(s.replace("Z", "+00:00"))
    except ValueError:
        try:
            d = parsedate_to_datetime(s)
        except Exception:
            return None
    return d if d.tzinfo else d.replace(tzinfo=timezone.utc)


def local(tag):
    return tag.rsplit("}", 1)[-1]


def parse_feed(raw, limit=20, recent_only=True):
    root = ET.fromstring(raw)
    items = []
    for el in root.iter():
        if local(el.tag) not in ("item", "entry"):
            continue
        f = {}
        for c in el:
            k = local(c.tag)
            if k == "link":
                if c.get("href"):
                    if c.get("rel") in (None, "alternate") or "link" not in f:
                        f["link"] = c.get("href")
                elif c.text:
                    f["link"] = c.text.strip()
            elif k in ("title", "pubDate", "published", "updated", "date", "description", "summary", "content", "encoded"):
                f.setdefault(k, "".join(c.itertext()))
        date = parse_date(f.get("pubDate") or f.get("published") or f.get("updated") or f.get("date"))
        if recent_only and date and date < SINCE:
            continue
        items.append({
            "title": clean(f.get("title"), 200),
            "url": f.get("link", ""),
            "date": date.date().isoformat() if date else "",
            "summary": clean(f.get("description") or f.get("summary") or f.get("content") or f.get("encoded")),
        })
    return items[:limit]


def huggingface(cfg):
    out = {}
    for tag in cfg["pipeline_tags"]:
        q = {"sort": "trendingScore", "direction": "-1", "limit": cfg["limit"]}
        if tag:
            q["pipeline_tag"] = tag
        name = tag or "all"
        out[name] = safe(f"huggingface/{name}", lambda: [{
            "title": m["id"],
            "url": f"https://huggingface.co/{m['id']}",
            "date": (m.get("createdAt") or "")[:10],
            "summary": f"{m.get('pipeline_tag') or '-'} · ♥{m.get('likes', 0)} · ↓{m.get('downloads', 0)}",
        } for m in get_json("https://huggingface.co/api/models?" + urllib.parse.urlencode(q))])
    out["spaces"] = safe("huggingface/spaces", lambda: [{
        "title": s["id"],
        "url": f"https://huggingface.co/spaces/{s['id']}",
        "date": (s.get("createdAt") or "")[:10],
        "summary": f"space · ♥{s.get('likes', 0)}",
    } for s in get_json("https://huggingface.co/api/spaces?sort=trendingScore&direction=-1&limit=%d" % cfg["limit"])])
    return out


def reddit(cfg):
    out = {}
    for sub in cfg["subreddits"]:
        url = f"https://www.reddit.com/r/{sub}/top/.rss?t=week&limit={cfg['limit']}"
        out[sub] = safe(f"reddit/{sub}", lambda: parse_feed(get(url), cfg["limit"], recent_only=False))
        time.sleep(2)
    return out


def civitai(cfg):
    q = urllib.parse.urlencode({"limit": cfg["limit"], "sort": "Most Downloaded", "period": "Week", "nsfw": "false"})
    return safe("civitai", lambda: [{
        "title": m["name"],
        "url": f"https://civitai.com/models/{m['id']}",
        "date": "",
        "summary": f"{m.get('type')} · base: {(m.get('modelVersions') or [{}])[0].get('baseModel', '-')} · ↓{m.get('stats', {}).get('downloadCount', 0)}",
    } for m in get_json("https://civitai.com/api/v1/models?" + q)["items"]])


def arxiv(cfg):
    out = {}
    for query in cfg["queries"]:
        q = urllib.parse.urlencode({"search_query": query, "sortBy": "submittedDate", "sortOrder": "descending", "max_results": cfg["limit"]})
        out[query] = safe(f"arxiv/{query[:30]}", lambda: parse_feed(get("https://export.arxiv.org/api/query?" + q), cfg["limit"]))
        time.sleep(3)
    return out


def github(cfg):
    month_ago = (NOW - timedelta(days=30)).date().isoformat()
    headers = {"Accept": "application/vnd.github+json"}
    if os.environ.get("GITHUB_TOKEN"):
        headers["Authorization"] = "Bearer " + os.environ["GITHUB_TOKEN"]
    out = {}
    for query in cfg["queries"]:
        q = urllib.parse.urlencode({"q": query.format(month_ago=month_ago), "sort": "stars", "order": "desc", "per_page": cfg["limit"]})
        out[query] = safe(f"github/{query[:30]}", lambda: [{
            "title": r["full_name"],
            "url": r["html_url"],
            "date": r["created_at"][:10],
            "summary": f"★{r['stargazers_count']} · {clean(r.get('description'), 200)}",
        } for r in get_json("https://api.github.com/search/repositories?" + q, headers)["items"]])
        time.sleep(2)
    return out


def hackernews(cfg):
    ts = int(SINCE.timestamp())
    seen, out = set(), []
    for query in cfg["queries"]:
        q = urllib.parse.urlencode({"query": query, "tags": "story", "hitsPerPage": cfg["limit"],
                                    "numericFilters": f"created_at_i>{ts},points>{cfg['min_points']}"})
        for h in safe(f"hn/{query}", lambda: get_json("https://hn.algolia.com/api/v1/search?" + q)["hits"]):
            if h["objectID"] in seen:
                continue
            seen.add(h["objectID"])
            out.append({
                "title": h.get("title") or "",
                "url": h.get("url") or f"https://news.ycombinator.com/item?id={h['objectID']}",
                "date": (h.get("created_at") or "")[:10],
                "summary": f"▲{h.get('points', 0)} · 댓글 {h.get('num_comments', 0)} · https://news.ycombinator.com/item?id={h['objectID']}",
            })
    return sorted(out, key=lambda x: -int(re.search(r"▲(\d+)", x["summary"]).group(1)))


def to_markdown(week, data):
    lines = [f"# 원자료 {week}", "", f"수집 시각: {NOW.astimezone(KST):%Y-%m-%d %H:%M} KST · 대상 기간: 최근 8일", ""]

    def section(title, items):
        lines.append(f"### {title}")
        if not items:
            lines.append("- (수집 결과 없음)")
        for i in items:
            meta = " · ".join(x for x in (i["date"], i["summary"]) if x)
            lines.append(f"- [{i['title']}]({i['url']})" + (f" — {meta}" if meta else ""))
        lines.append("")

    for group, label in (("huggingface", "Hugging Face Trending"), ("reddit", "Reddit 주간 Top"), ("arxiv", "arXiv 신규"), ("github", "GitHub 신규 인기 저장소")):
        lines += [f"## {label}", ""]
        for k, v in data[group].items():
            section(k, v)
    lines += ["## Civitai 주간 다운로드 상위", ""]
    section("models", data["civitai"])
    lines += ["## 블로그·뉴스레터", ""]
    for k, v in data["rss"].items():
        section(k, v)
    lines += ["## Hacker News", ""]
    section("stories", data["hackernews"])
    if data["errors"]:
        lines += ["## 수집 실패", ""] + [f"- {e['source']}: {e['error']}" for e in data["errors"]] + [""]
    return "\n".join(lines)


def main():
    cfg = json.loads((ROOT / "sources.json").read_text())
    y, w, _ = NOW.astimezone(KST).isocalendar()
    week = f"{y}-W{w:02d}"
    data = {
        "week": week,
        "collected_at": NOW.isoformat(timespec="seconds"),
        "huggingface": huggingface(cfg["huggingface"]),
        "reddit": reddit(cfg["reddit"]),
        "civitai": civitai(cfg["civitai"]),
        "rss": {s["name"]: safe(f"rss/{s['name']}", lambda: parse_feed(get(s["url"]))) for s in cfg["rss"]},
        "arxiv": arxiv(cfg["arxiv"]),
        "github": github(cfg["github"]),
        "hackernews": hackernews(cfg["hackernews"]),
        "errors": errors,
    }
    out = ROOT / "data"
    out.mkdir(exist_ok=True)
    (out / f"{week}.json").write_text(json.dumps(data, ensure_ascii=False, indent=1))
    (out / f"{week}.md").write_text(to_markdown(week, data))
    print(f"wrote data/{week}.md ({len(errors)} source errors)", file=sys.stderr)


if __name__ == "__main__":
    main()
