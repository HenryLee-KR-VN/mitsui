#!/usr/bin/env python3
"""reports/ 의 모든 주차 리포트와 stack.md(내 PC 구성)를 한 페이지로 변환. 사용: render.py reports out.html"""
import html, re, sys
from pathlib import Path

REPO = "https://github.com/HenryLee-KR-VN/mitsui/blob/main/"
NAV = [("이번 주 한눈에", "glance", "한눈에"), ("이번 주 해볼 것", "todo", "해볼 것"),
       ("AI 시네마·광고·애니메이션", "cinema", "시네마·광고·애니"), ("3D", "three-d", "3D"),
       ("디지털 트윈·피지컬 AI", "twin", "디지털 트윈"), ("로컬 AI 모델", "local", "로컬 모델"),
       ("눈여겨볼 작품·사례", "cases", "작품·사례"), ("지켜볼 것", "watch", "지켜볼 것"),
       ("소스 메모", "notes", "소스 메모")]
IDS = {t: i for t, i, _ in NAV}
SHORT = {t: s for t, _, s in NAV}
LABELS = ("무엇", "왜 중요", "써볼 수 있나", "링크")

CSS = """
/* 레이아웃: 코발트 슬레이트(주차·이번 주의 논지) 아래로, 왼쪽 고정 색인 + 오른쪽 본문. 항목은 날짜 여백과 라벨 행으로 읽는다. */
:root{--bg:#e9ecec;--paper:#f7f8f7;--ink:#111a22;--muted:#56636e;--line:#c6ced2;--accent:#2340d9;--tint:#dde3fa;--slate:#2340d9;--slate-ink:#ffffff;--slate-dim:#b9c4ff;--ok:#17734a;--warn:#9a5b00;
--display:"Hahmlet","Noto Serif KR","Apple SD Gothic Neo",serif;--body:"IBM Plex Sans KR","Apple SD Gothic Neo","Malgun Gothic",sans-serif;--mono:"IBM Plex Mono",ui-monospace,Menlo,monospace}
@media (prefers-color-scheme:dark){:root:not([data-theme="light"]){--bg:#0c1218;--paper:#131b23;--ink:#e8edf0;--muted:#8d9ba6;--line:#26323c;--accent:#93a6ff;--tint:#1a2444;--slate:#1c33b8;--slate-ink:#ffffff;--slate-dim:#aab7ff;--ok:#62cf9b;--warn:#f0b55c;color-scheme:dark}}
:root[data-theme="dark"]{--bg:#0c1218;--paper:#131b23;--ink:#e8edf0;--muted:#8d9ba6;--line:#26323c;--accent:#93a6ff;--tint:#1a2444;--slate:#1c33b8;--slate-ink:#ffffff;--slate-dim:#aab7ff;--ok:#62cf9b;--warn:#f0b55c;color-scheme:dark}
body{background:var(--bg);color:var(--ink);font-family:var(--body);font-size:16px;line-height:1.75;word-break:keep-all;overflow-wrap:anywhere}
a{color:var(--accent);text-decoration-thickness:1px;text-underline-offset:3px}
a:focus-visible{outline:2px solid var(--accent);outline-offset:2px;border-radius:2px}
code{font-family:var(--mono);font-size:.86em;background:var(--tint);padding:1px 5px;border-radius:3px}
.gut{max-width:1160px;margin:0 auto;padding-left:max(16px,env(safe-area-inset-left,0px));padding-right:max(16px,env(safe-area-inset-right,0px))}

.slate{background:var(--slate);color:var(--slate-ink);margin-top:calc(-1*env(safe-area-inset-top,0px));padding-top:env(safe-area-inset-top,0px)}
.slate .gut{padding-block:22px 40px}
.strip{display:flex;flex-wrap:wrap;gap:6px 28px;font-family:var(--mono);font-size:12px;letter-spacing:.08em;text-transform:uppercase;color:var(--slate-dim);padding-bottom:14px;border-bottom:1px solid var(--slate-dim)}
.strip b{font-weight:500;color:var(--slate-ink)}
.strip a{color:var(--slate-ink)}
.weeks{display:flex;gap:6px;overflow-x:auto;padding:14px 0 0;font-family:var(--mono);font-size:12.5px;scrollbar-width:none}
.weeks a{flex:none;color:var(--slate-dim);text-decoration:none;border:1px solid var(--slate-dim);padding:2px 10px;border-radius:2px;font-variant-numeric:tabular-nums}
.weeks a:hover{color:var(--slate-ink);border-color:var(--slate-ink)}
.weeks a.cur{background:var(--slate-ink);color:var(--slate);border-color:var(--slate-ink);font-weight:500}
.weeks span{flex:none;color:var(--slate-dim);padding:3px 8px 0 14px;letter-spacing:.08em}
.back{display:grid;grid-template-columns:118px minmax(0,1fr);gap:0 24px;padding:14px 0;border-top:1px solid var(--line);text-decoration:none;color:var(--ink)}
h2+.back{border-top:0}
.back b{font-family:var(--mono);font-weight:500;font-size:13px;color:var(--accent);padding-top:3px}
.back b small{display:block;font-weight:400;font-size:11.5px;color:var(--muted)}
.back strong{font-family:var(--display);font-weight:800;font-size:19px;line-height:1.35}
.back:hover strong{color:var(--accent)}
.back.cur strong::after{content:"지금 보는 호";font-family:var(--mono);font-weight:400;font-size:11px;color:var(--muted);margin-left:10px;vertical-align:2px}
@media (max-width:560px){.back{grid-template-columns:minmax(0,1fr)}.back b small{display:inline;margin-left:8px}}
.lead{display:grid;grid-template-columns:minmax(0,1fr) auto;gap:8px 40px;align-items:end;padding-top:28px}
.lead h1{font-family:var(--display);font-weight:800;font-size:clamp(34px,6.4vw,76px);line-height:1.12;letter-spacing:-.02em;margin:0;text-wrap:balance}
.lead .dek{grid-column:1;font-size:clamp(16px,1.6vw,19px);line-height:1.7;max-width:58ch;margin:14px 0 0;color:var(--slate-ink)}
.wk{grid-row:1/3;grid-column:2;font-family:var(--display);font-weight:900;font-size:clamp(88px,19vw,250px);line-height:.78;letter-spacing:-.05em;color:transparent;-webkit-text-stroke:1.5px var(--slate-dim);font-variant-numeric:tabular-nums;user-select:none}
@media (max-width:720px){.lead{grid-template-columns:minmax(0,1fr)}.wk{grid-row:auto;grid-column:1;justify-self:end;order:-1;margin-bottom:6px}}

.shell{display:grid;grid-template-columns:190px minmax(0,1fr);gap:56px;padding-block:0 80px}
.rail{position:sticky;top:calc(env(safe-area-inset-top,0px) + 24px);align-self:start;padding-top:44px;font-size:14px}
.rail a{display:flex;justify-content:space-between;gap:8px;padding:7px 0;border-bottom:1px solid var(--line);color:var(--muted);text-decoration:none}
.rail a i{font-family:var(--mono);font-style:normal;font-size:12px}
.rail a:hover,.rail a.on{color:var(--ink)}
.rail a.on{border-bottom-color:var(--accent);box-shadow:0 1px 0 var(--accent)}
main{min-width:0;max-width:780px}
@media (max-width:940px){.shell{grid-template-columns:minmax(0,1fr);gap:0}
.rail{position:sticky;top:env(safe-area-inset-top,0px);z-index:5;display:flex;gap:18px;overflow-x:auto;white-space:nowrap;background:var(--bg);padding:12px 0;border-bottom:1px solid var(--line)}
.rail a{border:0;padding:0}.rail a i{display:none}.rail a.on{box-shadow:none;color:var(--accent)}}

section{padding-top:44px;scroll-margin-top:52px}
h2{font-family:var(--display);font-weight:800;font-size:clamp(25px,3.2vw,34px);line-height:1.2;letter-spacing:-.015em;margin:0 0 20px;padding-bottom:12px;border-bottom:2px solid var(--ink);text-wrap:balance}
p,ul{margin:0 0 12px}ul{padding-left:20px}li{margin-bottom:6px}li ul{margin-top:6px}
.vf{font-family:var(--mono);font-size:11px;letter-spacing:.02em;white-space:nowrap;padding-left:1px}
.vf.ok{color:var(--ok)}.vf.sn{color:var(--warn)}

.key{background:var(--paper);border-left:3px solid var(--accent);padding:14px 18px;margin-top:32px;font-size:14px;line-height:1.7;color:var(--muted)}
.key p,.key ul{margin-bottom:6px}.key ul{list-style:none;padding:0}

.glance{display:grid;grid-template-columns:repeat(auto-fit,minmax(min(300px,100%),1fr));gap:0 36px}
.glance div{padding:14px 0 16px;border-top:1px solid var(--line)}
.glance h3{font-size:17px;line-height:1.45;font-weight:700;margin:0 0 4px;text-wrap:balance}
.glance p{margin:0;font-size:15px;color:var(--muted)}

.job{display:grid;grid-template-columns:118px minmax(0,1fr);gap:4px 24px;padding:20px 0;border-top:1px solid var(--line)}
.job:first-of-type{border-top:0;padding-top:4px}
.job .dur{font-family:var(--display);font-weight:800;font-size:25px;line-height:1.2;color:var(--accent);font-variant-numeric:tabular-nums}
.job .dur small{display:block;font-family:var(--body);font-weight:400;font-size:12.5px;line-height:1.5;color:var(--muted);margin-top:4px}
.job h3{font-size:18px;line-height:1.45;font-weight:700;margin:0 0 4px;text-wrap:balance}
.job p{margin:0 0 8px;max-width:64ch}
.job .need{font-size:14px;color:var(--muted)}
.job .need b{font-family:var(--mono);font-weight:500;font-size:11.5px;letter-spacing:.06em;color:var(--ink);margin-right:8px}
.go{display:flex;flex-wrap:wrap;gap:8px;margin-top:10px}
.go a{font-size:13.5px;text-decoration:none;border:1px solid var(--accent);padding:3px 11px;border-radius:2px;line-height:1.6}
.go a::after{content:" \\2197";font-family:var(--mono)}
.go a:hover{background:var(--accent);color:var(--bg)}
.rows .none{color:var(--muted);font-size:14px}
.go.see a{background:var(--accent);color:var(--bg)}
.go.see a::before{content:"\\25B6\\00A0";font-size:.8em}
.go.see a::after{content:""}
.go.see a:hover{background:var(--ink);border-color:var(--ink)}
@media (max-width:560px){.job{grid-template-columns:minmax(0,1fr)}.job .dur small{display:inline;margin-left:8px}}

.item{display:grid;grid-template-columns:118px minmax(0,1fr);gap:0 24px;padding:22px 0 20px;border-top:1px solid var(--line)}
h2+.item{border-top:0;padding-top:4px}
.item .when{font-family:var(--mono);font-size:12px;line-height:1.55;color:var(--muted);padding-top:5px}
.item h3{font-size:20px;line-height:1.4;font-weight:700;margin:0 0 10px;text-wrap:balance}
.rows{display:grid;grid-template-columns:5.2em minmax(0,1fr);gap:8px 14px;margin:0;font-size:15.5px}
.rows dt{font-family:var(--mono);font-size:11.5px;letter-spacing:.04em;color:var(--muted);padding-top:5px}
.rows dd{margin:0;min-width:0}.rows dd ul{margin:6px 0 0}
.rows .use{background:var(--paper);box-shadow:-10px 0 0 var(--paper),10px 0 0 var(--paper);padding:8px 0}
.rows dt.use{color:var(--accent);padding-top:13px}
@media (max-width:560px){.item{grid-template-columns:minmax(0,1fr)}.item .when{padding:0 0 2px}.rows{grid-template-columns:minmax(0,1fr);gap:2px}.rows dd{margin-bottom:8px}.rows dt.use{padding-top:8px}.rows dd.use{padding-top:0}}

.plain{max-width:68ch}
#notes .plain{font-size:14.5px;color:var(--muted)}
.anat{background:var(--paper);border:1px solid var(--line);margin:18px 0 22px;font-size:14px;line-height:1.5;max-width:680px}
.anat>div{padding:12px 16px;border-bottom:1px solid var(--line);display:flex;flex-wrap:wrap;align-items:center;gap:8px}
.anat .an-n{flex:none;display:inline-grid;place-items:center;width:20px;height:20px;border-radius:50%;background:var(--accent);color:var(--bg);font-family:var(--mono);font-size:11.5px;font-weight:500;margin-right:4px}
.an-head{font-family:var(--mono);font-size:14.5px}.an-head i{margin-left:auto;font-style:normal;font-size:12px;color:var(--muted)}
.an-tags em{font-style:normal;font-family:var(--mono);font-size:11.5px;border:1px solid var(--line);padding:2px 8px;border-radius:2px;color:var(--muted)}
.an-tags em.hot{border-color:var(--accent);color:var(--accent)}
.an-tabs{font-size:13px;color:var(--muted);gap:22px!important}.an-tabs>span{display:inline-flex;align-items:center}.an-tabs .on{color:var(--ink);font-weight:700;box-shadow:0 13px 0 -11px var(--ink)}
.anat .an-body{display:grid;grid-template-columns:minmax(0,1.6fr) minmax(0,1fr);gap:0;padding:0;border-bottom:0;align-items:stretch}
.an-card{padding:16px;display:grid;gap:9px;align-content:start;border-right:1px solid var(--line)}
.an-card u{display:block;height:8px;background:var(--line);border-radius:1px;text-decoration:none}.an-card u.s{width:62%}
.an-card small,.an-side small{font-size:12px;color:var(--muted)}
.an-side{display:grid;align-content:start}.an-side>div{padding:12px 16px;border-bottom:1px solid var(--line);display:grid;gap:2px}
.an-side>div:last-child{border-bottom:0}.an-side b{font-size:13px;font-weight:500}
.an-side .btn{font-family:var(--mono);font-size:12px;color:var(--accent)}
@media (max-width:520px){.anat .an-body{grid-template-columns:minmax(0,1fr)}.an-card{border-right:0;border-bottom:1px solid var(--line)}}
.flow{display:grid;grid-template-columns:repeat(5,minmax(0,1fr));gap:26px;margin:18px 0 22px}
.fl-node{position:relative;min-width:0;background:var(--paper);border:1px solid var(--line);border-top:3px solid var(--ink);padding:10px 12px 12px;display:grid;gap:6px;align-content:start}
.fl-node.hot{border-top-color:var(--accent)}
.fl-node b{font-size:14.5px;line-height:1.35}
.fl-node small{font-family:var(--mono);font-size:11px;line-height:1.55;color:var(--muted)}
.fl-node .an-n{display:inline-grid;place-items:center;width:20px;height:20px;border-radius:50%;background:var(--accent);color:var(--bg);font-family:var(--mono);font-size:11.5px;font-weight:500}
.fl-node:not(:last-child)::after{content:"\\2192";position:absolute;right:-21px;top:50%;transform:translateY(-50%);font-family:var(--mono);color:var(--muted)}
@media (max-width:700px){.flow{grid-template-columns:minmax(0,1fr);gap:22px}.fl-node:not(:last-child)::after{content:"\\2193";right:auto;left:14px;top:auto;bottom:-21px;transform:none}}
.tablebox{overflow-x:auto;margin:0 0 16px}
table{border-collapse:collapse;width:100%;min-width:640px;font-size:14.5px}
th,td{text-align:left;vertical-align:top;padding:10px 12px 10px 0;border-bottom:1px solid var(--line)}
footer{margin-top:64px;padding-top:14px;border-top:2px solid var(--ink);font-family:var(--mono);font-size:12px;color:var(--muted)}
@media (prefers-reduced-motion:no-preference){html{scroll-behavior:smooth}}
"""

JS = """
(function(){var issues=[].slice.call(document.querySelectorAll('.issue'));
function show(){var id=location.hash.slice(1),hit=issues.filter(function(x){return x.id===id})[0]||issues[0];
issues.forEach(function(x){x.hidden=x!==hit});window.scrollTo(0,0)}
window.addEventListener('hashchange',show);show();
document.addEventListener('click',function(e){var a=e.target.closest('[data-go]');if(!a)return;e.preventDefault();
var t=document.getElementById(a.getAttribute('data-go'));if(t)t.scrollIntoView()});
if(!('IntersectionObserver' in window))return;
var io=new IntersectionObserver(function(es){es.forEach(function(e){if(!e.isIntersecting)return;
[].forEach.call(e.target.closest('.issue').querySelectorAll('.rail a'),function(a){a.classList.toggle('on',a.getAttribute('data-go')===e.target.id)})})},{rootMargin:'-20% 0px -70% 0px'});
[].forEach.call(document.querySelectorAll('main section[id]'),function(x){io.observe(x)})})();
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
    return s.replace("[원문]", '<span class="vf ok">●&nbsp;원문</span>').replace("[스니펫]", '<span class="vf sn">○&nbsp;검색요약</span>')


def links_only(s):
    found = re.findall(r"\[([^\]]+)\]\(([^)\s]+)\)", s)
    return '<div class="go">' + "".join(f'<a href="{u}" target="_blank" rel="noopener">{html.escape(t)}</a>' for t, u in found) + "</div>"


def blocks(lines):
    out, i = [], 0
    while i < len(lines):
        ln = lines[i]
        if not ln.strip():
            i += 1
        elif ln.strip() == "<!--html":
            j = i + 1
            while j < len(lines) and lines[j].strip() != "html-->":
                j += 1
            out.append("\n".join(lines[i + 1:j]))
            i = j + 1
        elif ln.startswith(">"):
            q = []
            while i < len(lines) and lines[i].startswith(">"):
                q.append(lines[i][1:].lstrip(" "))
                i += 1
            out.append(blocks(q))
        elif ln.startswith("|"):
            rows = []
            while i < len(lines) and lines[i].startswith("|"):
                rows.append([c.strip() for c in lines[i].strip().strip("|").split("|")])
                i += 1
            t = "<thead><tr>" + "".join(f"<th>{inline(c)}</th>" for c in rows[0]) + "</tr></thead><tbody>"
            t += "".join("<tr>" + "".join(f"<td>{inline(c)}</td>" for c in r) + "</tr>" for r in rows[2:])
            out.append(f'<div class="tablebox"><table>{t}</tbody></table></div>')
        elif re.match(r"\s*- ", ln):
            depth, h = -1, ""
            while i < len(lines) and re.match(r"\s*- ", lines[i]):
                d = (len(lines[i]) - len(lines[i].lstrip())) // 2
                h += "<ul>" * (d - depth) if d > depth else "</li>" + "</ul></li>" * (depth - d)
                h += f"<li>{inline(lines[i].lstrip()[2:])}"
                depth = d
                i += 1
            out.append(h + "</li>" + "</ul></li>" * depth + "</ul>")
        else:
            p = []
            while i < len(lines) and lines[i].strip() and not re.match(r"(>|\||\s*- |<!--html)", lines[i]):
                p.append(lines[i].strip())
                i += 1
            out.append(f"<p>{inline(' '.join(p))}</p>")
    return "\n".join(out)


def split_lead(text):
    m = re.match(r"\*\*(.+?)\*\*\s*(.*)", text, re.S)
    return (m.group(1).strip(), m.group(2).strip()) if m else ("", text)


def glance(lines, skip_first):
    out = []
    for l in [x for x in lines if x.startswith("- ")][1 if skip_first else 0:]:
        head, rest = split_lead(l[2:])
        out.append(f"<div><h3>{inline(head)}</h3><p>{inline(rest)}</p></div>" if head else f"<div><p>{inline(rest)}</p></div>")
    return '<div class="glance">' + "".join(out) + "</div>"


def todo(lines):
    rows = [[c.strip() for c in l.strip().strip("|").split("|")] for l in lines if l.startswith("|")]
    if len(rows) < 3 or len(rows[0]) != 4:
        return blocks(lines)
    out = []
    for task, need, dur, links in rows[2:]:
        head, rest = split_lead(task)
        m = re.match(r"(.*?)\s*\((.*)\)\s*$", dur)
        d, note = (m.group(1), m.group(2)) if m else (dur, "")
        out.append(f'<div class="job"><div class="dur">{inline(d)}{f"<small>{inline(note)}</small>" if note else ""}</div>'
                   f'<div><h3>{inline(head.rstrip("."))}</h3><p>{inline(rest)}</p>'
                   f'<p class="need"><b>준비물</b>{inline(need)}</p>{links_only(links)}</div></div>')
    return "".join(out)


def item(title, lines):
    m = re.match(r"(.*\S)\s*\(([^()]*\d[^()]*)\)$", title) or re.match(r"(.*\S)\s+\(([^()]+)\)$", title)
    name, when = (m.group(1), m.group(2)) if m else (title, "")
    if " — " in name and not when:
        when, name = [x.strip() for x in name.split(" — ", 1)]
    groups = []
    for l in lines:
        if l.startswith("- "):
            groups.append([l[2:]])
        elif l.strip() and groups:
            groups[-1].append(l[2:] if l.startswith("  ") else l)
    labelled = groups and all(re.match(r"[가-힣A-Za-z ]{1,10}: ", g[0]) for g in groups)
    if labelled:
        body = '<dl class="rows">'
        for g in groups:
            label, text = g[0].split(":", 1)
            cls = ' class="use"' if label in ("써볼 수 있나", "이 PC에서") else ""
            if label == "보기" and "](" not in text:
                content = f'<span class="none">{inline(text.strip())}</span>'
            elif label == "보기":
                content = links_only(text).replace('class="go"', 'class="go see"')
            elif label == "링크":
                content = links_only(text)
            else:
                content = inline(text.strip()) + (blocks(g[1:]) if len(g) > 1 else "")
            body += f"<dt{cls}>{label}</dt><dd{cls}>{content}</dd>"
        body += "</dl>"
    else:
        body = '<div class="plain">' + blocks(lines) + "</div>"
    return f'<article class="item"><div class="when">{inline(when)}</div><div><h3>{inline(name)}</h3>{body}</div></article>'


def section(title, lines, sid):
    first = next((l for l in lines if l.strip()), "")
    if title.endswith("한눈에"):
        body = glance(lines, title == "이번 주 한눈에")
    elif first.startswith("|"):
        body = todo(lines)
    else:
        parts, cur = [], [None, []]
        for l in lines:
            if l.startswith("### "):
                parts.append(cur)
                cur = [l[4:].strip(), []]
            else:
                cur[1].append(l)
        parts.append(cur)
        body = ""
        for t, ls in parts:
            if t is None:
                body += f'<div class="plain">{blocks(ls)}</div>' if any(x.strip() for x in ls) else ""
            else:
                body += item(t, ls)
    return f'<section id="{sid}"><h2>{inline(title)}</h2>{body}</section>'


def split_doc(src):
    secs, cur, pre = [], None, []
    for l in src.read_text().splitlines():
        if l.startswith("## "):
            cur = [l[3:].strip(), []]
            secs.append(cur)
        elif cur:
            cur[1].append(l)
        elif not l.startswith("# "):
            pre.append(l)
    return pre, secs


def parse_report(src):
    pre, secs = split_doc(src)
    week = src.stem
    period = next((l for l in pre if l.startswith("기간:")), "")
    dates = re.search(r"기간:\s*([\d-]+)\s*~\s*([\d-]+)", period)
    raw = re.search(r"\[[^\]]+\]\(([^)]+)\)", period)
    first = next((l for t, ls in secs if t == "이번 주 한눈에" for l in ls if l.startswith("- ")), "- ")
    head, dek = split_lead(first[2:])
    span = f"{dates.group(1)} → {dates.group(2)}" if dates else ""
    total = sum(1 for _, ls in secs for l in ls if l.startswith("### "))
    strip = ["주간 트렌드 리포트", f"<b>{week}</b>", span, f"항목 <b>{total}</b>"]
    if raw:
        strip.append(f'<a href="{REPO + raw.group(1).replace("../", "")}" target="_blank" rel="noopener">원자료</a>')
    return {"id": week, "num": week.split("W")[-1], "secs": secs, "pre": [l for l in pre if l != period],
            "span": span, "strip": strip, "head": head.rstrip(".") or f"{week} 리포트", "dek": dek}


def parse_doc(src, vid, name):
    pre, secs = split_doc(src)
    meta, rest = {}, []
    for l in pre:
        m = re.match(r"(이름|기호|갱신|사양|헤드라인|요약):\s*(.*)", l)
        if m:
            meta[m.group(1)] = m.group(2)
        else:
            rest.append(l)
    name = meta.get("이름", name)
    vram = re.search(r"(\d+)GB", meta.get("사양", ""))
    strip = [name, f'갱신 <b>{meta.get("갱신", "")}</b>'] + [html.escape(x.strip()) for x in meta.get("사양", "").split("·")]
    return {"id": vid, "name": name, "num": meta.get("기호") or (vram.group(1) if vram else ""), "secs": secs, "pre": rest,
            "span": "", "strip": strip, "head": meta.get("헤드라인", name), "dek": meta.get("요약", "")}


def issue(w, weeks, extras, hidden):
    prefix = w["id"].lower() + "-"
    rail = ""
    for i, (t, ls) in enumerate(w["secs"]):
        n = sum(1 for l in ls if l.startswith("### "))
        rail += f'<a href="#{w["id"]}" data-go="{prefix}{i}"><span>{html.escape(SHORT.get(t, t))}</span><i>{n or ""}</i></a>'
    rail += f'<a href="#{w["id"]}" data-go="{prefix}archive"><span>지난 호</span><i>{len(weeks)}</i></a>'
    cur = ' class="{}cur" aria-current="page"'
    chips = "".join(f'<a href="#{o["id"]}"{cur.format("") if o is w else ""}>{html.escape(o["name"])}</a>' for o in extras)
    chips += "<span>호</span>" + "".join(f'<a href="#{o["id"]}"{cur.format("") if o is w else ""}>W{o["num"]}</a>' for o in weeks)
    back = "".join(f'<a class="back{" cur" if o is w else ""}" href="#{o["id"]}"><b>{o["id"]}<small>{o["span"]}</small></b><strong>{inline(o["head"])}</strong></a>' for o in weeks)
    key = f'<aside class="key">{blocks(w["pre"])}</aside>' if any(l.strip() for l in w["pre"]) else ""
    strip = "".join(f"<span>{x}</span>" for x in w["strip"] if x)
    return f"""<div class="issue" id="{w["id"]}"{" hidden" if hidden else ""}>
<header class="slate"><div class="gut">
<div class="strip">{strip}</div>
<div class="lead"><h1>{inline(w["head"])}</h1><div class="wk" aria-hidden="true">{w["num"]}</div><p class="dek">{inline(w["dek"])}</p></div>
<nav class="weeks" aria-label="보기 선택">{chips}</nav>
</div></header>
<div class="gut shell">
<nav class="rail" aria-label="목차">{rail}</nav>
<main>
{key}
{"".join(section(t, ls, f"{prefix}{i}") for i, (t, ls) in enumerate(w["secs"]))}
<section id="{prefix}archive"><h2>지난 호</h2>{back}</section>
<footer>수집 원자료 · 원문 — <a href="https://github.com/HenryLee-KR-VN/mitsui" target="_blank" rel="noopener">github.com/HenryLee-KR-VN/mitsui</a></footer>
</main>
</div>
</div>"""


def main():
    root = Path(sys.argv[1])
    files = sorted((p for p in root.glob("*.md") if re.fullmatch(r"\d{4}-W\d{2}", p.stem)), reverse=True)
    weeks = [parse_report(p) for p in files]
    sp = root.parent / "stack.md"
    extras = [parse_doc(sp, "my-pc", "내 PC 구성")] if sp.exists() else []
    extras += [parse_doc(g, "guide-" + g.stem, g.stem) for g in sorted((root.parent / "guides").glob("*.md"))]
    views = weeks + extras
    page = f"""<title>주간 트렌드 리포트</title>
<meta name="claude:viewport-fit-sides" content="cover">
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Hahmlet:wght@700;800;900&family=IBM+Plex+Mono:wght@400;500&family=IBM+Plex+Sans+KR:wght@400;500;700&display=swap">
<style>{CSS}</style>
{"".join(issue(w, weeks, extras, i > 0) for i, w in enumerate(views))}
<script>{JS}</script>
"""
    Path(sys.argv[2]).write_text(page)
    print(f"{len(weeks)}개 호: {', '.join(w['id'] for w in weeks)}" + "".join(" + " + e["name"] for e in extras))


if __name__ == "__main__":
    main()
