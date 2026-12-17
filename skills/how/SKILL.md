---
name: how
description: "Explains how a part of the codebase works (architecture, runtime flow, which layer owns what) through a read-only subagent. Use for 'how does X work', a walkthrough before changing code, or 'where should this live'."
---

# How

Answer a "how does X work?" question about this codebase.

If the scope is ambiguous, state your reading of it and go ahead. The user can redirect.

## 1. Explain

Start one read-only subagent on Haiku 5.5 (`Explore`, `model: haiku`). Give it the user's question and this brief:

> You are writing an architectural explanation for a senior engineer. Explore the codebase and write an explanation that a senior engineer unfamiliar with this area could read and walk away with a solid mental model. They should understand the architecture well enough to start working in it confidently. Cite each claim with `file:line`. You have read-only access to the codebase.

If the area is large or tangled and the first answer is thin or wrong, rerun the same brief once on Opus 5.5 (`model: opus`, effort `medium`) and say so.

## 2. Present

Present the subagent's output. Light edits for clarity, or to add context from the conversation, are fine. Do not substantially rewrite it.

For *why* the code is shaped this way, use `teach`, which also reads the commit and review history.
