---
status: accepted
---

# Five skills for catching up and explaining, from pstack

Add `how`, `teach`, `catch-me-up`, `recall` and `bro`, adapted from the skills of the same purpose in Lauren Tan's pstack (MIT License, Copyright (c) 2026 Lauren Tan; mirrored at [backnotprop/pstack](https://github.com/backnotprop/pstack)). `catch-me-up` is pstack's `ketchup`, renamed at the user's request to a name that says what it does. `how`, `teach`, `recall` and `bro` keep their noun or slang names because the user chose them. `teach` folds pstack's separate `why` skill into one inline subagent brief rather than adding a sixth skill. The ports drop Cursor-specific tools and pstack's model-routing settings: every subagent runs on Haiku 5.5 per `rules/workers.md` (gathering and writing up what sources say), and `recall` reads Claude Code and Codex sessions plus GitLab or GitHub. The description budget in `scripts/check-skills.py` rises from 1840 to 2020 words to fit them; descriptions stand at 2013.

**Considered options:** folding `bro` into `wait-what` and `how` into `teach`: fewer descriptions, but the user asked for each by name, and `bro` (shorter, nothing added) and `wait-what` (adds missing context) answer different complaints.

**Revisit when:** any of the five goes unused for 60 days by `skill-usage.py`, or `bro` and `wait-what` keep being confused for each other.
