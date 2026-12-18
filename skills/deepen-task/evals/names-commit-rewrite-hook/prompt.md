---
tags: [skill-creator]
max_turns: 60
timeout_seconds: 1500
allowed_tools: [Read, Glob, Grep, Skill, Write, Edit, Bash, WebSearch, WebFetch]
---

Deepen this task: we built a commit-msg hook that rewrites commit messages into our house style with an LLM and keeps the author's original in git notes. I'm writing a team doc and want to call it by its proper industry pattern name: what is this pattern called? Also make the hook production-ready.

Input files: .githooks/commit-msg, fake-rewriter.sh, README.md
