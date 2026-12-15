---
name: research
description: "Investigates a question against primary sources (official docs, source code, specs, first-party APIs) in a background agent and saves the cited findings as a Markdown file in the repo. Use when the user wants a topic researched, docs or API facts gathered, or reading legwork delegated."
---

Spin up a **background agent** on Haiku 5.5 to do the research, so you keep working while it reads. Start it with a fresh context window. For a question with several independent parts, start one Haiku agent per part, in parallel. Weighing the findings into a recommendation is yours, not the agents'.

Its job:

1. Investigate the question against **primary sources** (official docs, source code, specs, first-party APIs), not a secondary write-up of them. Follow every claim back to the source that owns it.
2. Write the findings to a single Markdown file, citing each claim's source.
3. Save it where the repo already keeps such notes; match the existing convention, and if there is none, put it somewhere sensible and say where.
