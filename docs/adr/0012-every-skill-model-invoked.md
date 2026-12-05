---
status: accepted
---

# Every skill is model-invoked, so workers can load it

Twelve skills were user-invoked (`disable-model-invocation: true` for Claude Code, `policy.allow_implicit_invocation: false` for Codex) to keep their descriptions out of every session's context. The flag also blocks the Skill tool, so a worker `/implement` started on a child ticket could not load `/implement` itself and stopped; the orchestrator had to paste the workflow text into the worker's brief instead. ADRs 0004 and 0010 made `write-walkthrough` and `deepen-task` user-invoked for the same context saving.

**Decision.** No skill sets either flag. Every description is model-facing, with a "Use when" line. Skills that act on shared state (`implement`, `write-spec`, `plan-large-work`, `set-up-repo`) trigger only when the user, a calling skill or a worker's brief asks for them, not on a topic match. `scripts/check-skills.py` fails on either flag and caps the descriptions' total at 1800 words (it was 1200 for model-invoked descriptions only; the twelve added 532, for 1703).

**Considered options:** keep the flags and paste workflow text into worker briefs: no context cost, but the brief drifts from the skill and the worker can't load the skill's other files the same way. Move workflows into plain files a skill points at: workers read them, but `/name` stops working for them.

**Revisit when:** one of the twelve fires on its own when nobody asked for it, or the always-loaded descriptions crowd the context enough to change which skill the agent picks.
