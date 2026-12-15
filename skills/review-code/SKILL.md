---
name: review-code
description: "Reviews the changes since a fixed point (commit, branch, tag, merge-base) in two parallel subagents: Standards (coding standards and principle checks) and Spec (what the issue asked for). Use when reviewing a branch, a PR or work in progress, or asked to 'review since X'."
---

Two-axis review of the change between `HEAD` and a fixed point the user supplies:

- **Standards**: does the code conform to this repo's documented coding standards?
- **Spec**: does the code faithfully implement the originating issue / spec?

Both run as **parallel subagents** so they don't pollute each other's context, then this skill aggregates their findings. Start every subagent with a fresh context window. A caller may ask for one axis alone: `implement` asks for **Spec** on a child of a spec, whose feature branch gets both axes once.

The issue tracker should have been provided to you (`### Issue tracker` in `AGENTS.md` or `CLAUDE.md`). If not, tell the user to run `/set-up-repo`.

## Process

### 1. Pin the fixed point

Whatever the user said is the fixed point (a commit SHA, branch name, tag, `main`, `HEAD~5`, etc.). If they didn't specify one, ask for it.

Capture the diff command once: `git diff <fixed-point>...HEAD` (three-dot, so the comparison is against the merge-base). Also note the list of commits via `git log <fixed-point>..HEAD --oneline`.

Before going further, confirm the fixed point resolves (`git rev-parse <fixed-point>`) and the diff is non-empty. A bad ref or empty diff should fail here, not inside two parallel subagents.

### 2. Identify the spec source

Look for the originating spec, in this order:

1. Issue references in the commit messages (`#123`, `Closes #45`, GitLab `!67`, etc.), fetched via the workflow in the tracker doc.
2. A path the user passed as an argument.
3. A spec file under `docs/`, `specs/`, or `.scratch/` matching the branch name or feature.
4. If nothing is found, ask the user where the spec is. If they say there isn't one, skip the **Spec** subagent and report "no spec available".

### 3. Identify the standards sources

Search the repo for every file that documents how code should be written. When `CODING_STANDARDS.md` or `CONTRIBUTING.md` exists, it must be on the list.

On top of whatever the repo documents, the Standards axis always carries the **baseline**: the checks that follow from the principle skills and `tdd`'s FIRST tests, plus three Fowler smells (_Refactoring_, ch.3) no principle covers. It applies even when a repo documents nothing. Two rules bind it:

- **The repo overrides.** A documented repo standard always wins; where it endorses something the baseline would flag, suppress the check.
- **Always a judgement call.** Each check is a labelled heuristic ("possible duct tape"), never a hard violation. Like any standard here, skip anything tooling already enforces.

The checks are in [baseline.md](baseline.md), each as *signal* → *fix*, grouped under the skill that holds its reasoning. The Standards subagent reads it in step 4.

### 4. Spawn the two subagents in parallel

Issue both subagent calls together, in the foreground, each on Opus 5.5 at effort `medium`, and aggregate the reports they return.

**Standards subagent prompt** should include:

- The full diff command and commit list.
- The list of standards-source files you found in step 3, **plus the absolute path of [baseline.md](baseline.md)**, to read in full before the diff.
- The brief: "Report, per file/hunk where relevant, (a) every place the diff violates a documented standard: cite the standard (file + the rule); and (b) any baseline check that fires: name it and quote the hunk. Distinguish hard violations from judgement calls: documented-standard breaches can be hard, but baseline checks are always judgement calls, and a documented repo standard overrides the baseline. Skip anything tooling enforces. Under 400 words."

**Spec subagent prompt** should include:

- The diff command and commit list.
- The path or fetched contents of the spec.
- The brief: "Report: (a) requirements the spec asked for that are missing or partial; (b) behaviour in the diff that wasn't asked for (scope creep); a test of a limit, bad input or fault the spec names, or one a `break-change` pass kept, is asked for; (c) requirements that look implemented but where the implementation looks wrong. Quote the spec line for each finding. Under 400 words."

If the spec is missing, skip the Spec subagent and note this in the final report.

### 5. Aggregate

Present the two reports under `## Standards` and `## Spec` headings, verbatim or lightly cleaned. Do **not** merge or rerank findings, because the axes are deliberately separate (see _Why two axes_).

End with a one-line summary: total findings per axis and the worst issue _within each axis_ (if any). Don't pick a single winner across axes: that's the reranking the separation exists to prevent.

## Acting on findings

A reviewer asked for problems always finds some, and fixing every one grows the change: a new abstraction, an option, a test for a case that cannot happen. So a finding is fixed when it is a Spec finding, a hard violation of a documented standard, or a fix that leaves the code smaller or plainly correct. Any other judgement call is answered in one line of your report, with why it stays.

## Why two axes

A change can pass one axis and fail another:

- Code that follows every standard but implements the wrong thing → **Standards pass, Spec fail.**
- Code that does exactly what the issue asked but breaks the project's conventions → **Spec pass, Standards fail.**

Reporting them separately stops one axis from masking another. Whether the software works when run is not a review axis: `prove-change` runs it.
