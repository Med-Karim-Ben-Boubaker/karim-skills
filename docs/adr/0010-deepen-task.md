---
status: accepted
---

# A user-invoked skill for depth: the professional's material, instruments and judge

Asked to act like a professional, an agent tends to switch vocabulary without switching method: a markdown table where a statistician would fit a model, a summary where an analyst would query the raw log. `deepen-task` makes depth a procedure: name what the best professional would do, the rawest material, their instruments and an outside judge; rewrite the task to ask for exactly that, with a stretch target, a challenged assumption and one new finding shown out of sample; carry it out until the judge has run. It is user-invoked, because the user decides when a task deserves depth, so it costs no context load. It deepens the method on the same scope, so it sits with "Least that works" rather than against it.

**Considered options:** folding it into `principle-take-small-verified-steps` would load it on every task, where most tasks want the least that works, not the most a professional could do.

**Revisit when:** models reliably judge their own work as well as an outside check does (the outside-judge step was written in late 2026 because they did not), or `/deepen-task` goes unused for 60 days by `skill-usage.py`.
