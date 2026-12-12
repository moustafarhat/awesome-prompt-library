#!/usr/bin/env python3
"""Build README.md, prompts.json and prompts.csv from the files in prompts/. Standard library only.

    python scripts/build.py           # write README.md, prompts.json and prompts.csv
    python scripts/build.py --check   # exit 1 if they are out of date or a prompt file is invalid

Layout:
    templates/header.md                 everything above the table of contents
    templates/footer.md                 everything after the last section
    prompts/<NN-category>/_category.md  section heading (frontmatter) + intro text
    prompts/<NN-category>/<NN-slug>.md  one prompt: frontmatter (id, title) + body
"""
from __future__ import annotations

import csv
import io
import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
PROMPTS = ROOT / "prompts"
TEMPLATES = ROOT / "templates"
SEPARATOR = "\n\n---\n\n"
AUTHOR_RE = re.compile(r"[A-Za-z0-9](?:[A-Za-z0-9]|-(?=[A-Za-z0-9])){0,38}")  # a GitHub username
SUBMIT_FORM = ROOT / ".github" / "ISSUE_TEMPLATE" / "submit-prompt.yml"
CONTRIBUTORS = ROOT / "contributors.json"
CONTRIBUTION_TYPES = {  # type -> (emoji, one, many); prompts come from each prompt's author field
    "prompt": ("📝", "prompt", "prompts"),
    "translation": ("🌍", "translation", "translations"),
    "example": ("💡", "example", "examples"),
    "code": ("🛠️", "code change", "code changes"),
    "docs": ("📖", "docs change", "docs changes"),
    "review": ("👀", "review", "reviews"),
    "idea": ("🤔", "idea", "ideas"),
}


def describe(t: str, n: int) -> str:
    _, one, many = CONTRIBUTION_TYPES[t]
    return f"{n} {one if n == 1 else many}"


# ---------- tiny frontmatter reader/writer (keys are flat; values are JSON or bare strings) ----------

def read_doc(path: Path) -> tuple[dict, str]:
    text = path.read_text(encoding="utf-8").replace("\r\n", "\n")
    if not text.startswith("---\n"):
        raise ValueError(f"{rel(path)}: missing frontmatter")
    end = text.index("\n---\n", 4)
    meta: dict = {}
    for line in text[4:end].split("\n"):
        if not line.strip():
            continue
        key, _, value = line.partition(":")
        value = value.strip()
        meta[key.strip()] = json.loads(value) if value[:1] in '"[{' or value in ("true", "false", "null") or re.fullmatch(r"-?\d+", value) else value
    body = text[end + 5:]
    return meta, body.strip("\n")


def write_doc(path: Path, meta: dict, body: str) -> None:
    lines = ["---"] + [f"{k}: {json.dumps(v, ensure_ascii=False)}" for k, v in meta.items()] + ["---", "", body.strip("\n"), ""]
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text("\n".join(lines), encoding="utf-8", newline="\n")


def rel(path: Path) -> str:
    return path.relative_to(ROOT).as_posix()


# ---------- GitHub heading anchors ----------

def github_anchor(heading: str) -> str:
    """Same rule GitHub uses: lowercase, drop punctuation and emoji, spaces become hyphens."""
    s = heading.strip().lower()
    s = re.sub(r"[^\w\- ]", "", s, flags=re.UNICODE)
    return s.replace(" ", "-")


# ---------- load ----------

def load() -> list[dict]:
    sections = []
    for folder in sorted(p for p in PROMPTS.iterdir() if p.is_dir()):
        meta, intro = read_doc(folder / "_category.md")
        items = []
        for f in sorted(p for p in folder.glob("*.md") if p.name != "_category.md"):
            m, body = read_doc(f)
            items.append({"meta": m, "body": body, "path": f})
        sections.append({"meta": meta, "intro": intro, "items": items, "path": folder})
    return sections


def validate(sections: list[dict]) -> list[str]:
    errors, ids = [], set()
    for s in sections:
        m = s["meta"]
        if "heading" not in m:
            errors.append(f"{rel(s['path'])}/_category.md: missing 'heading'")
        for i, it in enumerate(s["items"], 1):
            where = rel(it["path"])
            if not it["meta"].get("title"):
                errors.append(f"{where}: missing 'title'")
            pid = it["meta"].get("id")
            if pid is None:
                continue  # guide text (cheat sheet, chains) has no id
            if pid in ids:
                errors.append(f"{where}: duplicate id {pid}")
            ids.add(pid)
            want = f"{m.get('number')}.{i}"
            if pid != want:
                errors.append(f"{where}: id is {pid}, expected {want} from its position (rename files to reorder)")
            if "```" not in it["body"]:
                errors.append(f"{where}: no code block with the prompt")
            author = it["meta"].get("author")
            if author is not None and not (isinstance(author, str) and AUTHOR_RE.fullmatch(author)):
                errors.append(f"{where}: author must be a GitHub username without @, got {author!r}")
    errors += check_submit_form(sections)
    errors += check_contributors()
    return errors


def load_contributors() -> dict:
    if not CONTRIBUTORS.exists():
        return {"maintainers": [], "contributions": []}
    return json.loads(CONTRIBUTORS.read_text(encoding="utf-8"))


def check_contributors() -> list[str]:
    try:
        data = load_contributors()
    except json.JSONDecodeError as e:
        return [f"contributors.json: invalid JSON ({e})"]
    errors = []
    for login in data.get("maintainers", []):
        if not AUTHOR_RE.fullmatch(str(login)):
            errors.append(f"contributors.json: maintainer {login!r} is not a GitHub username")
    for i, c in enumerate(data.get("contributions", []), 1):
        where = f"contributors.json: contribution #{i}"
        if not AUTHOR_RE.fullmatch(str(c.get("login", ""))):
            errors.append(f"{where}: login {c.get('login')!r} is not a GitHub username")
        if c.get("type") not in CONTRIBUTION_TYPES or c.get("type") == "prompt":
            errors.append(f"{where}: type must be one of {sorted(set(CONTRIBUTION_TYPES) - {'prompt'})} (prompts are credited with the author field)")
        if not str(c.get("what", "")).strip():
            errors.append(f"{where}: 'what' is empty")
    return errors


def contributor_summary(sections: list[dict]) -> list[dict]:
    """One entry per person: counts per contribution type, prompts first. Maintainers excluded."""
    data = load_contributors()
    people: dict[str, dict[str, int]] = {}
    for s in sections:
        for it in s["items"]:
            a = it["meta"].get("author")
            if a:
                people.setdefault(a, {}).setdefault("prompt", 0)
                people[a]["prompt"] += 1
    for c in data.get("contributions", []):
        people.setdefault(c["login"], {}).setdefault(c["type"], 0)
        people[c["login"]][c["type"]] += 1
    maint = {m.lower() for m in data.get("maintainers", [])}
    order = list(CONTRIBUTION_TYPES)
    rows = [{"login": k, "types": {t: v[t] for t in order if t in v}} for k, v in people.items() if k.lower() not in maint]
    rows.sort(key=lambda r: (-sum(r["types"].values()), r["login"].lower()))
    return rows


def render_contributors(sections: list[dict]) -> str:
    data = load_contributors()
    rows = contributor_summary(sections)
    out = []
    if rows:
        cells = []
        for r in rows:
            badges = " ".join(f'<span title="{describe(t, n)}">{CONTRIBUTION_TYPES[t][0]}{n if n > 1 else ""}</span>' for t, n in r["types"].items())
            cells.append(
                f'<td align="center" valign="top" width="14%"><a href="https://github.com/{r["login"]}">'
                f'<img src="https://github.com/{r["login"]}.png?size=100" width="72" alt="@{r["login"]}"><br><sub><b>@{r["login"]}</b></sub></a><br>{badges}</td>'
            )
        table = ["<table>"]
        for i in range(0, len(cells), 7):
            table.append("  <tr>" + "".join(cells[i:i + 7]) + "</tr>")
        table.append("</table>")
        out.append("\n".join(table))
        out.append(" · ".join(f"{e} {many}" for e, _, many in CONTRIBUTION_TYPES.values()))
    else:
        out.append("*No community contributors yet. Be the first!*")
    if data.get("maintainers"):
        out.append("Maintained by " + ", ".join(f"[@{m}](https://github.com/{m})" for m in data["maintainers"]) + ".")
    return "\n\n".join(out)


def check_submit_form(sections: list[dict]) -> list[str]:
    """The issue form's category dropdown must list exactly the numbered categories, in order."""
    if not SUBMIT_FORM.exists():
        return []
    text = SUBMIT_FORM.read_text(encoding="utf-8")
    block = re.search(r"id: category\n.*?options:\n((?:[ ]{6,}- [^\n]*\n?)+)", text, re.S)
    found = [json.loads(x) if x.startswith('"') else x for x in re.findall(r"^[ ]+- (.+?)[ ]*$", block.group(1), re.M)] if block else []
    want = [s["meta"]["title"] for s in sections if s["meta"].get("number") is not None and s["meta"]["number"] > 0]
    if found != want:
        return [f"{rel(SUBMIT_FORM)}: category options don't match prompts/ folders. Expected, in order: {want}"]
    return []


# ---------- render ----------

def render_toc(sections: list[dict]) -> str:
    entries = [s["meta"] for s in sections if s["meta"].get("toc", True)]
    half = (len(entries) + 1) // 2
    rows = ["## 📚 Table of Contents", "", "| # | Category | # | Category |", "|---|---|---|---|"]
    for i in range(half):
        cells = []
        for e in (entries[i], entries[i + half] if i + half < len(entries) else None):
            if e:
                cells += [str(e["number"]), f"[{e['title']}](#{github_anchor(e['heading'])})"]
            else:
                cells += ["", ""]
        rows.append("| " + " | ".join(cells) + " |")
    return "\n".join(rows)


def render_section(s: dict) -> str:
    parts = [f"## {s['meta']['heading']}"]
    if s["intro"]:
        parts.append(s["intro"])
    for it in s["items"]:
        pid, title = it["meta"].get("id"), it["meta"]["title"]
        credit = f"\n\n<sub>Contributed by [@{it['meta']['author']}](https://github.com/{it['meta']['author']})</sub>" if it["meta"].get("author") else ""
        parts.append(f"### {pid + ' ' if pid else ''}{title}\n{it['body']}{credit}")
    return "\n\n".join(parts)


def render_readme(sections: list[dict]) -> str:
    header = (TEMPLATES / "header.md").read_text(encoding="utf-8").strip("\n")
    footer = (TEMPLATES / "footer.md").read_text(encoding="utf-8").strip("\n").replace("<!-- contributors -->", render_contributors(sections))
    blocks = [header, render_toc(sections)] + [render_section(s) for s in sections] + [footer]
    return SEPARATOR.join(blocks) + "\n"


def first_code_block(body: str) -> str:
    m = re.search(r"```[^\n]*\n(.*?)\n```", body, re.S)
    return m.group(1) if m else ""


def prompt_records(sections: list[dict]) -> list[dict]:
    out = []
    for s in sections:
        for it in s["items"]:
            if it["meta"].get("id") is None:
                continue
            prompt = first_code_block(it["body"])
            out.append({
                "id": it["meta"]["id"],
                "title": it["meta"]["title"],
                "category": s["meta"]["title"],
                "prompt": prompt,
                "variables": sorted(v for v in set(re.findall(r"\{\{([^}]+)\}\}", prompt)) if v.strip().lower() not in ("variable", "variables")),
                "author": it["meta"].get("author"),
                "path": rel(it["path"]),
            })
    return out


def render_json(sections: list[dict]) -> str:
    return json.dumps(prompt_records(sections), ensure_ascii=False, indent=2) + "\n"


def render_csv(sections: list[dict]) -> str:
    # Starts with a UTF-8 byte order mark so Excel opens accented and non-Latin text correctly.
    buffer = io.StringIO(newline="")
    buffer.write("\ufeff")
    fields = ["id", "title", "category", "prompt", "variables"]
    writer = csv.DictWriter(buffer, fieldnames=fields, lineterminator="\n", quoting=csv.QUOTE_ALL)
    writer.writeheader()
    for record in prompt_records(sections):
        row = {field: record[field] for field in fields}
        row["variables"] = json.dumps(row["variables"], ensure_ascii=False, separators=(",", ":"))
        writer.writerow(row)
    return buffer.getvalue()


def main() -> int:
    check = "--check" in sys.argv[1:]
    sections = load()
    errors = validate(sections)
    if errors:
        print("\n".join(errors), file=sys.stderr)
        return 1
    outputs = {ROOT / "README.md": render_readme(sections), ROOT / "prompts.json": render_json(sections), ROOT / "prompts.csv": render_csv(sections)}
    stale = []
    for path, content in outputs.items():
        current = path.read_text(encoding="utf-8").replace("\r\n", "\n") if path.exists() else None
        if current != content:
            if check:
                stale.append(path.name)
            else:
                path.write_text(content, encoding="utf-8", newline="\n")
    if stale:
        print(f"Out of date: {', '.join(stale)}. Run: python scripts/build.py", file=sys.stderr)
        return 1
    count = sum(1 for s in sections for it in s["items"] if it["meta"].get("id") is not None)
    print(f"{'Checked' if check else 'Built'}: {count} prompts in {sum(1 for s in sections if s["meta"].get("toc", True))} sections")
    return 0


if __name__ == "__main__":
    sys.exit(main())
