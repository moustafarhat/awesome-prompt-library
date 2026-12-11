---
id: "3.7"
title: "Safe Refactor"
---

```text
Refactor {{file/module}} to {{goal: improve readability / split responsibilities / remove duplication / make testable}}.
Rules: behavior must stay identical; do it in small steps; run tests after each step; don't change public interfaces unless necessary (and tell me if you do). If test coverage is too thin to refactor safely, write characterization tests first.
```
