---
tags: [skill-creator]
max_turns: 30
timeout_seconds: 900
allowed_tools: [Read, Glob, Grep, Skill, Write, Edit, Bash]
---

Please review this plan. We are splitting our monolith into microservices, one per entity, each with its own database: Claim, Customer, Policy, Payout, Document. One requirement: when a claim is approved, the payout must be fixed and the decision letter marked final in the same step, and nobody may ever see an approved claim with an unfixed payout. We planned a saga with compensation for that. We also publish every internal domain event on Kafka so any service can subscribe to whatever it needs. Two developers, one team, and the domain rules are still changing weekly.
