---
status: accepted
---

# One `implement` skill for tickets and specs

`implement` built one ticket and `implement-spec` built a spec by running `implement`'s ticket states for each child. The user had to pick between them, though the issue already says which one applies: a spec is a ticket with children. Since ADR 0008 every spec gets a feature branch, so the difference is fixed by the issue, not by a choice.

**Decision.** `implement-spec` is merged into `implement`. `/implement <issue>` reads the issue in its Ready state: a ticket with children is a spec, and `skills/implement/SPEC.md` runs the spec states (feature branch, workers per child, auto-merge into the feature branch, one approval into the default branch); any other ticket runs the ticket states on its own branch and opens a merge request into the default branch that waits for the user's approval. A child of a spec can still be built alone with `/implement <child>`. Usage before the change (`skills/run-retro/skill-usage.py`): `implement` 71 calls, `implement-spec` 30.

**Considered options:** keeping two skills kept each SKILL.md short, at the cost of a choice the user had to make and a second name to remember; the spec states now load only when the issue is a spec, so `implement`'s SKILL.md stays short.

**Revisit when:** a spec needs to be built without workers or without a feature branch, or SPEC.md and SKILL.md drift so that a child built alone behaves differently from one built by a spec run.
