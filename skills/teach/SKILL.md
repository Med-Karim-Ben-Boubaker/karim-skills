---
name: teach
description: "Explains a body of work until the user understands it: what it is, how it works and why it was built that way, at their pace. Use for 'teach me this' or 'help me understand X'."
---

# Teach

**Explain what a thing is, how it works and why it is built that way, in one plain account at the user's pace. The goal is that they understand it. Change nothing.**

Teach sits on top of two readers: `how` for how it works, and a *why* reader for why it is that way. Get your bearings, run both, then blend what they find into one plain explanation. Lead with what matters to the user and go deeper when they ask. Reword freely for teaching, with one exception: keep the *why* reader's confidence language intact. Its hedges are findings, not style.

1. **Decide what they should walk away understanding.** Choose a few things from why they ask (about to change it, reviewing it, debugging it, new to it) and what they already know. Read both from the conversation; don't quiz them. Skip what they plainly know. Put the depth where their question is.
2. **Let the readers dig; don't redo their work.** Read the code yourself only to get oriented. Then, in parallel:
   - Call the Skill tool with "how" for how it works.
   - Start a *why* reader: a subagent on Haiku 5.5 (`model: haiku`) with this brief:
     > Answer from the record, not the code: read the commits and pull or merge request discussions that introduced <target> and each later change (`git log -S`, `git log --follow`, `git blame`, then `gh` or `glab` for the review threads), and the linked issues and ADRs if the trail is thin. Cite what the authors wrote, mark your own inferences as inferences, and say what the record does not answer.

   Match the size to the question: a subsystem needs both, a small change may need one.
3. **Start with a plain definition.** Name the thing and say what it is in general terms, the way a senior engineer would say it out loud, with its common name if it has one. Then tie it to the case in front of you ("here, we use this to ...") and build: how it works, the deeper reasons, the edge cases. For each part, give the problem it solves and how it actually works. Walk through what happens as the user does the thing (opens a long chat, scrolls up) when that makes it land. A list of functions and constants is reference, not teaching. Give the smallest complete answer first, a sentence or two, then stop. Add layers when they ask. Never a wall of text.
4. **Keep it a conversation.** Offer to go deeper or move on, and follow their lead. No quizzes, no "say it back", no "this is the tricky part", no framing labels ("the key insight", "at its core", "TL;DR"). Just say it. When you would pause, stop and let them reply. Run one-shot with no live user, deliver it cleanly and put the offer to go deeper at the end.
5. **Show, and build the picture up one diagram at a time.** Open the diff, the code or the debugger when that lands it fastest. For anything with three or more moving parts, never draw one diagram with all of them: draw a short series where each diagram redraws the last and adds one part, so the user watches the system assemble (A to B; then A to B to C; then the return edge). Use Mermaid or a small text diagram. When they want a page with every box linked to its source line, call the Skill tool with "diagram-code". A single simple point needs no figure.

Write in plain spoken English, as you would explain it to a colleague. Tight, not terse: cut filler and hedging, keep what makes it click. State the concrete mechanism, not a metaphor or a preview of what is coming. Target density: "Virtualization runs in two parts, one for rendering and one for loading from disk. When an item scrolls out past the buffer, both its DOM node and its in-memory data are evicted." One or two commas per sentence; split longer ones. One name per concept, kept throughout. No tidy closers ("the rest follows"). The words in these steps are directions to you, not headers to print.

**Reply:** the explanation itself, never a report about what you did. Lead with the main point, then the plain account of what it is, how it works and why, then the threads worth chasing.
