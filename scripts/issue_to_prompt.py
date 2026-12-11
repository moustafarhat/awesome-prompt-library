#!/usr/bin/env python3
"""Turn a "Submit a prompt" issue into a prompt file. Standard library only.

Reads the issue from environment variables (never from the command line, so issue text is
never interpreted by a shell):

    ISSUE_BODY      the issue body produced by .github/ISSUE_TEMPLATE/submit-prompt.yml
    ISSUE_AUTHOR    GitHub login of the person who opened the issue

    python scripts/issue_to_prompt.py            # writes the file, prints JSON {path, id, title}
    python scripts/issue_to_prompt.py --dry-run  # validates and prints, writes nothing

Exit 1 with a human-readable message on stderr when the submission can't be used.
"""
from __future__ import annotations

import json
import os
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from build import AUTHOR_RE, PROMPTS, load, rel, write_doc  # noqa: E402

FIELDS = {
    "title": "Prompt title",
    "category": "Category",
    "prompt": "Prompt",
    "note": "Note (optional)",
    "tested": "Tested on",
    "credit": "Credit",
}
EMPTY = {"", "_No response_", "None"}


def parse_form(body: str) -> dict[str, str]:
    """Issue forms render as '### <label>\\n\\n<value>' blocks."""
    out: dict[str, str] = {}
    parts = re.split(r"^### (.+)$", body.replace("\r\n", "\n"), flags=re.M)
    by_label = {parts[i].strip(): parts[i + 1].strip() for i in range(1, len(parts) - 1, 2)}
    for key, label in FIELDS.items():
        value = by_label.get(label, "").strip()
        out[key] = "" if value in EMPTY else value
    return out


def unfence(text: str) -> str:
    """Accept a prompt pasted with or without its own ``` fence."""
    m = re.fullmatch(r"```[^\n]*\n(.*?)\n?```", text.strip(), re.S)
    return (m.group(1) if m else text).strip("\n")


def slug(s: str) -> str:
    s = re.sub(r"[^\w\s-]", "", s.lower(), flags=re.ASCII)
    return re.sub(r"[\s_]+", "-", s).strip("-")[:50] or "prompt"


def fail(msg: str) -> int:
    print(msg, file=sys.stderr)
    return 1


def main() -> int:
    body = os.environ.get("ISSUE_BODY", "")
    author = os.environ.get("ISSUE_AUTHOR", "").strip()
    form = parse_form(body)

    title = re.sub(r"\s+", " ", form["title"]).strip().strip("#").strip()
    if not 3 <= len(title) <= 80:
        return fail("The prompt title must be 3 to 80 characters long.")
    prompt = unfence(form["prompt"])
    if len(prompt) < 40:
        return fail("The prompt is too short. Paste the full prompt, with `{{variables}}` for the parts people fill in.")
    if "```" in prompt:
        return fail("The prompt contains a ``` code fence inside it. Remove it (or use ''' instead) so the prompt can be shown as one block.")
    if len(prompt) > 8000:
        return fail("The prompt is longer than 8,000 characters. Please shorten it.")

    sections = [s for s in load() if s["meta"].get("number") is not None]
    match = [s for s in sections if s["meta"]["title"] == form["category"]]
    if not match:
        return fail(f"Unknown category: {form['category']!r}.")
    section = match[0]
    if any(it["meta"].get("title", "").lower() == title.lower() for it in section["items"]):
        return fail(f"There is already a prompt called {title!r} in {form['category']}. Pick another title, or suggest an edit to the existing one.")

    position = len(section["items"]) + 1
    pid = f"{section['meta']['number']}.{position}"
    meta = {"id": pid, "title": title}
    credit = any(re.match(r"\s*- \[x\]", line, re.I) for line in form["credit"].splitlines() if "credit me" in line.lower())
    if credit and AUTHOR_RE.fullmatch(author):
        meta["author"] = author

    text = f"```text\n{prompt}\n```"
    note_bits = []
    if form["note"]:
        note_bits.append(re.sub(r"\s+", " ", form["note"]).strip())
    if form["tested"]:
        note_bits.append(f"*Tested on: {re.sub(r'\s+', ' ', form['tested']).strip()}.*")
    if note_bits:
        text += "\n\n" + " ".join(note_bits)

    path = section["path"] / f"{position:02d}-{slug(title)}.md"
    if "--dry-run" not in sys.argv:
        write_doc(path, meta, text)
    print(json.dumps({"path": rel(path), "id": pid, "title": title, "category": section["meta"]["title"], "author": meta.get("author")}))
    return 0


if __name__ == "__main__":
    sys.exit(main())
