---
tags: [skill-creator]
max_turns: 60
timeout_seconds: 1500
allowed_tools: [Read, Glob, Grep, Skill, Write, Edit, Bash, WebSearch, WebFetch]
---

Sharpen this into a deeper prompt I can hand to another agent. Only the prompt, don't do the work: search shows prices and stock up to a day stale because nightly_sync.py copies the whole products table to Elasticsearch, which takes 3 hours. app_write_path.py shows how we write. A teammate wants to add es.update right after the DB write.

Input files: nightly_sync.py, app_write_path.py
