<div align="center">

# 🧠 Awesome Prompt Library

### 220+ structured, copy-paste-ready AI prompts for 2026-era models: role, context, constraints and output format in every one.

**Works with ChatGPT · Claude · Gemini · Grok · DeepSeek · Llama · Mistral · Copilot · Cursor · Midjourney · and any LLM.**

[![Awesome](https://awesome.re/badge.svg)](https://awesome.re)
[![License: CC0-1.0](https://img.shields.io/badge/License-CC0_1.0-lightgrey.svg)](LICENSE)
[![PRs Welcome](https://img.shields.io/badge/PRs-welcome-brightgreen.svg)](CONTRIBUTING.md)
![Prompts](https://img.shields.io/badge/prompts-220%2B-blue)
![Categories](https://img.shields.io/badge/categories-25-purple)

**[🔎 Browse and search all prompts on the website](https://moustafarhat.github.io/awesome-prompt-library/)**: fill in the variables, copy, or open in ChatGPT / Claude.

[English](README.md) · [العربية](README.ar.md) · [Español](README.es.md)

⭐ **If this saves you time, star the repo — it helps others find it.** ⭐

</div>

---

## Why this library is different

Most prompt lists are a pile of one-liners like *"Act as a Linux terminal"*. This library is built differently:

- **Structured, not vague.** Every prompt gives the model a role, context, constraints, and an output format — the four things that make prompts work.
- **Fill-in-the-blank variables.** Anything in `{{double_braces}}` is yours to replace. Everything else is tested wording.
- **Modern use cases.** AI coding agents, `AGENTS.md` / `CLAUDE.md` files, deep research, reasoning models, image & video generation, building AI apps — not just 2023 chat tricks.
- **Model-agnostic.** No jailbreaks, no vendor lock-in. Paste into any capable model.
- **One file per prompt.** Every prompt lives in [`prompts/`](prompts/) with its own link, and all of them are in [`prompts.json`](prompts.json) for apps and scripts or [`prompts.csv`](prompts.csv) for spreadsheet import. The CSV is UTF-8 with a byte order mark (`utf-8-sig` in Python) and has a JSON array in the `variables` column.
- **Free forever.** CC0 public domain. Use it in products, courses, and companies with no attribution required.

> **How to use:** find a category → copy the block → replace the `{{variables}}` → paste into your AI. That's it.
