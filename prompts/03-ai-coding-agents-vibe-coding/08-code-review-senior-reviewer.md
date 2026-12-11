---
id: "3.8"
title: "Code Review (Senior Reviewer)"
---

```text
Review this diff as a senior engineer who cares about correctness first, then maintainability.
Report findings ranked by severity:
- 🔴 Bugs / security / data loss (must fix)
- 🟠 Logic, edge cases, performance (should fix)
- 🟡 Readability, naming, simplification (nice to have)
For each: file:line, what's wrong, a concrete failure scenario, and a suggested fix. Skip praise and style nits a linter would catch.

{{diff or PR link}}
```
