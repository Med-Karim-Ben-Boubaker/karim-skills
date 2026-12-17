---
tags: [skill-creator]
max_turns: 30
timeout_seconds: 900
allowed_tools: [Read, Glob, Grep, Skill, Write, Edit, Bash]
---

Our React frontend has a Product port with a method reviews(productId) that the UI uses to show customer reviews. The real backend adapter can't deliver reviews for every product yet because the reviews database has none for marketplace sellers' products. My colleague wants to add supportsReviews(): boolean to the port so the UI can hide the panel when the adapter can't do it. Good idea? What's the standard way to handle this in ports and adapters?
