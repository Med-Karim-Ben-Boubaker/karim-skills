---
name: deepen-task
description: "Does a task the way the best professional in its field would: names their raw material, instruments and outside judge, rewrites the task to ask for them, and carries it out until the judge has run. Use when the user or a calling skill asks to deepen a task or do it like a professional."
---

The user wants a **deeper** version of a task, not a bigger one: the same scope, done with the methods of the best professional in the field, pushed until even that professional could learn something from the result. Depth replaces vocabulary: sounding like a statistician is not depth; fitting the statistician's model is.

The task is what the user passed with the skill, or the last task in the conversation.

## 1. Name what the professional would do

Answer four questions about the task, each with a concrete name, never a category:

1. **What the top professional would do** here that the user is not asking for.
2. **The rawest material** they would start from: event logs over dashboards, the database over the export, the source over the summary, the recordings over the notes.
3. **The methods and instruments** they would use: the model, the test, the database, the profiler, the simulator. Whatever a markdown table or a prose summary would stand in for, name its professional replacement.
4. **The outside judge**: something other than you or the user that shows the result is right. A test suite, held-out data the work never saw, a benchmark, a reproduction from raw data, a type checker, a measurement. Prefer a judge you can run yourself and get a verdict from immediately.

Look up what you can (the code, the data, the docs, the tools on this machine) before answering. The step is done when all four have a name you could act on.

## 2. Rewrite the task

Rewrite the user's request into a prompt that asks for exactly those four things, plus:

- **A stretch target.** Set the goal well past the ask (a page that loads in 10 s gets a 200 ms target, not 5 s). Treat it as solvable: when it looks impossible, keep working the problem, and report the measured gap you reached.
- **A challenged assumption.** Name the belief the task rests on ("churn is an onboarding problem") and ask for it to be reproduced from the raw material, adversarially. A belief that fails to reproduce is a finding.
- **New knowledge.** Once inside the raw material, ask for one thing nobody knows yet: the earliest signal, the hidden cause, the blind spot. Ask for it to be shown on data it was not found on.

Show the rewritten prompt to the user, then carry it out, unless they asked only for the prompt.

## 3. Carry it out

- Work from the raw material you named. When you can't reach it, ask the user for access; the digested version is what the task is moving away from.
- Use the instruments you named, even where a lighter tool would produce something that looks finished.
- Hold the stretch target. Keep iterating while there is a next idea to try.

**Done** when the outside judge has run and its output is shown: the test result, the held-out score, the measurement, each cited to where it came from. Report the stretch target against what was reached, the assumption's verdict (held or failed, with the evidence), and the new finding with its out-of-sample check. Proof mechanics live in `principle-take-small-verified-steps` and `prove-change`.

## Example

Task: "Make the quarterly business review deck; we have churn."

1. A churn analyst would model retention by cohort, not chart a monthly churn rate. Raw material: the event log and billing records, not the BI dashboard. Instruments: a database for the logs, survival analysis, a simulation of the customer base. Judge: a model fit on the first three quarters that predicts the fourth.
2. Stretch: find the earliest churn signal, weeks before cancellation. Assumption to challenge: "churn is an onboarding problem", reproduced from the event log. New knowledge: a signal not on any current dashboard, shown to predict on the held-out quarter.
3. The deck reports what survived the judge.
