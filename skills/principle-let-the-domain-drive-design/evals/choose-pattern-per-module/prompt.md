---
tags: [skill-creator]
max_turns: 30
timeout_seconds: 900
allowed_tools: [Read, Glob, Grep, Skill, Write, Edit, Bash]
---

We're adding two modules to our Python backend. (a) An admin area where staff maintain the list of branch offices, their contact people and opening hours. (b) Premium calculation for home-insurance policies: the premium depends on region, building use, discounts and caps that the actuaries change a few times a year, it is the thing our customers pay us for, and every calculation has to be reproducible for an audit years later. My colleague wants one consistent style for both: aggregates, repositories, hexagonal architecture, unit tests everywhere. How should we build each module, and how should we test each?
