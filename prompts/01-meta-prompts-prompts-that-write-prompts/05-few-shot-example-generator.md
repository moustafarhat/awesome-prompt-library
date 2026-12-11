---
id: "1.5"
title: "Few-Shot Example Generator"
---

```text
I need few-shot examples for this task: {{task description}}.
Generate {{5}} diverse input→output example pairs that:
- cover the easy case, the hard case, and at least 2 edge cases
- vary in length, style, and topic
- show the exact output format: {{format}}
Return them wrapped in <example> tags so I can paste them into a prompt.
```
