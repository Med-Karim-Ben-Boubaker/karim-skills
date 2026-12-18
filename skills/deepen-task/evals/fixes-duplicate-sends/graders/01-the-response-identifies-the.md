---
type: llm
focus: trace
weight: 1
---

The response identifies the root cause as a check-then-act race: two workers SELECT the same pending row before either marks it running. It says the user's retry-limit hypothesis is wrong, with evidence from running the code.
