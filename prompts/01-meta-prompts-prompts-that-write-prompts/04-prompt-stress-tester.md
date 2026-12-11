---
id: "1.4"
title: "Prompt Stress-Tester"
---

```text
Act as a red-team tester for prompts. Here is a prompt that will be used in production:
"""
{{prompt}}
"""
1. List 10 realistic user inputs that would make this prompt fail (ambiguous, adversarial, edge cases, off-topic, very long, other languages).
2. For each, predict how the model would misbehave.
3. Propose a revised prompt that handles all of them, without making it much longer.
```
