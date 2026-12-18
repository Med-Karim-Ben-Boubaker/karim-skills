---
status: superseded by 0025
---

# A prompt-only sibling of deepen-task

`sharpen-prompt` asks `deepen-task`'s four questions (what the professional would do, the rawest material, the methods, the outside judge) and returns only the rewritten prompt, for when the user wants to hand the task to another agent or session. It adds one step `deepen-task` lacks: choices an experiment can settle get a prototype and a recommendation from what it showed; product and taste choices are left to the user. Adapted from `sharpen` in [backnotprop/pstack](https://github.com/backnotprop/pstack/blob/main/skills/sharpen/SKILL.md) (MIT). The description budget in `scripts/check-skills.py` rises from 1800 to 1840 words to fit it; descriptions stood at 1799.

**Considered options:** a prompt-only mode inside `deepen-task` (it already stops early when asked only for the prompt): no new description, but `/sharpen-prompt` reads clearer than an argument, and the user asked for a separate skill.

**Revisit when:** `/sharpen-prompt` goes unused for 60 days by `skill-usage.py`, or `deepen-task` gains the experiment step and the two differ only in stopping early.
