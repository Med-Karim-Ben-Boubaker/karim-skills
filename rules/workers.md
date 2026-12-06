# Workers

A **worker** is another agent that takes one task, such as one ticket, and reports back: a subagent, or an agent the environment runs beside you. The skills say *what* goes to a worker and *when*; how a worker runs belongs to the environment.

1. **The environment's own worker rules win.** When the environment you run in has its own skill or rule for starting, messaging, waiting for, stopping or cleaning up agents, follow it over the defaults in these skills. The defaults (a subagent with its own worktree, a time budget and a progress file, a background watcher) apply only where the environment has none. Never steer a worker through its terminal, and never poll for a report the environment will deliver.
2. **Whoever creates a workspace removes it, with the same tool.** You remove a worktree or branch you created, after its work merged, with the command you created it with. A worktree you were given, including the one you run in as a worker, is not yours to remove: report that its work is done and leave it to its owner.
3. **A Claude worker runs on Opus 5.5 or Haiku 5.5, never on Fable.** Set the model on every Claude subagent or delegated agent you start: Haiku 5.5 (`haiku`, `claude-haiku-5-5`) for exploration, lookups and summaries, where the worker gathers facts and judges little; Opus 5.5 (`opus`, `claude-opus-5-5`) for anything that writes code, reviews, plans or needs judgement. Never pick a Fable model (`fable`, `claude-fable-5-*`), even when it is the default or the environment offers it; if a task seems to need one, use Opus 5.5 and say so. This holds under rule 1: an environment decides how a worker runs, not which model it runs on.

## Examples

| Situation | Do |
|---|---|
| `/implement` on a spec needs a worker per child ticket, and the environment offers its own way to start agents in new workspaces | Start them that way; skip `git worktree add` |
| Plain Claude Code, no such mechanism | Start a subagent with worktree isolation, give it a time budget, track it in a progress file |
| A worker's merge request has a conflict | Send the fix to that same worker through the environment, or to a fresh subagent where there is no way to message one |
| You ran `/implement` as a worker and the merge request merged | Delete the ticket branch; leave the worktree to whoever created it |
| You need to find where a feature is wired across the codebase | `Explore` subagent on `haiku` |
| A worker builds a child ticket, or reviews a diff | Subagent on `opus` |
| The environment's delegate tool lists a Fable model as its default | Pass Opus 5.5 or Haiku 5.5 explicitly |
