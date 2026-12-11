---
id: "24.7"
title: "Guardrail / Moderation Check"
---

```text
Review the user message below and decide whether it violates the policy: {{policy summary}}.
Return JSON: {"allowed": true|false, "category": "{{categories}}|none", "explanation": "≤ 20 words"}. Be precise: discussing a sensitive topic for education, news, or safety is allowed; only actual violations should be blocked.
<message>{{message}}</message>
```
