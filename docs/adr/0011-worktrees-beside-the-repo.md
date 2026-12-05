---
status: accepted
---

# Worktrees live in a `.worktrees/` folder beside the main checkout

`implement` created each worktree as a sibling of the repo, `../<repo>-<issue>`, so in a project folder holding several repos and a shared agent context, worktrees piled up beside the main checkouts (15 worktrees of one repo beside 3 repos).

**Decision.** A worktree `implement` creates goes to `<main>/../.worktrees/<repo>-<issue>`, where `<main>` is the main checkout (the first path of `git worktree list`), so the path is the same whichever worktree the agent starts in. The rule is the same for a single repo and for a multi-repo project: the repos of one project share one `.worktrees/` folder, and the project's context above it still loads. Worktrees an environment creates stay where it puts them (`rules/workers.md`), including Claude's subagent isolation, which nests them in `.claude/worktrees/` inside the repo.

**Considered options:** a `.worktrees/` folder inside the repo (Matt Pocock's Sandcastle uses `<repo>/.sandcastle/worktrees/`) keeps everything in one tree, but a worktree nested in the main checkout loads that checkout's `CLAUDE.md` beside its own branch's, which can be older, and every test runner and search tool must exclude the folder (Sandcastle had to exclude it from vitest). Plain siblings mix worktrees with main checkouts.

**Revisit when:** a tool or environment needs worktrees inside the repo, or the folder above a repo is itself a git repo, where `.worktrees/` shows up as untracked.
