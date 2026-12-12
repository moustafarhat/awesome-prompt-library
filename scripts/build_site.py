#!/usr/bin/env python3
"""Build the static website into _site/ from the files in prompts/. Standard library only.

    python scripts/build_site.py                 # writes _site/
    python scripts/build_site.py --out DIR       # another output folder
    SITE_URL=https://example.org/x python scripts/build_site.py   # absolute URL for canonical links / sitemap

Preview locally:  python -m http.server 8000 --directory _site
Pages: index, one page per category, one page per prompt (fill-in variables, copy, open in an AI),
search.json, llms.txt, llms-full.txt, sitemap.xml, robots.txt, 404.html.
"""
from __future__ import annotations

import html
import json
import os
import re
import shutil
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from build import CONTRIBUTION_TYPES, ROOT, contributor_summary, describe, first_code_block, load, load_contributors, rel  # noqa: E402

SITE_URL = os.environ.get("SITE_URL", "https://moustafarhat.github.io/awesome-prompt-library").rstrip("/")
REPO_URL = "https://github.com/moustafarhat/awesome-prompt-library"
NAME = "Awesome Prompt Library"
TAGLINE = "220+ structured, copy-paste-ready AI prompts: role, context, constraints and output format in every one."
ASSETS = Path(__file__).resolve().parent / "site_assets"
VAR_RE = re.compile(r"\{\{([^{}]+)\}\}")


# ---------- small Markdown subset: paragraphs, lists, quotes, fences, **bold**, *em*, `code`, [links](url) ----------

def inline(text: str) -> str:
    out, last = [], 0
    for m in re.finditer(r"`([^`]+)`", text):  # code spans first, so their content is not formatted
        out.append(_fmt(text[last:m.start()]))
        out.append(f"<code>{html.escape(m.group(1))}</code>")
        last = m.end()
    out.append(_fmt(text[last:]))
    return "".join(out)


def _fmt(s: str) -> str:
    s = html.escape(s, quote=False)
    s = re.sub(r"\[([^\]]+)\]\((https?://[^)\s]+|#[^)\s]*)\)", lambda m: f'<a href="{html.escape(m.group(2))}">{m.group(1)}</a>', s)
    s = re.sub(r"\*\*(.+?)\*\*", r"<strong>\1</strong>", s)
    s = re.sub(r"(?<![\w*])\*(?!\s)(.+?)(?<!\s)\*(?![\w*])", r"<em>\1</em>", s)
    return s


def markdown(md: str) -> str:
    lines, out, i = md.split("\n"), [], 0
    while i < len(lines):
        line = lines[i]
        m = re.match(r"^<details>\s*<summary>(.*?)</summary>\s*$", line.strip())
        if m:  # collapsed example block, as suggested in CONTRIBUTING / issue #3
            out.append(f'<details class="example"><summary>{inline(m.group(1))}</summary>')
            i += 1
            continue
        if line.strip() == "</details>":
            out.append("</details>")
            i += 1
            continue
        if line.startswith("```"):
            j = i + 1
            while j < len(lines) and not lines[j].startswith("```"):
                j += 1
            code = "\n".join(lines[i + 1:j])
            out.append(f'<div class="block"><button class="copy" type="button">Copy</button><pre><code>{html.escape(code)}</code></pre></div>')
            i = j + 1
        elif re.match(r"^(\d+\.|[-*]) ", line):
            ordered = line[0].isdigit()
            items = []
            while i < len(lines) and re.match(r"^(\d+\.|[-*]) ", lines[i]):
                items.append(re.sub(r"^(\d+\.|[-*]) ", "", lines[i]))
                i += 1
            tag = "ol" if ordered else "ul"
            out.append(f"<{tag}>" + "".join(f"<li>{inline(x)}</li>" for x in items) + f"</{tag}>")
        elif line.startswith(">"):
            quote = []
            while i < len(lines) and lines[i].startswith(">"):
                quote.append(lines[i].lstrip(">").strip())
                i += 1
            out.append(f'<blockquote>{inline(" ".join(q for q in quote if q))}</blockquote>')
        elif line.strip():
            para = []
            while i < len(lines) and lines[i].strip() and not re.match(r"^(```|>|\d+\. |[-*] |</?details)", lines[i].strip()):
                para.append(lines[i])
                i += 1
            out.append(f"<p>{inline(' '.join(para))}</p>")
        else:
            i += 1
    return "\n".join(out)


# ---------- helpers ----------

def slugify(s: str) -> str:
    s = re.sub(r"[^\w\s-]", "", s.lower().replace(".", "-"), flags=re.UNICODE)
    return re.sub(r"[\s_]+", "-", s).strip("-")[:70]


META_VARS = {"variable", "variables"}  # prompts that *talk about* {{variable}} syntax, not inputs


def prompt_vars(prompt: str) -> list[str]:
    return [v for v in dict.fromkeys(v.strip() for v in VAR_RE.findall(prompt)) if v.lower() not in META_VARS]


def title_html(s: str) -> str:
    return inline(s)


def title_text(s: str) -> str:
    return s.replace("`", "")


def esc(s: str) -> str:
    return html.escape(s, quote=True)


def plain(md: str, limit: int = 160) -> str:
    s = re.sub(r"\{\{([^{}]+)\}\}", r"[\1]", md)
    s = re.sub(r"[`*_>#]|\s+", " ", s).strip()
    s = re.sub(r"\s+", " ", s)
    return s if len(s) <= limit else s[: limit - 1].rsplit(" ", 1)[0] + "…"


def page(*, title: str, description: str, path: str, body: str, depth: int, og_type: str = "website", base: str | None = None) -> str:
    up = base if base is not None else "../" * depth  # 404.html is served at any depth, so it uses absolute links
    canonical = f"{SITE_URL}/{path}"
    return f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{esc(title)}</title>
<meta name="description" content="{esc(description)}">
<link rel="canonical" href="{esc(canonical)}">
<meta property="og:type" content="{og_type}">
<meta property="og:title" content="{esc(title)}">
<meta property="og:description" content="{esc(description)}">
<meta property="og:url" content="{esc(canonical)}">
<meta property="og:image" content="{SITE_URL}/assets/social-preview.png">
<meta name="twitter:card" content="summary_large_image">
<meta http-equiv="Content-Security-Policy" content="default-src 'self'; img-src 'self' data:; style-src 'self'; script-src 'self'; connect-src 'self'; base-uri 'none'; form-action 'none'">
<link rel="icon" href="{up}assets/favicon.svg" type="image/svg+xml">
<link rel="stylesheet" href="{up}assets/style.css">
<link rel="alternate" type="text/plain" title="llms.txt" href="{up}llms.txt">
<script src="{up}assets/app.js" defer></script>
</head>
<body>
<header class="top"><div class="wrap">
<a class="brand" href="{up}index.html"><span aria-hidden="true">🧠</span> {NAME}</a>
<nav><a href="{up}index.html#categories">Categories</a><a href="{up}c/00-the-prompting-cheat-sheet/index.html">Cheat sheet</a><a href="{REPO_URL}">GitHub ★</a></nav>
</div></header>
<main class="wrap">
{body}
</main>
<footer class="wrap foot">
<p>Free under <a href="{REPO_URL}/blob/main/LICENSE">CC0 1.0</a>: copy, change and use these prompts anywhere. <a href="{REPO_URL}/blob/main/CONTRIBUTING.md">Add a prompt</a> · <a href="{up}llms.txt">llms.txt</a> · <a href="{up}prompts.json">prompts.json</a> · <a href="{up}prompts.csv">prompts.csv</a></p>
</footer>
</body>
</html>
"""


# ---------- build ----------

def build(out: Path) -> dict:
    sections = load()
    if out.exists():
        shutil.rmtree(out)
    (out / "assets").mkdir(parents=True)
    for f in ASSETS.iterdir():
        shutil.copy2(f, out / "assets" / f.name)
    shutil.copy2(ROOT / ".github" / "social-preview.png", out / "assets" / "social-preview.png")
    shutil.copy2(ROOT / "prompts.json", out / "prompts.json")
    shutil.copy2(ROOT / "prompts.csv", out / "prompts.csv")

    cats, prompts = [], []
    for s in sections:
        m = s["meta"]
        cat = {"meta": m, "intro": s["intro"], "slug": s["path"].name, "items": []}
        for it in s["items"]:
            pid = it["meta"].get("id")
            entry = {"id": pid, "title": it["meta"]["title"], "body": it["body"], "src": rel(it["path"]), "cat": cat, "author": it["meta"].get("author")}
            if pid:
                entry["slug"] = f"{slugify(pid)}-{slugify(entry['title'])}"
                entry["prompt"] = first_code_block(it["body"])
                prompts.append(entry)
            cat["items"].append(entry)
        cats.append(cat)

    for i, p in enumerate(prompts):
        write(out / "p" / p["slug"] / "index.html", prompt_page(p, prompts[i - 1] if i else None, prompts[i + 1] if i + 1 < len(prompts) else None))
    for c in cats:
        write(out / "c" / c["slug"] / "index.html", category_page(c))
    write(out / "index.html", index_page(cats, prompts))
    write(out / "404.html", page(title=f"Not found · {NAME}", description=TAGLINE, path="404.html", depth=0, base=SITE_URL + "/",
                                 body=f'<section class="hero"><h1>Page not found</h1><p><a href="{SITE_URL}/index.html">Back to all prompts</a></p></section>'))
    write(out / "search.json", json.dumps([{"t": f"{p['id']} {title_text(p['title'])}", "c": p["cat"]["meta"]["title"], "u": f"p/{p['slug']}/index.html", "x": plain(p["prompt"], 400).lower()} for p in prompts], ensure_ascii=False, separators=(",", ":")))
    write(out / "llms.txt", llms_txt(cats))
    write(out / "llms-full.txt", llms_full(cats))
    urls = ["index.html"] + [f"c/{c['slug']}/" for c in cats] + [f"p/{p['slug']}/" for p in prompts]
    write(out / "sitemap.xml", '<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'
          + "".join(f"  <url><loc>{SITE_URL}/{u if u != 'index.html' else ''}</loc></url>\n" for u in urls) + "</urlset>\n")
    write(out / "robots.txt", f"User-agent: *\nAllow: /\nSitemap: {SITE_URL}/sitemap.xml\n")
    write(out / ".nojekyll", "")
    return {"prompts": len(prompts), "categories": len(cats), "pages": len(prompts) + len(cats) + 2}


def write(path: Path, content: str) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(content, encoding="utf-8", newline="\n")


def prompt_page(p: dict, prev: dict | None, nxt: dict | None) -> str:
    c = p["cat"]
    variables = prompt_vars(p["prompt"])
    rest = p["body"]
    m = re.search(r"```[^\n]*\n.*?\n```", rest, re.S)
    rest = (rest[:m.start()] + rest[m.end():]).strip() if m else rest
    highlighted = VAR_RE.sub(lambda v: f'<mark class="var">{{{{{v.group(1)}}}}}</mark>', html.escape(p["prompt"], quote=False))
    fields = "".join(
        f'<label><span>{esc(v)}</span><textarea rows="1" data-var="{esc(v)}" placeholder="{esc(v)}"></textarea></label>' for v in variables
    )
    fill = (f'<details class="fill" open><summary>Fill in the {len(variables)} variable{"s" if len(variables) != 1 else ""}</summary>'
            f'<div class="fields">{fields}</div><p class="hint">Your text stays in this browser tab. Nothing is sent anywhere.</p></details>') if variables else ""
    nav = '<nav class="pager">' + (f'<a href="../{prev["slug"]}/index.html">← {esc(prev["id"])} {title_html(prev["title"])}</a>' if prev else "<span></span>") \
        + (f'<a href="../{nxt["slug"]}/index.html">{esc(nxt["id"])} {title_html(nxt["title"])} →</a>' if nxt else "<span></span>") + "</nav>"
    intro_warning = markdown(c["intro"]) if c["intro"].startswith(">") else ""
    body = f"""<p class="crumbs"><a href="../../index.html">All prompts</a> › <a href="../../c/{c['slug']}/index.html">{esc(c['meta']['title'])}</a></p>
<article class="prompt">
<h1><span class="pid">{esc(p['id'])}</span> {title_html(p['title'])}</h1>
{intro_warning}
{fill}
<div class="block main" data-template="{esc(p['prompt'])}">
<div class="actions">
<button class="copy primary" type="button">Copy prompt</button>
<a class="open" data-ai="chatgpt" href="https://chatgpt.com/?q={esc(_q(p['prompt']))}" rel="noopener" target="_blank">Open in ChatGPT</a>
<a class="open" data-ai="claude" href="https://claude.ai/new?q={esc(_q(p['prompt']))}" rel="noopener" target="_blank">Open in Claude</a>
</div>
<pre><code>{highlighted}</code></pre>
</div>
{markdown(rest) if rest else ""}
{f'<p class="byline">Contributed by <a href="https://github.com/{esc(p["author"])}">@{esc(p["author"])}</a></p>' if p.get("author") else ""}
<p class="meta"><a href="{REPO_URL}/blob/main/{esc(p['src'])}">View or improve this prompt on GitHub</a> · <a href="{REPO_URL}/issues/new?template=submit-prompt.yml">Submit your own prompt</a></p>
</article>
{nav}"""
    return page(title=f"{title_text(p['title'])}: AI prompt · {NAME}", description=plain(p["prompt"]), path=f"p/{p['slug']}/", body=body, depth=2, og_type="article")


def _q(s: str) -> str:
    from urllib.parse import quote
    return quote(s, safe="")


def category_page(c: dict) -> str:
    m = c["meta"]
    parts = [f'<p class="crumbs"><a href="../../index.html">All prompts</a></p>', f"<h1>{esc(m['title'])}</h1>"]
    if c["intro"]:
        parts.append(markdown(c["intro"]))
    cards = []
    for it in c["items"]:
        if it["id"]:
            cards.append(f'<a class="card" href="../../p/{it["slug"]}/index.html"><span class="pid">{esc(it["id"])}</span><strong>{title_html(it["title"])}</strong><span class="snip">{esc(plain(it["prompt"], 120))}</span></a>')
        else:
            if cards:
                parts.append('<div class="cards">' + "".join(cards) + "</div>")
                cards = []
            parts.append(f'<section class="guide"><h2>{title_html(it["title"])}</h2>{markdown(it["body"])}</section>')
    if cards:
        parts.append('<div class="cards">' + "".join(cards) + "</div>")
    n = sum(1 for it in c["items"] if it["id"])
    desc = f"{n} copy-paste-ready prompts for {m['title']}." if n else plain(c["intro"] or m["title"])
    return page(title=f"{m['title']} prompts · {NAME}" if n else f"{m['title']} · {NAME}", description=desc, path=f"c/{c['slug']}/", body="\n".join(parts), depth=2)


def contributors_block(prompts: list[dict]) -> str:
    rows = contributor_summary(load())
    maint = load_contributors().get("maintainers", [])
    people = "".join(
        f'<li><a href="https://github.com/{esc(r["login"])}">@{esc(r["login"])}</a> '
        + " ".join(f'<span class="count" title="{esc(describe(t, n))}">{CONTRIBUTION_TYPES[t][0]} {esc(describe(t, n))}</span>' for t, n in r["types"].items())
        + "</li>"
        for r in rows
    )
    lead = "Thank you to everyone who added a prompt, translated, or improved the library." if rows else "Be the first community contributor: your name goes right here."
    by = (" Maintained by " + ", ".join(f'<a href="https://github.com/{esc(m)}">@{esc(m)}</a>' for m in maint) + ".") if maint else ""
    return (f'<section class="contrib"><h2>Contributors</h2><p>{lead} '
            f'<a class="cta" href="{REPO_URL}/issues/new?template=submit-prompt.yml">Submit a prompt</a> (no git needed).{by}</p>'
            + (f"<ul>{people}</ul>" if people else "") + "</section>")


def index_page(cats: list[dict], prompts: list[dict]) -> str:
    grid = "".join(
        f'<a class="cat" href="c/{c["slug"]}/index.html"><span class="num">{c["meta"].get("number", "+")}</span><strong>{esc(c["meta"]["title"])}</strong>'
        f'<span class="count">{sum(1 for i in c["items"] if i["id"]) or "guide"}{" prompts" if any(i["id"] for i in c["items"]) else ""}</span></a>'
        for c in cats
    )
    listing = "".join(
        f'<section class="list"><h2><a href="c/{c["slug"]}/index.html">{esc(c["meta"]["title"])}</a></h2><ul>'
        + "".join(f'<li><a href="p/{i["slug"]}/index.html"><span class="pid">{esc(i["id"])}</span> {title_html(i["title"])}</a></li>' for i in c["items"] if i["id"])
        + "</ul></section>"
        for c in cats if any(i["id"] for i in c["items"])
    )
    body = f"""<section class="hero">
<h1>{len(prompts)} AI prompts that actually work</h1>
<p class="lead">Structured, copy-paste-ready prompts for ChatGPT, Claude, Gemini, Copilot, Cursor, Midjourney and any other model. Every prompt has a role, context, constraints and an output format. Fill in the <mark class="var">{{{{variables}}}}</mark>, copy, done.</p>
<div class="search"><input id="q" type="search" placeholder="Search {len(prompts)} prompts: code review, cold email, SQL, essay…" aria-label="Search prompts" autocomplete="off"><ol id="results" hidden></ol></div>
</section>
<h2 id="categories">Categories</h2>
<div class="cats">{grid}</div>
{contributors_block(prompts)}
<h2>All prompts</h2>
<div class="lists">{listing}</div>"""
    return page(title=f"{NAME}: {len(prompts)} structured, copy-paste-ready AI prompts", description=TAGLINE, path="", body=body, depth=0)


def llms_txt(cats: list[dict]) -> str:
    lines = [f"# {NAME}", "", f"> {TAGLINE} Free under CC0. Each prompt has {{{{variables}}}} to fill in and works with any capable LLM.", "",
             f"Source: {REPO_URL}. All prompts as JSON: {SITE_URL}/prompts.json. Full text of every prompt: {SITE_URL}/llms-full.txt.", ""]
    for c in cats:
        lines.append(f"## {c['meta']['title']}")
        lines.append("")
        if not any(i["id"] for i in c["items"]):
            lines.append(f"- [{c['meta']['title']}]({SITE_URL}/c/{c['slug']}/): {plain(c['intro'] or c['meta']['title'], 120)}")
        for i in c["items"]:
            if i["id"]:
                lines.append(f"- [{i['id']} {title_text(i['title'])}]({SITE_URL}/p/{i['slug']}/): {plain(i['prompt'], 110)}")
        lines.append("")
    return "\n".join(lines)


def llms_full(cats: list[dict]) -> str:
    lines = [f"# {NAME}", "", f"> {TAGLINE}", "", f"Source: {REPO_URL} (CC0 1.0). Replace every {{{{variable}}}} with your own details.", ""]
    for c in cats:
        lines += [f"## {c['meta']['title']}", ""]
        if c["intro"]:
            lines += [c["intro"], ""]
        for i in c["items"]:
            head = f"### {i['id']} {i['title']}" if i["id"] else f"### {i['title']}"
            url = f"\nURL: {SITE_URL}/p/{i['slug']}/" if i["id"] else ""
            lines += [head + url, "", i["body"], ""]
    return "\n".join(lines)


def main() -> int:
    out = ROOT / "_site"
    if "--out" in sys.argv:
        out = Path(sys.argv[sys.argv.index("--out") + 1]).resolve()
    stats = build(out)
    print(f"Site built in {out}: {stats['prompts']} prompt pages, {stats['categories']} category pages")
    return 0


if __name__ == "__main__":
    sys.exit(main())
