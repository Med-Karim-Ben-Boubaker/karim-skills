---
status: accepted
---

# Add in-your-own-words, from pstack

Add `in-your-own-words`, ported from the skill of the same name in Lauren Tan's pstack (MIT License, Copyright (c) 2026 Lauren Tan; mirrored at [backnotprop/pstack](https://github.com/backnotprop/pstack)). The agent restates the user's goals and the problem they are solving, so a misread surfaces before work starts. It keeps its non-verb name because the user asked for it by that name. The port drops pstack's `disable-model-invocation: true`, which `scripts/check-skills.py` rejects because it stops agents and workers from loading the skill. The description budget rises from 2040 to 2070 words to fit it.

**Considered options:** folding it into `wait-what` or `bro`: those restate the agent's last message to the user; this one restates the user's goals back to them, so they answer different needs.

**Revisit when:** it goes unused for 60 days by `skill-usage.py`, or `consult` already covers the check in practice.
