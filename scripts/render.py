#!/usr/bin/env python3
"""리포트 마크다운을 아티팩트용 HTML 페이지로 변환. 사용: render.py reports/2026-W49.md out.html"""
import html, re, sys
from pathlib import Path

REPO = "https://github.com/HenryLee-KR-VN/mitsui/blob/main/"
NAV = [("이번 주 한눈에", "glance", "한눈에"), ("이번 주 해볼 것", "todo", "해볼 것"),
       ("AI 시네마·광고·애니메이션", "cinema", "시네마·광고"), ("3D", "three-d", "3D"),
       ("디지털 트윈·피지컬 AI", "twin", "디지털 트윈"), ("로컬 AI 모델", "local", "로컬 모델"),
       ("눈여겨볼 작품·사례", "cases", "작품·사례"), ("지켜볼 것", "watch", "지켜볼 것"),
       ("소스 메모", "notes", "소스 메모")]
IDS = {t: i for t, i, _ in NAV}

CSS = """
/* 레이아웃: 상단 고정 목차 + 한 단 본문(68ch). 실습 표만 넓게 쓴다. */
:root{--bg:#f6f8f9;--surface:#ffffff;--fg:#17212b;--muted:#5b6b78;--line:#d9e0e5;--accent:#0b6e8f;--accent-soft:#e2f1f5;--ok:#1d7a4f;--ok-soft:#e3f3ea;--warn:#96610a;--warn-soft:#fbf0d9;
--body:"IBM Plex Sans KR","Apple SD Gothic Neo","Malgun Gothic",sans-serif;--mono:"IBM Plex Mono",ui-monospace,Menlo,monospace}
@media (prefers-color-scheme:dark){:root:not([data-theme="light"]){--bg:#10171d;--surface:#18222b;--fg:#e6edf2;--muted:#93a4b1;--line:#2a3742;--accent:#5cc3e0;--accent-soft:#16323c;--ok:#6fd0a0;--ok-soft:#173326;--warn:#e8b860;--warn-soft:#3a2d12;color-scheme:dark}}
:root[data-theme="dark"]{--bg:#10171d;--surface:#18222b;--fg:#e6edf2;--muted:#93a4b1;--line:#2a3742;--accent:#5cc3e0;--accent-soft:#16323c;--ok:#6fd0a0;--ok-soft:#173326;--warn:#e8b860;--warn-soft:#3a2d12;color-scheme:dark}
body{background:var(--bg);color:var(--fg);font-family:var(--body);font-size:16px;line-height:1.75;word-break:keep-all;overflow-wrap:anywhere}
body::before{content:"";position:fixed;inset:0 0 auto;height:env(safe-area-inset-top,0px);z-index:10;background:var(--bg)}
.wrap{max-width:860px;margin:0 auto;padding-block:28px 64px;padding-left:max(16px,env(safe-area-inset-left,0px));padding-right:max(16px,env(safe-area-inset-right,0px))}
header .week{font-family:var(--mono);font-size:13px;letter-spacing:.06em;color:var(--accent);text-transform:uppercase}
h1{font-size:clamp(26px,5vw,36px);line-height:1.25;margin:4px 0 6px;font-weight:700;text-wrap:balance}
.meta{color:var(--muted);font-size:14px;margin:0}
nav{position:sticky;top:env(safe-area-inset-top,0px);z-index:5;background:var(--bg);border-bottom:1px solid var(--line);margin:20px 0 8px;overflow-x:auto;white-space:nowrap;padding:10px 0}
nav a{display:inline-block;font-size:14px;color:var(--muted);text-decoration:none;padding:4px 10px;border-radius:999px;margin-right:2px}
nav a:hover,nav a:focus-visible{color:var(--accent);background:var(--accent-soft);outline:none}
h2{font-size:23px;line-height:1.3;margin:48px 0 14px;padding-top:14px;border-top:2px solid var(--fg);font-weight:700;scroll-margin-top:64px;text-wrap:balance}
h3{font-size:18px;line-height:1.4;margin:30px 0 8px;font-weight:600;text-wrap:balance}
h3 .date{display:block;font-family:var(--mono);font-size:12.5px;font-weight:400;color:var(--muted);margin-top:2px}
p,ul{margin:0 0 12px;max-width:68ch}
ul{padding-left:20px}li{margin-bottom:6px}li ul{margin-top:6px}
li>strong:first-child{font-weight:600}
a{color:var(--accent);text-underline-offset:3px}
code{font-family:var(--mono);font-size:.88em;background:var(--accent-soft);padding:1px 5px;border-radius:4px}
blockquote{margin:18px 0;padding:12px 16px;background:var(--surface);border:1px solid var(--line);border-radius:8px;color:var(--muted);font-size:14.5px}
blockquote p,blockquote ul{margin-bottom:6px;max-width:none}
.tag{font-family:var(--mono);font-size:11.5px;padding:1px 7px;border-radius:999px;white-space:nowrap;vertical-align:1px}
.tag.ok{background:var(--ok-soft);color:var(--ok)}.tag.warn{background:var(--warn-soft);color:var(--warn)}
.tablebox{overflow-x:auto;margin:0 0 16px;background:var(--surface);border:1px solid var(--line);border-radius:10px}
table{border-collapse:collapse;width:100%;min-width:680px;font-size:14.5px;line-height:1.6}
th,td{text-align:left;vertical-align:top;padding:12px 14px;border-bottom:1px solid var(--line)}
th{font-size:12.5px;font-weight:600;color:var(--muted);letter-spacing:.04em}
tr:last-child td{border-bottom:0}td:first-child{min-width:260px}
footer{margin-top:56px;padding-top:16px;border-top:1px solid var(--line);color:var(--muted);font-size:13.5px}
"""


def inline(s):
    s = html.escape(s, quote=False)
    s = re.sub(r"`([^`]+)`", r"<code>\1</code>", s)
    s = re.sub(r"\*\*([^*]+)\*\*", r"<strong>\1</strong>", s)

    def link(m):
        url = m.group(2)
        if not url.startswith("http"):
            url = REPO + url.replace("../", "")
        return f'<a href="{url}" target="_blank" rel="noopener">{m.group(1)}</a>'
    s = re.sub(r"\[([^\]]+)\]\(([^)\s]+)\)", link, s)
    s = s.replace("[원문]", '<span class="tag ok">원문 확인</span>').replace("[스니펫]", '<span class="tag warn">검색 요약</span>')
    return s


def blocks(lines):
    out, i = [], 0
    while i < len(lines):
        ln = lines[i]
        if not ln.strip():
            i += 1
        elif ln.startswith("### "):
            t = ln[4:].strip()
            m = re.match(r"(.*\S)\s*\(([^()]*\d[^()]*)\)$", t)
            out.append(f'<h3>{inline(m.group(1))}<span class="date">{inline(m.group(2))}</span></h3>' if m else f"<h3>{inline(t)}</h3>")
            i += 1
        elif ln.startswith("## "):
            t = ln[3:].strip()
            out.append(f'<h2 id="{IDS.get(t, "")}">{inline(t)}</h2>')
            i += 1
        elif ln.startswith(">"):
            q = []
            while i < len(lines) and lines[i].startswith(">"):
                q.append(lines[i][1:].lstrip(" ") if lines[i][1:].strip() else "")
                i += 1
            out.append("<blockquote>" + blocks(q) + "</blockquote>")
        elif ln.startswith("|"):
            rows = []
            while i < len(lines) and lines[i].startswith("|"):
                rows.append([c.strip() for c in lines[i].strip().strip("|").split("|")])
                i += 1
            head, body = rows[0], rows[2:]
            t = "<thead><tr>" + "".join(f"<th>{inline(c)}</th>" for c in head) + "</tr></thead><tbody>"
            t += "".join("<tr>" + "".join(f"<td>{inline(c)}</td>" for c in r) + "</tr>" for r in body)
            out.append(f'<div class="tablebox"><table>{t}</tbody></table></div>')
        elif re.match(r"\s*- ", ln):
            depth, html_ = -1, ""
            while i < len(lines) and re.match(r"\s*- ", lines[i]):
                d = (len(lines[i]) - len(lines[i].lstrip())) // 2
                text = inline(lines[i].lstrip()[2:])
                if d > depth:
                    html_ += "<ul>" * (d - depth)
                else:
                    html_ += "</li>" + "</ul></li>" * (depth - d)
                html_ += f"<li>{text}"
                depth = d
                i += 1
            out.append(html_ + "</li>" + "</ul></li>" * depth + "</ul>")
        else:
            p = []
            while i < len(lines) and lines[i].strip() and not re.match(r"(#|>|\||\s*- )", lines[i]):
                p.append(lines[i].strip())
                i += 1
            out.append(f"<p>{inline(' '.join(p))}</p>")
    return "\n".join(out)


def main():
    src = Path(sys.argv[1])
    lines = src.read_text().splitlines()
    week = src.stem
    meta = ""
    body = [l for l in lines if not l.startswith("# ")]
    for k, l in enumerate(body):
        if l.startswith("기간:"):
            meta = l
            body.pop(k)
            break
    nav = "".join(f'<a href="#{i}">{s}</a>' for t, i, s in NAV if any(l.strip() == "## " + t for l in lines))
    page = f"""<title>주간 트렌드 리포트</title>
<meta name="claude:viewport-fit-sides" content="cover">
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=IBM+Plex+Mono:wght@400;500&family=IBM+Plex+Sans+KR:wght@400;500;600;700&display=swap">
<style>{CSS}</style>
<div class="wrap">
<header><div class="week">{week}</div><h1>주간 트렌드 리포트</h1><p class="meta">{inline(meta)}</p></header>
<nav aria-label="목차">{nav}</nav>
<main>
{blocks(body)}
</main>
<footer>지난 리포트와 수집 원자료: <a href="https://github.com/HenryLee-KR-VN/mitsui" target="_blank" rel="noopener">GitHub 저장소</a></footer>
</div>
"""
    Path(sys.argv[2]).write_text(page)


if __name__ == "__main__":
    main()
