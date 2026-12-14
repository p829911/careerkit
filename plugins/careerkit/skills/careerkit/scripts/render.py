#!/usr/bin/env python3
"""evidence.json → 이력서(resume.md) + 포트폴리오(portfolio.html). 표준 라이브러리만 쓴다.

  python3 render.py --evidence ~/careerkit/evidence.json --out ~/careerkit/out [--check-only]

먼저 근거 점검을 한다: 출처 없는 수치, 면접에서 설명 못 하는 항목(explainable=false)은
이력서에 넣지 않고 경고로 알린다. 형식은 references/evidence-schema.md 참고.
"""
import argparse
import html
import json
import os
import re
import sys

NUM_RE = re.compile(r"\d")
VERSION_RE = re.compile(r"(?<![\d.])v?\d+(?:\.\d+){1,3}(?:\+\d+)?(?![\d.])")  # 1.0.24, v0.1 같은 버전은 수치가 아니다


# ---------- 점검 ----------
def iter_projects(ev):
    for exp in ev.get("experience", []):
        for p in exp.get("projects", []):
            yield exp.get("org", ""), p
    for p in ev.get("side_projects", []):
        yield "개인 프로젝트", p


def check(ev):
    errors, warnings = [], []
    if not ev.get("person", {}).get("name"):
        errors.append("person.name 이 비어 있다")
    for org, p in iter_projects(ev):
        t = f'[{org}] {p.get("title", "?")}'
        if not p.get("title"):
            errors.append(f"{t}: title 없음")
        for m in p.get("metrics", []):
            if not m.get("source"):
                warnings.append(f'{t}: 수치 "{m.get("value")} {m.get("label", "")}" 출처 없음 → 이력서에서 뺌')
        for field in ("result",):
            if NUM_RE.search(VERSION_RE.sub("", p.get(field, "") or "")) and not p.get("metrics"):
                warnings.append(f"{t}: {field}에 숫자가 있는데 metrics(출처)가 없다 — 사실 확인 필요")
        if p.get("explainable") is False:
            warnings.append(f"{t}: 본인이 설명 못 한다고 표시 → 이력서·포트폴리오에서 뺌")
        shown = " ".join(str(p.get(k) or "") for k in ("title", "period", "role", "problem", "action", "result"))
        m = PLACEHOLDER_RE.search(shown)
        if m:
            errors.append(f"{t}: 제출 문서에 작업 메모 '{m.group(0)}'가 남아 있다 — 확인해서 지운다")
        if not p.get("sources"):
            warnings.append(f"{t}: sources 없음(커밋·PR·문서 링크를 하나 이상 권장)")
    return errors, warnings


def visible(p):
    return p.get("explainable") is not False


def metrics_ok(p):
    return [m for m in p.get("metrics", []) if m.get("source")]


# ---------- 이력서 (한국 개발자 경력기술서) ----------
def render_md(ev):
    per = ev["person"]
    L = [f'# {per["name"]}', ""]
    if per.get("headline"):
        L += [f'**{per["headline"]}**', ""]
    contacts = [f"{k}: {v}" for k, v in (per.get("contacts") or {}).items() if v]
    if contacts:
        L += [" · ".join(contacts), ""]
    if per.get("summary"):
        L += ["## 소개", "", per["summary"], ""]
    if ev.get("skills"):
        L += ["## 기술", ""]
        for g in ev["skills"]:
            L.append(f'- **{g["group"]}**: {", ".join(g["items"])}')
        L.append("")
    if ev.get("experience"):
        L += ["## 경력", ""]
        for exp in ev["experience"]:
            L += [f'### {exp["org"]} · {exp.get("role", "")} ({exp.get("period", "")})', ""]
            if exp.get("summary"):
                L += [exp["summary"], ""]
            for p in filter(visible, exp.get("projects", [])):
                L += project_md(p)
            if L and L[-1] != "":
                L.append("")
    side = [p for p in ev.get("side_projects", []) if visible(p)]
    if side:
        L += ["## 개인 프로젝트", ""]
        for p in side:
            L += project_md(p)
    for key, title in (("education", "학력"), ("certs", "자격·수상")):
        if ev.get(key):
            L += [f"## {title}", ""] + [f"- {x}" for x in ev[key]] + [""]
    return "\n".join(L).rstrip() + "\n"


def project_md(p):
    if p.get("brief"):
        # 짧은 제출본: 한 줄 요약(제목 · 기간 — 요약)
        meta = " · ".join(x for x in (p.get("period"), p.get("role")) if x)
        return [f'- **{p["title"]}** ({meta}) — {p["brief"]}' if meta else f'- **{p["title"]}** — {p["brief"]}']
    head = f'#### {p["title"]}'
    meta = " · ".join(x for x in (p.get("period"), p.get("role")) if x)
    L = [head]
    if meta:
        L.append(f"_{meta}_")
    if p.get("stack"):
        L.append(f'기술: {", ".join(p["stack"])}')
    L.append("")
    for label, key in (("문제", "problem"), ("한 일", "action"), ("결과", "result")):
        if p.get(key):
            L.append(f"- **{label}**: {p[key]}")
    for m in metrics_ok(p):
        L.append(f'- **{m["value"]}** {m.get("label", "")}')
    if p.get("link"):
        L.append(f'- 링크: {p["link"]}')
    L.append("")
    return L


# ---------- 포트폴리오 HTML ----------
CSS = """
:root{--ink:#16181d;--muted:#5b6170;--line:#e3e5ea;--bg:#fff;--accent:#0f5c4d;--accent-weak:#e8f1ee;
--measure:42rem;font-synthesis:none}
*{box-sizing:border-box}
html{-webkit-text-size-adjust:100%}
body{margin:0;background:var(--bg);color:var(--ink);font:16px/1.7 Pretendard,"Apple SD Gothic Neo",system-ui,sans-serif;
word-break:keep-all;overflow-wrap:break-word;font-variant-numeric:tabular-nums}
a{color:var(--accent);text-underline-offset:3px}
a:focus-visible{outline:2px solid var(--accent);outline-offset:2px}
.wrap{max-width:68rem;margin:0 auto;padding:4.5rem 1.5rem 6rem}
header{display:grid;gap:.75rem;padding-bottom:2.5rem;border-bottom:1px solid var(--ink)}
h1{font-size:2.6rem;line-height:1.15;letter-spacing:-.02em;margin:0;font-weight:700}
.headline{font-size:1.2rem;color:var(--muted);margin:0;max-width:var(--measure)}
.contacts{display:flex;flex-wrap:wrap;gap:.25rem 1.25rem;margin:.25rem 0 0;padding:0;list-style:none;font-size:.95rem}
.summary{max-width:var(--measure);margin:2.25rem 0 0;font-size:1.05rem}
section{margin-top:3.5rem}
h2{font-size:.95rem;font-weight:700;margin:0 0 1.25rem;padding-bottom:.5rem;border-bottom:1px solid var(--line);color:var(--ink)}
.skills{display:grid;grid-template-columns:repeat(auto-fit,minmax(14rem,1fr));gap:1rem 2rem;margin:0}
.skills dt{font-weight:600;font-size:.95rem}
.skills dd{margin:.15rem 0 0;color:var(--muted)}
.org{display:grid;grid-template-columns:13rem 1fr;gap:1.5rem;padding:0 0 1.75rem}
.org+.org{border-top:1px solid var(--line);padding-top:1.75rem}
.org-meta h3{margin:0;font-size:1.1rem}
.org-meta p{margin:.2rem 0 0;color:var(--muted);font-size:.92rem;white-space:nowrap}
.org-summary{margin:0 0 1.5rem;max-width:var(--measure)}
article{padding:0 0 1.5rem}
article+article{border-top:1px dashed var(--line);padding-top:1.5rem}
article h4{margin:0;font-size:1.15rem;letter-spacing:-.01em}
.pmeta{margin:.25rem 0 0;color:var(--muted);font-size:.92rem}
.stack{display:flex;flex-wrap:wrap;gap:.35rem;margin:.75rem 0 0;padding:0;list-style:none}
.stack li{font-size:.82rem;padding:.1rem .5rem;border:1px solid var(--line);border-radius:4px;white-space:nowrap}
.par{display:grid;grid-template-columns:4.5rem 1fr;gap:.4rem 1rem;margin:1rem 0 0;max-width:48rem}
.par dt{color:var(--muted);font-size:.92rem;padding-top:.1rem}
.par dd{margin:0}
.metrics{display:flex;flex-wrap:wrap;gap:1.75rem;margin:1.1rem 0 0;padding:0;list-style:none}
.metrics strong{display:block;font-size:1.5rem;line-height:1.2;color:var(--accent);white-space:nowrap}
.metrics span{font-size:.88rem;color:var(--muted)}
.links{margin:.9rem 0 0;font-size:.92rem}
.plain{margin:0;padding-left:1.1rem}
.brief h4{font-size:1.02rem}
.brief-text{margin:.4rem 0 0;max-width:48rem}
footer{margin-top:5rem;font-size:.85rem;color:var(--muted)}
@media (max-width:760px){.wrap{padding:3rem 1.25rem 4rem}h1{font-size:2rem}.org{grid-template-columns:1fr;gap:.75rem}
.org-meta p{white-space:normal}.par{grid-template-columns:1fr;gap:.1rem}.par dd{margin-bottom:.6rem}}
@page{size:A4;margin:14mm 14mm}@media print{html{font-size:11px}body{font-size:1rem;line-height:1.5}.skills{grid-template-columns:repeat(3,1fr);gap:.5rem 1.5rem}.wrap{padding:0;max-width:none}h1{font-size:20pt}.headline{font-size:11pt}header{padding-bottom:1rem}.summary{margin-top:1rem;max-width:none}section{margin-top:1.4rem}h2{margin-bottom:.6rem}.org{grid-template-columns:9rem 1fr;gap:1rem;padding-bottom:1rem}.org+.org{padding-top:1rem}article{padding-bottom:.8rem}article+article{padding-top:.8rem}.par{margin-top:.5rem;max-width:none;grid-template-columns:3.5rem 1fr}.metrics{gap:1rem;margin-top:.5rem}.metrics strong{font-size:11pt}.stack{margin-top:.4rem}.stack li{font-size:8pt}.links{display:none}.brief h4{font-size:10pt}.brief-text{margin-top:.15rem}article.brief{break-inside:avoid}article{break-inside:auto}.par div,.metrics{break-inside:avoid}a{color:inherit;text-decoration:none}footer{margin-top:1.5rem}}
"""


HYPHEN_WORD = re.compile(r"(?<=[A-Za-z0-9])-(?=[A-Za-z0-9])")


def e(s):
    # fail-closed 같은 영단어가 하이픈에서 줄바꿈되지 않게 끊기지 않는 하이픈(U+2011)으로
    s = str(s or "")
    if not s.startswith(("http", "mailto:")):
        s = HYPHEN_WORD.sub("\u2011", s)
    return html.escape(s)


def public_prefixes(ev):
    # 포트폴리오에 '근거' 링크로 거는 건 남이 열 수 있는 주소뿐이다.
    # 기본값 = 본인 GitHub 주소. 회사 비공개 저장소·사내 노션은 열리지도 않고 내부 이름만 드러난다.
    pre = ev.get("public_link_prefixes")
    if pre is None:
        gh = (ev.get("person", {}).get("contacts") or {}).get("github")
        pre = [gh.rstrip("/") + "/"] if gh else []
    return tuple(pre)


PLACEHOLDER_RE = re.compile(r"확인 필요|본인 답변|TODO|TBD|\?\?|미확인")


def project_html(p, prefixes=()):
    if p.get("brief"):
        meta = " · ".join(x for x in (p.get("period"), p.get("role")) if x)
        return (f'<article class="brief" id="{e(p.get("id", ""))}"><h4>{e(p["title"])}</h4>'
                + (f'<p class="pmeta">{e(meta)}</p>' if meta else "") + f'<p class="brief-text">{e(p["brief"])}</p></article>')
    out = [f'<article id="{e(p.get("id", ""))}"><h4>{e(p["title"])}</h4>']
    meta = " · ".join(x for x in (p.get("period"), p.get("role")) if x)
    if meta:
        out.append(f'<p class="pmeta">{e(meta)}</p>')
    if p.get("stack"):
        out.append('<ul class="stack">' + "".join(f"<li>{e(s)}</li>" for s in p["stack"]) + "</ul>")
    rows = [(lbl, p.get(k)) for lbl, k in (("문제", "problem"), ("한 일", "action"), ("결과", "result")) if p.get(k)]
    if rows:
        out.append('<dl class="par">' + "".join(f"<dt>{lbl}</dt><dd>{e(v)}</dd>" for lbl, v in rows) + "</dl>")
    ms = metrics_ok(p)
    if ms:
        out.append('<ul class="metrics">' + "".join(
            f'<li><strong>{e(m["value"])}</strong><span>{e(m.get("label"))}</span></li>' for m in ms) + "</ul>")
    links = []
    if p.get("link"):
        links.append(f'<a href="{e(p["link"])}">결과물 보기</a>')
    for s in p.get("sources", [])[:3]:
        if prefixes and str(s).startswith(prefixes):
            links.append(f'<a href="{e(s)}">근거</a>')
    if links:
        out.append(f'<p class="links">{" · ".join(links)}</p>')
    out.append("</article>")
    return "".join(out)


def render_html(ev):
    per = ev["person"]
    pre = public_prefixes(ev)
    parts = ['<!doctype html><html lang="ko"><head><meta charset="utf-8">',
             '<meta name="viewport" content="width=device-width,initial-scale=1">',
             f'<title>{e(per["name"])} · 포트폴리오</title>',
             f'<meta name="description" content="{e(per.get("headline"))}">',
             '<link rel="stylesheet" href="https://cdn.jsdelivr.net/gh/orioncactus/pretendard@v1.3.9/dist/web/static/pretendard.min.css">',
             f"<style>{CSS}</style></head><body><main class=\"wrap\">"]
    parts.append(f'<header><h1>{e(per["name"])}</h1>')
    if per.get("headline"):
        parts.append(f'<p class="headline">{e(per["headline"])}</p>')
    cs = per.get("contacts") or {}
    if cs:
        items = []
        for k, v in cs.items():
            if not v:
                continue
            href = f"mailto:{v}" if "@" in str(v) and not str(v).startswith("http") else v
            items.append(f'<li><a href="{e(href)}">{e(v)}</a></li>' if str(href).startswith(("http", "mailto")) else f"<li>{e(v)}</li>")
        parts.append('<ul class="contacts">' + "".join(items) + "</ul>")
    parts.append("</header>")
    if per.get("summary"):
        parts.append(f'<p class="summary">{e(per["summary"])}</p>')
    if ev.get("skills"):
        parts.append('<section><h2>기술</h2><dl class="skills">' + "".join(
            f'<div><dt>{e(g["group"])}</dt><dd>{e(", ".join(g["items"]))}</dd></div>' for g in ev["skills"]) + "</dl></section>")
    if ev.get("experience"):
        parts.append("<section><h2>경력</h2>")
        for exp in ev["experience"]:
            parts.append(f'<div class="org"><div class="org-meta"><h3>{e(exp["org"])}</h3>'
                         f'<p>{e(exp.get("role"))}</p><p>{e(exp.get("period"))}</p></div><div>')
            if exp.get("summary"):
                parts.append(f'<p class="org-summary">{e(exp["summary"])}</p>')
            parts.extend(project_html(p, pre) for p in exp.get("projects", []) if visible(p))
            parts.append("</div></div>")
        parts.append("</section>")
    side = [p for p in ev.get("side_projects", []) if visible(p)]
    if side:
        parts.append(f'<section><h2>개인 프로젝트</h2><div class="org"><div class="org-meta"><h3>{len(side)}개</h3><p>기획부터 출시·운영까지</p></div><div>')
        parts.extend(project_html(p, pre) for p in side)
        parts.append("</div></div></section>")
    for key, title in (("education", "학력"), ("certs", "자격·수상")):
        if ev.get(key):
            parts.append(f'<section><h2>{title}</h2><ul class="plain">' + "".join(f"<li>{e(x)}</li>" for x in ev[key]) + "</ul></section>")
    parts.append(f'<footer>{e(ev.get("updated", ""))} 기준 · 실제 작업 기록(커밋·PR·문서)을 근거로 작성</footer>')
    parts.append("</main></body></html>")
    return "".join(parts)


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--evidence", default=os.path.expanduser("~/careerkit/evidence.json"))
    ap.add_argument("--out", default=os.path.expanduser("~/careerkit/out"))
    ap.add_argument("--check-only", action="store_true")
    a = ap.parse_args()
    with open(a.evidence, encoding="utf-8") as f:
        ev = json.load(f)
    errors, warnings = check(ev)
    for w in warnings:
        print("경고:", w)
    for er in errors:
        print("오류:", er)
    if errors:
        sys.exit(1)
    if a.check_only:
        print(f"점검 끝: 오류 0, 경고 {len(warnings)}")
        return
    os.makedirs(a.out, exist_ok=True)
    with open(os.path.join(a.out, "resume.md"), "w", encoding="utf-8") as f:
        f.write(render_md(ev))
    with open(os.path.join(a.out, "portfolio.html"), "w", encoding="utf-8") as f:
        f.write(render_html(ev))
    print(f"→ {a.out}/resume.md, {a.out}/portfolio.html (경고 {len(warnings)})")


if __name__ == "__main__":
    main()
