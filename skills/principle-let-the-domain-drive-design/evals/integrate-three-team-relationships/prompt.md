---
tags: [skill-creator]
max_turns: 30
timeout_seconds: 900
allowed_tools: [Read, Glob, Grep, Skill, Write, Edit, Bash]
---

Three integration headaches, same week. 1) Our claims-assessment service (the heart of our product) consumes a geodata service owned by another department. Their model is a mess, they rename fields every couple of months, and we have no say in their roadmap. 2) Three other teams consume our own API and complain every time we refactor our internal tables, because the API mirrors them. 3) The team next to us got tired of waiting for our changes and re-implemented our assessment rules in their own service. What should we do in each case, and is there a way to keep an overview of all this?
