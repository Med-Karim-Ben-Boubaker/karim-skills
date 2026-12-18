---
name: deepen-task
description: "Does a task like the field's best professional: classifies the problem in expert terms, finds the canonical reference and how strong teams built it, names the raw material, instruments and outside judge, then carries it out until the judge has run. Use to deepen a task, do it like a professional, name a problem, or sharpen a prompt."
---

The user wants a **deeper** version of a task, not a bigger one: the same scope, done with the methods of the best professional in the field, pushed until even that professional could learn something from the result. Depth replaces vocabulary: sounding like a statistician is not depth; fitting the statistician's model is.

A professional's term earns its place by what it carries: the model behind it, the failure it names, the standard solution and the check that proves it. Swapping a plain word for a technical one changes nothing; the facts the term stands for change the work. So every term you use comes with those facts.

The task is what the user passed with the skill, or the last task in the conversation.

## 1. Classify the problem

Read the raw material (the code, the data, the screen, the logs) and work down to the root cause. Then name the problem's **class** with the term the field's practitioners use, and its place in their taxonomy: a lost update → check-then-act race → concurrency; a cluttered settings page → violates progressive disclosure → information architecture.

- When the description fits more than one class, list the two or three candidates, each with the **sign** in the material that tells it apart, check each sign, then pick.
- When the user names a class, treat it as one candidate and test it the same way. A wrong label corrected from the material is a finding.
- When the field has no standard name for the thing, say so and describe it with the nearest established terms. An invented name presented as standard misleads the user.
- Keep the three to six terms that change what gets built. For each: its meaning in one plain sentence, the part of the task it names, the solution family it points to, and the check that shows that solution worked.
- If a neighbouring field solved the same shape of problem under another name, give it one line: what carries over and where the analogy breaks. A claim about how a named company or project does something is a citation like any other: open its source or drop the name.

Done when the class is named, its sign has been checked in the material, and each term carries its solution and its check.

## 2. Find the precedent

The professional's default is the conventional solution; a departure from it needs a stated reason.

- **The canonical reference**: where the field wrote this class and its solution down. A pattern catalog, a standard or RFC, a classic textbook, a vendor's architecture guide, a usability heuristic set.
- **Two or three implementations** by teams known for taste in that field, or by widely used open source. Read their code or docs (search GitHub for the code) and say how each one does it and where they differ.
- Open every source and confirm it says what you cite it for. Cut any you can't confirm.

Done when the conventional solution is named with its sources, and any departure from it has its reason.

## 3. Name what the professional would do

Answer four questions about the task, each with a concrete name, never a category:

1. **What the top professional would do** here that the user is not asking for.
2. **The rawest material** they would start from: event logs over dashboards, the database over the export, the source over the summary, the recordings over the notes.
3. **The methods and instruments** they would use: the model, the test, the database, the profiler, the simulator. Whatever a markdown table or a prose summary would stand in for, name its professional replacement.
4. **The outside judge**: something other than you or the user that shows the result is right. A test suite, held-out data the work never saw, a benchmark, a reproduction from raw data, a type checker, a measurement. Prefer a judge you can run yourself and get a verdict from immediately.

Look up what you can (the code, the data, the docs, the tools on this machine) before answering. The step is done when all four have a name you could act on.

## 4. Rewrite the task

Rewrite the user's request, in the terms from step 1, into a prompt that asks for the conventional solution from step 2 and exactly the four things from step 3, plus:

- **A stretch target.** Set the goal well past the ask (a page that loads in 10 s gets a 200 ms target, not 5 s). Treat it as solvable: when it looks impossible, keep working the problem, and report the measured gap you reached.
- **A challenged assumption.** Name the belief the task rests on ("churn is an onboarding problem") and ask for it to be reproduced from the raw material, adversarially. A belief that fails to reproduce is a finding.
- **New knowledge.** Once inside the raw material, ask for one thing nobody knows yet: the earliest signal, the hidden cause, the blind spot. Ask for it to be shown on data it was not found on.
- **The open choices, sorted.** A choice an experiment can settle gets a prototype (`prototype`), a run, and a recommendation from what it showed. A choice no experiment can settle (product direction, taste, priorities) is named and left to the user.

Show the rewritten prompt to the user in a code block, then carry it out. When the user asked only for the prompt, stop here.

## 5. Carry it out

- Work from the raw material you named. When you can't reach it, ask the user for access; the digested version is what the task is moving away from.
- Use the instruments you named, even where a lighter tool would produce something that looks finished.
- Hold the stretch target. Keep iterating while there is a next idea to try.

**Done** when the outside judge has run and its output is shown: the test result, the held-out score, the measurement, each cited to where it came from. Report the stretch target against what was reached, the assumption's verdict (held or failed, with the evidence), and the new finding with its out-of-sample check. End with **the words gained**: each term from step 1, its one-line meaning and its source.

The final report is **dense**: it opens with the result and the judge's verdict, then the class and its precedent, then the items above, each said once. The rewritten prompt and the working steps were shown earlier; the report cites them, it does not repeat them. Every number, source and caveat stays; narration of what you did goes. Proof mechanics live in `principle-take-small-verified-steps` and `prove-change`.

## Example

Task: "Make the quarterly business review deck; we have churn."

1. Class: not "high churn" but customer retention by cohort, in survival analysis terms: the hazard of cancelling by week since signup. Candidates: involuntary churn (sign: cancellations cluster on failed card payments) vs voluntary churn (sign: usage decays before cancelling); the billing records show which.
2. Precedent: cohort retention curves and Kaplan–Meier survival curves are the standard instruments; dunning (retrying failed payments) is the standard fix for involuntary churn, and billing platforms document their retry schedules.
3. Raw material: the event log and billing records, not the BI dashboard. Instruments: a database for the logs, survival analysis, a simulation of the customer base. Judge: a model fit on the first three quarters that predicts the fourth.
4. Stretch: find the earliest churn signal, weeks before cancellation. Assumption to challenge: "churn is an onboarding problem", reproduced from the event log. New knowledge: a signal not on any current dashboard, shown to predict on the held-out quarter. Open choice left to the user: which segment the deck leads with.
5. The deck reports what survived the judge, and ends with the words gained: hazard, cohort, involuntary churn, dunning.
