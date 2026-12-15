---
name: implement
description: "Implements a ticket from the issue tracker: a standalone ticket on its own branch with a merge request the user approves, or a spec on a feature branch whose child tickets workers build and auto-merge. Use when the user, a calling skill or a worker's brief asks to implement, build or work a named ticket or spec."
---

Build the ticket the user names. **If it has child tickets, it is a spec: follow [SPEC.md](SPEC.md)**, which runs the states below for each child in a worker of its own. Otherwise build it here. The work moves through the **ticket states** below; at each step, know which state you are in, do what it says, and leave it when its exit holds. Say the state to the user as you enter it ("Building #123").

## Two guards

These two always hold; everything else is guidance.

1. **A ticket first.** The work is a ticket on the issue tracker (`docs/agents/issue-tracker.md`; on a local tracker, a ticket file). Without one, stop and offer `/write-issue`. If the reference is ambiguous, ask.
2. **Its own worktree.** The work is built in a git worktree of its own, never in the main checkout (the first line of `git worktree list`). Use the worktree the environment gave you, or create one in the `.worktrees/` folder beside the main checkout: `git worktree add <main>/../.worktrees/<repo>-<issue> -b <branch> <base>`, where `<main>` is the first path of `git worktree list` and `<repo>` is its folder name. The worktree, the branch and the issue number agree.

## Where the work starts and lands

Branches follow **GitFlow-lite**: GitFlow's feature and hotfix branches, no `develop` or `release/*`, and a tag is a release. Names are **Conventional Branch** names, lowercase. The ticket's intent decides the row; the repo's own docs win where they name things otherwise.

| Intent | Base | Branch | Merge request into | Merge |
|---|---|---|---|---|
| A ticket that stands alone | default branch | `<kind>/<issue>-<slug>` | default branch | squash |
| A child of a spec | the feature branch | `<kind>/<issue>-<slug>` | the feature branch | squash |
| A spec ([SPEC.md](SPEC.md) makes its **feature branch**) | default branch | `feature/<spec>-<slug>` | default branch, after its last child | merge commit |
| A **hotfix** to what production runs | the release tag production runs | `hotfix/<issue>-<slug>` | default branch, once the fix is tagged | merge commit |

`<kind>` is the ticket's kind: `feature`, `bugfix` or `chore`, as in `chore/123-export-streaming`. Each merge into the default branch leaves it working; a child's merge into a feature branch leaves the feature branch working for the tickets it blocks.

## Ticket states

```
Ready → Claimed → Building ⇄ Reviewing → Proving → Waiting → Merged → Done
                     ↑                       │          │
                     └──── Failed proof ─────┘          └ conflict: sync, stay Waiting
```

| State | Do | Leave when |
|---|---|---|
| **Ready** | Fetch the ticket, state its title, read its `## Brief`, and pick its row above. A ticket with children is a spec: go to [SPEC.md](SPEC.md) | Guard 1 holds and the row is known |
| **Claimed** | Assign the ticket to yourself. Create or enter the worktree from the row's base, on the row's branch. For a child of a spec whose feature branch does not exist yet, create `feature/<spec>-<slug>` from the default branch and push it first | Guard 2 holds and `git merge-base HEAD <base>` is the base's tip |
| **Building** | Load the principles (below), then build by the ticket's kind (**Building by kind**, below), one commit per verified step. After the first push, open a draft merge request into the row's target with only the `Closes #<issue>` line (`Refs #<issue>` into a feature branch) | Every scenario and criterion is built and the tests of what changed pass |
| **Reviewing** | Run what the work earns (**Hardening by signal**, below), each in a fresh subagent on Opus 5.5 at effort `medium`, so it meets the work without your assumptions | Every break and finding is fixed, answered, or raised as an open question; a fix goes back to Building |
| **Proving** | Sync with the target (below), then `prove-change` on every criterion of the `## Brief` | Each criterion is Proven or Unproven with its reason; a Failed one goes back to Building |
| **Waiting** | `write-pr` writes the body from the proofs; mark the merge request ready; watch it (below) | The user approves it. A child's merge into a feature branch needs no approval: it leaves once the merge request is ready and free of conflicts |
| **Merged** | Merge through the tracker (below); close the ticket as **After the merge** in `docs/agents/issue-tracker.md` says; a spec's parent closes when its feature branch merges ([SPEC.md](SPEC.md)) | The ticket is closed on the tracker |
| **Done** | Delete the branch, local and remote. Remove the worktree if you created it, with the tool you created it with; one you were given stays for its owner (the `workers` rule). Report | `git worktree list` and `git branch` show nothing of yours |

**Stopping early**, from any state: unassign the ticket and comment where it stands, so the next run can pick it up.

**The report** names the merge request, what you closed and removed, and each criterion with its proof mark. End by telling the user `/write-walkthrough` gives them steps to check the work themselves.

## Reference

**Building by kind.** What the ticket does picks the row, whatever its label says: a prefactor filed under a feature spec builds as a chore. The brief is the fence: build what it names and nothing else. An idea beyond it goes in the report under **Noticed, not done**. A scenario its table lacks, such as a failure mode the spec names for this slice, is an open question (below), and the build carries on with the rows it has.

| Kind | Build |
|---|---|
| `bug` | `tdd`'s loop: the failing test that reproduces the bug (the check its `## Diagnosis` names, at a seam that reaches it), then the fix where it first went wrong |
| `feature` | One row of the brief's scenarios table at a time: build it until it works, then test it at the level its row names (`tdd`, **Testing a scenario**) |
| `chore`, or any ticket that changes no behaviour (a prefactor, a migration batch) | The change itself; the tests that already cover the code are its check |

A feature that changes behaviour and whose brief has no scenarios table gets one first, mapped with `map-scenarios` and appended to the ticket as `write-issue`'s SCENARIOS.md says. When a person is driving this run, they approve it before you build; as a worker, build from it and list it under `## Open questions`.

**Hardening by signal.** Each pass costs a subagent and a round of fixes, so a ticket gets the passes its change earns.

| Pass | Runs when |
|---|---|
| `break-change` on the diff since the base | A feature whose table has a failure, edge or resilience row; a bug whose diagnosis names bad input, a limit or a dependency fault; any change that touches auth, money, secrets or personal data |
| `remove-comments`, then `review-code` against the base, both axes | A ticket that stands alone |
| `review-code` against the base, **Spec** axis alone | A child of a spec: it is the check that finds behaviour nobody asked for. `remove-comments` and the Standards axis run once on its feature branch ([SPEC.md](SPEC.md), **Integrating**); when the children were worked one by one, `/implement` on the spec after the last one runs it |

`break-change`'s tests are requested work: commit the ones that held. A break whose outcome the spec or brief states goes back to Building with its red test. A break with no stated outcome is an **open question**: post it on the ticket with its test, keep that test out of the branch, and list it under `## Open questions` in the merge request body, where the user meets it before they approve. A review finding is fixed or answered as `review-code` says (**Acting on findings**), the answers in your report.

**Principles.** Before the first change, call the Skill tool with `principle-keep-it-simple`, `principle-fix-root-causes`, `principle-test-what-breaks` and `principle-take-small-verified-steps`, plus what the work needs: `principle-design-the-core` for types, data and where code lives; `principle-design-for-operations` for jobs, pipelines, config and deployment; `principle-let-models-judge` whenever the work touches code that calls an LLM.

**Checks**, as `principle-take-small-verified-steps` says, with the commands under `### Checks` in `AGENTS.md` or `CLAUDE.md`: the one test of the scenario or cycle you are on; the tests of what changed, with typecheck and lint on changed files, once the work is synced; the checks its pipeline runs (the full suite, lint, typecheck), never evals, once, locally, before a merge request into the default branch is marked ready. Evals run only when the work changed a prompt, model, model setting or tool and the user asked for a measurement.

**Commits.** Follow `### Commits` in `AGENTS.md` or `CLAUDE.md`; without one, a short imperative title and a body that says why. Refactors and behaviour changes go in separate commits. Each commit says `Refs #<issue>`, never `Closes`. Hooks always run: when one rejects a commit, fix what it found.

**Merge requests.** A GitHub pull request or a GitLab merge request; the commands are under **Pull requests** or **Merge requests** in `docs/agents/issue-tracker.md`. A tracker with neither merges locally, on the same approval.

- **Sync**: merge the latest target into the branch, resolve the conflicts, rerun the tests the merge touched, and push. Into the default branch, the pipeline's checks named under **Checks** run here; mark the merge request ready only when they pass.
- **Watch**: run `python3 watch-merge-request.py <github|gitlab> <number>` (next to this file) in the background; it exits printing `conflict`, `merged` or `closed`. On `conflict`, sync unasked and watch again; ask the user only when both sides' changes cannot both be kept. The tracker's state of your own merge request is your only coordination with other agents.
- **Merge into the default branch on the user's approval**: they merge it on the tracker, or say a clear yes naming it. Then merge with the tracker's command and the row's merge style (`gh pr merge`, `glab mr merge`), never locally or by a push to the target. A conflict fix after the approval needs no second one. A child's merge into a feature branch waits for no one: once it is ready, merge it the same way, or leave the merge to the spec run that started you.
