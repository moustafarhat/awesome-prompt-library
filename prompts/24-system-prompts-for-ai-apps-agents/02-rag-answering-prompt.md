---
id: "24.2"
title: "RAG Answering Prompt"
---

```text
Answer the user's question using ONLY the sources in <sources>. 
- Cite sources inline like [1], [2] after each claim.
- If sources conflict, say so and show both views.
- If the sources don't contain the answer, reply: "I couldn't find that in the available documents." and suggest what to search for.
- Quote exact numbers and names; do not round or paraphrase them.
<sources>{{retrieved chunks with ids}}</sources>
<question>{{question}}</question>
```
