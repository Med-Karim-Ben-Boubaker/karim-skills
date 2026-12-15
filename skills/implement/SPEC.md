# Implementing a spec

A spec is a parent issue whose children are the tickets that implement it (**Children and dependencies** in `docs/agents/issue-tracker.md`). Each child runs the **ticket states** of [SKILL.md](SKILL.md), in a worker of its own; you run the **spec states** below around them. SKILL.md's two guards and its intent table apply to every child.

## The feature branch

Every spec gets one **feature branch**: `feature/<spec>-<slug>` from the default branch, in its own worktree, made as guard 2 in [SKILL.md](SKILL.md) says, with the spec as the issue. Children branch from it and merge into it without waiting for the user, so the workers keep going. It merges once into the default branch, on the user's approval: that one merge request is where a person reviews the spec's work.

A feature branch is never nested, and the default branch is merged into it daily.

## Spec states

```
Open → Running → Integrating → Waiting → Closed
```

| State | Do | Leave when |
|---|---|---|
| **Open** | Read the spec, list its children and their blocking edges: a **task graph**. Create the feature branch and its worktree, push it, and open a draft merge request into the default branch with only `Closes #<spec>` once it has a commit | The graph is known and the feature branch's worktree exists |
| **Running** | Work the **frontier**: the open children with no assignee and no open blocker. For each, a fresh worker runs `/implement` on it, through the ticket states from Ready to Waiting, in its own worktree, on the row for a child of a spec, and reports its merge request. From there you own it: merge it into the feature branch once it is ready and free of conflicts, with no approval. A child with a Failed proof or an open review finding goes back to its worker instead. At its merge, close its ticket by hand with a note naming the branch (no keyword closes it there), delete its branch, remove its worktree with the tool that created it, pull the merge into the feature branch's worktree, and re-read the frontier | Every child is closed |
| **Integrating** | On the feature branch: `remove-comments` on its diff, `review-code` against the default branch with both axes, fixes in one fresh worker. Sync with the default branch; the checks its pipeline runs (the full suite, lint, typecheck), never evals, run here, once, locally. When they pass, `write-pr` writes the body with every child's proofs and every child's `## Open questions`; mark it ready | The merge request is ready and free of conflicts |
| **Waiting** | Watch it as **Merge requests** in SKILL.md says. Offer `/prove-change` on the merged whole, once, in one line | The user approves it, and it merges with a merge commit |
| **Closed** | Check the parent and every child are closed; close any still open. Remove what is left of yours: the feature branch and its worktree. Report what you closed and removed, and tell the user `/write-walkthrough` gives them steps to check the work themselves | `git worktree list` and `git branch` show nothing of the spec's |

**Stopping early**: unassign each claimed child that did not merge and comment where it stands; its worktree and branch stay for the next run.

## Workers

- **One child, one worker, one worktree.** Claim the child (assign it) before its worker starts. Start each worker on Opus 5.5 at effort `medium`, with a fresh context window and only **context pointers**: the spec, its ticket, research notes, earlier commits. How a worker is started, messaged, waited for and cleaned up follows the environment's own rules where it has them (the `workers` rule); otherwise, a subagent with worktree isolation, run in the background with a time budget tracked in a progress file (the `watchable-commands` rule).
- **The tracker is the only coordination.** No worker is told about another's work. On `conflict`, send the sync to that child's worker, or a fresh one in its worktree.
- **Exploration first, optionally.** One exploration subagent on Haiku 5.5 may read the code and docs the tickets need and save its notes outside the repo, for every worker to read.
- **Only the merge into the default branch waits for the user.** A child merges into the feature branch on its own checks: its tests, `break-change` where its scenarios earn it, `review-code`'s Spec axis and `prove-change` (**Hardening by signal** in SKILL.md). The feature branch gets `remove-comments` and the full `review-code` once, in **Integrating**.
- **Checks.** Each child runs only the tests of what it changed. The full suite, e2e and CI run once per merge into the default branch.
