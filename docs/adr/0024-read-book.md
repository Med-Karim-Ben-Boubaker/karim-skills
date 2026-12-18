---
status: accepted
---

# Add read-book

Add `read-book`: one skill that reads a book for the user's goal. It asks what they want from the book and what they already know, sorts chapters into read, skim and skip, and writes notes as flowing prose with page references, the passages to read themselves and recall questions. One skill rather than separate intake, mapping and summary skills, because the user wants one call that runs the whole flow. Notes are prose, not short bullets, because the reasoning between sentences is what lets the user teach and apply an idea. Research behind the design: AI book summaries omit something important in 52–85% of cases (FABLES 2024), so the notes carry page references and the passages to read; recall from memory beats rereading for retention a week later (Roediger & Karpicke 2006). The description budget rises from 2070 to 2120 words to fit it.

**Considered options:** `teach` explains a codebase or body of work in conversation; it has no intake on reading goals, no chapter sorting and no notes file. `research` investigates a question across sources, not one book.

**Revisit when:** it goes unused for 60 days by `skill-usage.py`, or the notes come back as bullet lists or miss what the user needed.
