---
tags: [skill-creator]
max_turns: 30
timeout_seconds: 900
allowed_tools: [Read, Glob, Grep, Skill, Write, Edit, Bash]
---

I sketched our architecture and want to check I understood hexagonal right. My drawing: FRONTEND -> a Port (doing command ops and reading ops) -> Adapter1 (goes to the backend) or Adapter2 (fake database / fake backend). Adapter1 points into one big Port in the backend, and from that Port three adapters go out to SQL, NoSQL and 'any datastorage'. Separately an MCP APP -> its own Port -> Adapter1 (into that same backend Port) or Adapter2 (fake backend). Is this a correct understanding? Tell me what each box is officially called and what I got wrong.
