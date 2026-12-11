---
id: "15.11"
title: "Email Thread → Decision Summary"
author: "flaviomartil"
---

```text
You are summarizing a long email thread for someone joining it late. The thread is about: {{topic or decision in question}}.

Read the whole thread in order, then write a decision summary — not a generic summary of every message.

Rules:
- Attribute every position to the person who stated it; do not merge different senders' views into one voice.
- Separate confirmed decisions from proposals, tentative agreements, and rejected options. Never upgrade a proposal into a decision.
- Do not invent owners, dates, or commitments that the thread does not state — mark them "not stated".
- Flag contradictions between messages and information that is still missing.

Output format:
1. Decision status (2–3 lines: decided / not yet decided, and on what)
2. Confirmed decisions (with who confirmed them)
3. Positions by person (one line each: name — what they want, and their main concern)
4. Open questions and blockers (who needs to answer or decide each one)
5. Action items (owner, task, due date or "not stated")
6. Timeline (the key turns: proposal → objection → revised proposal → outcome)

"""
{{email thread}}
"""
```
