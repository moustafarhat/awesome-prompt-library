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

Add your prompt under the correct category in `README.md`, numbered after the last prompt in that section:

````markdown
### 7.12 Your Prompt Title
```text
Your prompt here, with {{variables}} for anything the user should replace.
```
````

Keep titles short (2–6 words). Add an optional one-line note under the code block only if it helps.

## Pull request checklist

- [ ] Prompt is in the right category and correctly numbered
- [ ] Uses `{{variables}}` for user inputs
- [ ] I tested it on: (model names)
- [ ] It isn't a duplicate
- [ ] One prompt (or one tightly related set) per PR

## New categories

Open an issue first using the **New category** template so we can discuss it.

## Translations

Translations of the README into other languages are very welcome. Create `README.<lang-code>.md` (e.g. `README.es.md`) and add a link at the top of `README.md`.
