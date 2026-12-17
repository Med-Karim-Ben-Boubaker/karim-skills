---
name: sharpen-prompt
description: "Rewrites a prompt to be deeper, not bigger: the best professional's raw material, methods and outside judge, plus experiments for choices data can settle. Returns only the prompt. Use when the user asks to sharpen a prompt."
---

The user wants a **deeper** version of a task, not a bigger one, written as a prompt they can hand to an agent. This skill only writes that prompt; it does not do the work. To write the prompt and carry it out, use `deepen-task`.

The task is what the user passed with the skill, or the last task in the conversation.

## 1. Name what the professional would do

Answer four questions, each with a concrete name, never a category:

1. **What the top professional would do** here that the user is not asking for.
2. **The rawest material** they would start from, instead of what has already been digested for the user: the event log over the dashboard, the source over the summary.
3. **The specific methods and tools** they would use.
4. **The outside judge**: what, other than the agent or the user, would show the result is right. A test suite, held-out data, a benchmark, a measurement.

Look up what you can (the code, the data, the docs, the tools on this machine) before answering.

## 2. Split the choices

List the open choices in the task and sort each one:

- **An experiment can settle it**: the rewritten prompt asks the agent to prototype it (`prototype`), run it, and recommend an option from what it observed.
- **No experiment can settle it** (product direction, taste, priorities): the prompt leaves it to the user and says so.

## 3. Write the prompt

Rewrite the user's request into one prompt that asks for exactly the four things from step 1 and the experiments from step 2, and names the choices left to the user. Keep the user's scope.

**Done** when the user has the four answers and the rewritten prompt in a code block, ready to paste.
