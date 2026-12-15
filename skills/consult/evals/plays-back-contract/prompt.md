---
tags: [skill-creator]
max_turns: 30
timeout_seconds: 900
allowed_tools: [Read, Glob, Grep, Skill, Write, Edit, Bash]
---

We've been consulting on letting customers cancel part of an order. Here's where we landed (my answers to your earlier rounds):

- Only Order lines of an Order that is still placed or packed can be cancelled. Once shipped, it's a return, not a cancellation, and that's out of scope.
- Cancelling an Order line refunds that line's price through PayCo straight away. Shipping is not refunded unless every line is cancelled.
- If the last Order line is cancelled, the whole Order becomes cancelled.
- If PayCo fails, the line stays cancelled and support gets an alert; the customer sees "refund pending".
- The warehouse must stop packing a cancelled line. They read orders from our API today.
- Must ship within two weeks.

That's everything from me. Wrap it up.

Input files: GLOSSARY.md, docs/adr/0001-payco-for-payments.md, src/orders.py, src/refunds.py
