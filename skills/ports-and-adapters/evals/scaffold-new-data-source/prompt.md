---
tags: [skill-creator]
max_turns: 30
timeout_seconds: 900
allowed_tools: [Read, Glob, Grep, Skill, Write, Edit, Bash]
---

We have a FastAPI backend for a home-insurance quote app (src/quotes/, use cases call things directly right now). I need to add flood-zone data from an external WMS/REST service (https://flood.example.gov/api/zones?lon=&lat=) so the quote can tell if a property is in a flood zone. A teammate will build the UI part at the same time and must not wait for me. Write the Python files for this into the current folder (port, adapters, tests, use case wiring), keep it small.
