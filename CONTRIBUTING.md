# Contributing to Awesome Prompt Library

Thanks for helping make this the most useful prompt library on GitHub! 🎉

## What makes a prompt worth adding

A prompt gets accepted if it is:

- **Useful** — solves a real, recurring task.
- **Specific** — includes role/context, a clear task, constraints, and an output format.
- **Reusable** — user-specific parts are written as `{{variables}}`.
- **Tested** — you've run it on at least one current model and got consistently good results.
- **Original** — not a duplicate or a light rewording of an existing prompt.
- **Safe** — no jailbreaks, no attempts to bypass model safety, nothing harmful or deceptive.

## Format

Each prompt is one Markdown file in the folder of its category, for example `prompts/07-marketing-seo/`. Name it with the next number in that folder and a short slug, e.g. `12-your-prompt-title.md`:

````markdown
---
id: "7.12"
title: "Your Prompt Title"
---

```text
Your prompt here, with {{variables}} for anything the user should replace.
```
````

- `id` is the category number plus the file's position in the folder. The build checks that they match, so to move a prompt, rename the files.
- Keep titles short (2–6 words). Add an optional one-line note under the code block only if it helps.
- Then run `python scripts/build.py`. It regenerates `README.md` and `prompts.json` and tells you if anything is wrong. Don't edit `README.md` by hand: the top and bottom live in `templates/`, the sections in `prompts/`.

### Preview the website (optional)

```
python scripts/build_site.py
python -m http.server 8000 --directory _site
```

Then open http://localhost:8000. The site is rebuilt and deployed automatically when changes reach `main`.

## Pull request checklist

- [ ] Prompt is a new file in the right `prompts/` folder, with a matching `id`
- [ ] I ran `python scripts/build.py` and committed `README.md` and `prompts.json`
- [ ] Uses `{{variables}}` for user inputs
- [ ] I tested it on: (model names)
- [ ] It isn't a duplicate
- [ ] One prompt (or one tightly related set) per PR

## New categories

Open an issue first using the **New category** template so we can discuss it.

## Translations

Translations of the README into other languages are very welcome. Create `README.<lang-code>.md` (e.g. `README.es.md`) and add a link at the top of `README.md`.
