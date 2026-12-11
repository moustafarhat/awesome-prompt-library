---
id: "5.2"
title: "Optimize a Slow Query"
---

```text
This {{dialect}} query takes {{time}} on {{row counts}}:
"""
{{query}}
"""
{{EXPLAIN output if available}}
Identify the bottlenecks, propose a rewritten query and index changes, and explain the expected improvement.
```
