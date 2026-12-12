# Contributing to Awesome Prompt Library

Thanks for helping make this the most useful prompt library on GitHub! 🎉

## Two ways to add a prompt

1. **The form (no git needed).** Open a **[Submit a prompt](https://github.com/moustafarhat/awesome-prompt-library/issues/new?template=submit-prompt.yml)** issue. A maintainer reviews it and adds the `approved` label, which opens a pull request with your prompt automatically. The commit is authored by you, so you appear as a contributor on GitHub.
2. **A pull request.** Add a file under `prompts/` as described below.

Either way you are credited: tick "Credit me" in the form, or add `author: "your-github-username"` to the file's frontmatter, and the website and README show "Contributed by @you" under the prompt.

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
author: "your-github-username"
---

```text
Your prompt here, with {{variables}} for anything the user should replace.
```
````

- `author` is optional: your GitHub username without `@`. It adds "Contributed by @you" under the prompt.
- `id` is the category number plus the file's position in the folder. The build checks that they match, so to move a prompt, rename the files.
- Keep titles short (2–6 words). Add an optional one-line note under the code block only if it helps.
- Then run `python scripts/build.py`. It regenerates `README.md`, `prompts.json` and `prompts.csv` and tells you if anything is wrong. Don't edit `README.md` by hand: the top and bottom live in `templates/`, the sections in `prompts/`.

### Preview the website (optional)

```
python scripts/build_site.py
python -m http.server 8000 --directory _site
```

Then open http://localhost:8000. The site is rebuilt and deployed automatically when changes reach `main`.

## Pull request checklist

- [ ] Prompt is a new file in the right `prompts/` folder, with a matching `id`
- [ ] I ran `python scripts/build.py` and committed `README.md`, `prompts.json` and `prompts.csv`
- [ ] Uses `{{variables}}` for user inputs
- [ ] I tested it on: (model names)
- [ ] It isn't a duplicate
- [ ] One prompt (or one tightly related set) per PR

## New categories

Open an issue first using the **New category** template so we can discuss it.

## Translations

Translations of the README into other languages are very welcome. Create `README.<lang-code>.md` (e.g. `README.es.md`) and add a link at the top of `README.md`.

## For maintainers: approving form submissions

1. Read the submission. If it needs changes, ask in the issue.
2. Add the `approved` label. The **Prompt from issue** workflow creates the file, rebuilds `README.md`, `prompts.json` and `prompts.csv`, and opens a pull request authored by the submitter. If something is wrong (unknown category, duplicate title, prompt too short), it explains the problem in the issue and removes the label.
3. Merge with **Create a merge commit**, not squash, so the submitter stays the commit author.

Pull requests opened by the workflow don't trigger other workflows, so the **Check prompts** run doesn't appear on them. The workflow runs the same `build.py --check` itself before opening the pull request.

## For maintainers: crediting contributions that aren't prompts

Prompts are credited automatically from each prompt's `author` field. For translations, examples, code, docs, reviews or ideas, add an entry to `contributors.json` when you merge the pull request:

```json
{ "login": "their-github-username", "type": "translation", "what": "Spanish README", "pr": 14 }
```

`type` is one of `translation`, `example`, `code`, `docs`, `review`, `idea`. Then run `python scripts/build.py`: the Contributors section in the README and on the website is regenerated, and `--check` fails if an entry is invalid.

Or do both from the pull request, with a comment:

- `/credit <type> <what>` adds the entry for the pull request's author and rebuilds, e.g. `/credit translation Spanish README`.
- `/build` only rebuilds `README.md`, `prompts.json` and `prompts.csv`, for when a contributor forgot to.

Both push a commit to the pull request branch. Only people with write access can use them. For pull requests from forks they need the `PR_COMMANDS_TOKEN` secret; see the top of `.github/workflows/pr-commands.yml`.
