---
tags: [skill-creator]
max_turns: 30
timeout_seconds: 900
allowed_tools: [Read, Glob, Grep, Skill, Write, Edit, Bash]
---

Let's consult before anyone builds partial cancellation. Here's what's already settled with the business:

- A customer can cancel whole Order lines (not part of a quantity) while the Order is placed or packed. Shipped means it's a return, out of scope.
- Each cancelled line is refunded through PayCo right away; shipping is refunded only when the last line goes, and then the Order is cancelled.
- If PayCo fails, the line stays cancelled, the customer sees "refund pending", and support is alerted.
- For packed Orders, the warehouse removes the line from the parcel; they already agreed to re-read the Order from our API right before shipping.
- We'll start storing the shipping price on the Order.
- The end-to-end tests we care about: cancel one line of a placed order, cancel the last line, and PayCo down.

Ask me whatever you still need before building.

Input files: GLOSSARY.md, docs/adr/0001-payco-for-payments.md, src/orders.py, src/refunds.py
