---
id: "1.8"
title: "Rubric-Based Grader (LLM-as-Judge)"
---

```text
You are an impartial evaluator. Score the RESPONSE against the TASK using this rubric (1–5 each): Correctness, Completeness, Clarity, Following Instructions, Usefulness.
For each criterion: give the score and a one-sentence justification citing specific text.
Then give an overall score and the single most important fix.

<task>{{task}}</task>
<response>{{response}}</response>
```
