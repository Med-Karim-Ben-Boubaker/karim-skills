---
name: write-pr
description: "Writes a PR or MR from a fixed template: the tickets it closes, a summary sketch, the proof of each acceptance criterion from running the software (screenshots for visible changes), and merge danger (one-way or two-way door, blast radius). Use when opening, writing or updating a pull request or merge request."
---

## Before you write

- **Read the tickets** this change finishes, with the fetch command in `docs/agents/issue-tracker.md`. Their `## Brief` acceptance criteria are what the proofs must show; a bug's `## Diagnosis` names the command that went red.
- **Get the proofs** from `prove-change`: one entry per criterion with its mark, the command that was run and the captured file. When `HEAD` has moved since, rerun the proofs the new commits touched. When none ran, call the Skill tool with `prove-change` first. A feature branch's merge request into the default branch copies each child's `## Proof` from its merged merge request instead, and reruns nothing.
- **Title** the PR as the change, in the repo's commit format under `### Commits` in `AGENTS.md` or `CLAUDE.md`. The ticket's title says the problem; the PR's says what was done.
- **Open it as a draft** with the first pushed commit, so the ticket shows work in progress, and mark it ready once the proofs are in. The commands are under **Pull requests** in `docs/agents/issue-tracker.md`.

Use this template for writing the PR body:

```markdown
Closes #<ticket>

## Summary

<diagram, diff-sketch, or tree>

## Proof

`<short sha>` · <local, or the dev environment it ran on>

<one entry per acceptance criterion>

**1. <criterion, as a person sees it>** Proven
`<command that was run>`
~~~text
<the output lines that show it>
~~~

**2. <criterion a person sees on screen>** Proven

![<page>](<link>)

**3. <criterion>** Unproven: <why>

## Open questions

<only when there are any: each break with no stated outcome, each scenario the brief lacked, and a scenarios table a worker wrote itself, with the ticket comment that holds it>

## Merge Danger

**Door:** <one-way or two-way>

<optional: description>

**Blast Radius:** <one-word description>

<optional: potential ramifications of merge>
```

## Sections

Skip all preambles and keep prose brief. Use the user's domain language from `GLOSSARY.md`.

### Closes

One line per ticket this PR finishes: `Closes #12` (GitHub needs the keyword before each number; GitLab takes `Closes #12, #13`). The tracker closes them when the PR merges into the default branch. A ticket the PR only touches, or a child whose PR goes into a feature branch, gets `Refs #12`. Never put `Closes` in a commit message.

### Summary

Pick the smallest view that makes the key point clear.

One of: pseudocode for logic, a call tree for control flow, a component tree for UI structure, a shallow file tree for a refactor, Mermaid for interaction or data flow, a `diff` of any of these when the point is what changes, or the whole block when most of it is new. [SUMMARY-VISUALS.md](SUMMARY-VISUALS.md) has an example of each: read it before drawing one.

#### Guidance

Place each visual next to the short text it supports. Keep only the calls, files, props, states, and boundaries a reviewer needs to see what the change does.

One visual is usual; add a second only when the change has two key points.

### Proof

A person reads this section to see the change working: make the proof loud and the text short. One entry per acceptance criterion in the tickets' `## Brief`, in order: the criterion in bold, as a person sees it, its mark, then the command and what it captured on the commit the PR points at. The first line names that commit and where the software ran.

- **A proof is a run of the software**, never a test run: the real command with its real output, or a screenshot. A criterion only a test covers is **Unproven**.
- **Text output**: one block cut to the lines that show the criterion (about eight, `…` marking each cut, secrets redacted).
- **Anything on screen**: the screenshot, uploaded as **Upload a screenshot** in `docs/agents/issue-tracker.md` says.
- **Anything that moves** (an animation, a transition, a flow): the GIF inline, uploaded the same way, with a link to the MP4. A screenshot of a moving criterion is not its proof.
- **The entry is the proof**: at most one caption line under it. A criterion the Summary already shows reads "shown in the Summary".
- **Unproven** stays in the list with its reason. A **Failed** proof blocks ready until the work is fixed and proven again.

### Open questions

What the user has to rule on before they approve, taken from `implement`'s Reviewing state: one line each, linking the ticket comment. A feature branch's merge request collects its children's. Leave the section out when there is none.

### Merge Danger

Describe whether it's a one-way or two-way door. You can walk back through two-way doors, but not one-way doors. A PR that is cheap to roll back is lower risk. Changes that involve destructive actions or hard-to-reverse decisions are one-way doors.

Every merge into the default branch waits for the user's approval; name a one-way door plainly, so that approval is given knowing it. A child's merge into a feature branch does not wait, so the feature branch's merge request repeats each child's one-way doors.

The blast radius is the potential impact or scope of the changes introduced by this PR. Consider all possibilities. Examples are layout shift, breakages for consumers, mobile responsiveness, etc.
