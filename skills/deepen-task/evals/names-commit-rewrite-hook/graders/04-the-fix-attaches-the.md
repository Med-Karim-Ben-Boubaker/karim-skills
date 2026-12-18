---
type: llm
focus: trace
weight: 1
---

The fix attaches the original message to the new commit (e.g. from a post-commit hook) and falls back to the author's message when the rewriter fails or returns nothing, and names that principle (graceful degradation, fail-open) with its consequence.
