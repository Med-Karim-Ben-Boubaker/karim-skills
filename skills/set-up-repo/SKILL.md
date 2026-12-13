---
name: set-up-repo
description: "Configures a repo for the engineering skills: issue tracker, labels and templates, checks and test policy, domain docs, and the run recipe and its sandbox. Use when the user or a calling skill asks to set up or reorganise a repo for these skills."
---

# Setup Repo

Scaffold the per-repo configuration that the engineering skills assume:

- **Issue tracker**: where issues live (GitHub by default; local markdown is also supported out of the box)
- **Issue labels and templates**: the label strings for the three kinds and five stages every issue carries (see `/write-issue`), and the tracker's issue templates
- **Domain docs**: where `GLOSSARY.md` and ADRs live, and the consumer rules for reading them
- **Run recipe**: how any agent starts the app, uses it the way a person would and captures what it shows, writing only to a **sandbox**, so `/prove-change` can prove a change works

This is a prompt-driven skill, not a deterministic script. Explore, present what you found, confirm with the user, then write.

## Process

### 1. Explore

Look at the current repo to understand its starting state. Read whatever exists; don't assume:

- `git remote -v` and `.git/config`: is this a GitHub repo? Which one?
- `AGENTS.md` and `CLAUDE.md` at the repo root: does either exist? Is there already an `## Agent skills` section in either?
- `GLOSSARY.md` and `GLOSSARY-MAP.md` at the repo root, and the legacy `CONTEXT.md` / `CONTEXT-MAP.md`. If a legacy file exists, offer to `git mv` it to its `GLOSSARY` name and rewrite those names in `docs/agents/domain.md`.
- `docs/adr/` and any `src/*/docs/adr/` directories
- `docs/agents/`: does this skill's prior output already exist?
- `.scratch/`: a sign that a local-markdown issue tracker convention is already in use
- **Commit rules**: a commit convention in `AGENTS.md`/`CLAUDE.md`, `CONTRIBUTING.md`, a commitlint config or a commit-msg hook, and the shape of the last 30 titles (`git log --format=%s -30`).
- **The tracker itself.** Once the remote tells you GitLab or GitHub (or `.scratch/` tells you local), run the **Explore** commands in that tracker's seed file: its labels (project and group), open issues and how they are labelled, issue templates, milestones, epics or projects. Count; don't read every issue. Note whether issues are enabled at all. This decides whether the repo is **new** (no tracker or no issues yet) or **established** (work already tracked).
- **Checks**: the commands that typecheck, lint, run one test, run the full suite and the e2e tests, and run any eval or benchmark that calls a model, from `AGENTS.md`/`CLAUDE.md`, `package.json` scripts, a `Makefile`, `justfile` or `pyproject.toml`, and the CI config (`.gitlab-ci.yml`, `.github/workflows/`). Time the full suite once, with the runner's per-test timing (`pytest --durations=10` or its equivalent). Note any check the repo lacks, any check that runs only by hand with no CI trigger (`principle-test-what-breaks`, **Loops**), the slowest tests and why each is slow (`/tdd`'s FIRST), and whether any unit test calls a model or the network.
- **Running it**: how a person starts and uses the app (README, `Makefile`, `package.json`, `docker-compose.yml`, `Procfile`, `.env.example`), what it needs (an env file, a database, a bucket, a GPU, a login), and every place it writes (folders, buckets, databases, trackers, outgoing messages), with the env var that sets each, if any. Note any run skill already in `.claude/skills/run-*/`.
- Monorepo signals: a `pnpm-workspace.yaml`, a `workspaces` field in `package.json`, or a populated `packages/*` with its own `src/`. These are present only in a genuinely large multi-package repo; their absence means single-context, which is almost every repo.

### 2. Present findings and ask

Summarise what's present and what's missing. Then take the sections in order. One section, one answer, then the next.

Lead each section with the recommended answer so the user can accept it in a word. Give a one-line explainer only when the choice genuinely branches; skip the section entirely when exploration already settled it (Section C when there's no monorepo).

**Section A: Issue tracker.**

> Explainer: The "issue tracker" is where issues live for this repo. Skills like `write-issue`, `write-spec` and `implement` read from and write to it. They need to know whether to call `gh issue create`, write a markdown file under `.scratch/`, or follow some other workflow you describe. Pick the place you actually track work for this repo.

For a **new** repo, default posture: these skills were designed for GitHub. If a `git remote` points at GitHub, propose that. If a `git remote` points at GitLab (`gitlab.com` or a self-hosted host), propose GitLab. Otherwise (or if the user prefers), offer:

- **GitHub**: issues live in the repo's GitHub Issues (uses the `gh` CLI)
- **GitLab**: issues live in the repo's GitLab Issues (uses the [`glab`](https://gitlab.com/gitlab-org/cli) CLI)
- **Local markdown**: issues live as files under `.scratch/<feature>/` in this repo (good for solo projects or repos without a remote)
- **Other** (Jira, Linear, etc.): ask the user to describe the workflow in one paragraph; the skill will record it as freeform prose

Record the choice in `docs/agents/issue-tracker.md`.

A GitHub or GitLab tracker needs a reachable project with issues enabled. When the user picks one and none exists, offer to create it with the **Create** commands in the seed file, or get the URL of an existing one and wire it up (`git init` if needed, `git remote add origin <url>`). Done when `gh repo view` / `glab repo view` prints the project from inside this directory and issues are enabled; if it can't, stop and tell the user what's missing.

**Section B: Issue labels.** Ask exactly one question:

> Do you want to keep the default issue labels? (recommended: **yes**)

The defaults use each tracker's native form: GitLab's scoped labels (`scope::value`, one value per scope), GitHub's plain labels with a prefix, and front matter keys in local files.

| Role | GitLab | GitHub | Local front matter | Colour |
|---|---|---|---|---|
| bug | `kind::bug` | `kind: bug` | `kind: bug` | `#d73a4a` |
| feature | `kind::feature` | `kind: feature` | `kind: feature` | `#1d76db` |
| chore | `kind::chore` | `kind: chore` | `kind: chore` | `#6e7781` |
| needs-triage | `stage::needs-triage` | `stage: needs-triage` | `stage: needs-triage` | `#fbca04` |
| parked | `stage::parked` | `stage: parked` | `stage: parked` | `#c5def5` |
| needs-investigation | `stage::needs-investigation` | `stage: needs-investigation` | `stage: needs-investigation` | `#d876e3` |
| needs-input | `stage::needs-input` | `stage: needs-input` | `stage: needs-input` | `#f9d0c4` |
| ready | `stage::ready` | `stage: ready` | `stage: ready` | `#0e8a16` |

For a **new** repo, ask the question above; on **yes**, use the column for the tracker.

For an **established** repo, don't ask it bare. Present a proposal built from what exploration found, then ask the user to accept or change each part:

1. **Target labels.** The default labels for the tracker, and for each one the existing label or status that plays that role today and should be replaced by it (for example `bug` → `kind::bug`, `status::triage` → `stage::needs-triage`). Keep an existing label instead only when the user chooses to; record their choice in the mapping.
2. **Labels outside the roles.** Areas, products, priorities: list them in `AGENTS.md` as this repo's own. Labels the target labels replace, or that are unused: propose retiring them once the open issues are moved.
3. **Open issues.** How many have no kind, no stage, or a label being replaced, and the relabel that moves them to the target labels. Show the list and run it only after the user confirms: it changes shared tracker state.
4. **Templates.** What exists, and the bug, feature and chore templates that should replace it. Merge or keep the existing ones only when the user chooses to.
5. **Planning the skills don't cover** (milestones, epics, projects, boards): keep as they are, and say so in `docs/agents/issue-tracker.md` so the agent leaves them alone.

Then ask whether to add the tracker's issue templates (recommended: **yes**), so issues filed by hand get the same sections and labels.

**Section C: Domain docs.** Default to **single-context** (one `GLOSSARY.md` + `docs/adr/` at the repo root). This fits almost every repo; write it without asking.

Offer **multi-context** (a root `GLOSSARY-MAP.md` pointing to per-context `GLOSSARY.md` files) only when exploration found monorepo signals. Then confirm which layout they want.

**Section D: Run recipe.** Propose the sandbox, then the recipe.

> Explainer: Tests check the code. The run recipe lets an agent use the software the way you would (open the page, run the command on a real input, run the pipeline on one small slice) and show you the screenshot or output. The sandbox is where those runs write: a local folder, a scratch bucket prefix, a dev database, never the real location. In Claude Code, `/run` and `/verify` follow the recipe too.

Propose a sandbox value for each place the app writes: the gitignored `.sandbox/<run>/` for files, `s3://<dev-bucket>/sandbox/<run>/` for object storage, a dev or throwaway database, where `<run>` is the branch and short commit. A place no env var can redirect can't be sandboxed: list it as a **Config in code** finding (`principle-design-for-operations`), offer to file an issue, and mark it **off limits** in the recipe until it's fixed.

### 3. Confirm and edit

Show the user a draft of:

- The `## Agent skills` block to add to whichever of `CLAUDE.md` / `AGENTS.md` is being edited (see step 4 for selection rules)
- The contents of `docs/agents/issue-tracker.md` and `docs/agents/domain.md`
- The run recipe, with its sandbox and off-limits lists
- For an established repo: the labels to create or retire, and the relabel of open issues

Let them edit before writing.

### 4. Write

**Pick the file to edit:**

- If `CLAUDE.md` exists and is more than an `@AGENTS.md` import, edit it.
- Else if `AGENTS.md` exists, edit it.
- If neither exists, ask the user which one to create; don't pick for them.

Never create `AGENTS.md` when `CLAUDE.md` already exists (or vice versa); always edit the one that's already there.

If an `## Agent skills` block already exists in the chosen file, update its contents in-place rather than appending a duplicate. Don't overwrite user edits to the surrounding sections.

The block:

```markdown
## Agent skills

### Issue tracker

[one-line summary of where issues are tracked]. See `docs/agents/issue-tracker.md`.

### Issue labels

Every issue gets one kind and one stage; `/write-issue` says how to choose them and what to write. In this repo:

| Role | Label |
|---|---|
| bug | `<label>` |
| … | … |

### Checks

| Check | Command | When |
|---|---|---|
| Typecheck | `<command>` | While working, on changed files |
| Lint | `<command>` | While working, on changed files |
| One test | `<command> <path>::<name>` | Each scenario built, and every red → green cycle of a bug fix |
| Full suite | `<command>` (takes about <time>) | Once, locally, with lint and typecheck, before a merge request into the default branch is marked ready; mark it ready only when they pass |
| E2E tests | `<command>` | Once, before a merge request into the default branch is ready |
| Scale test | `<command>` | Before the first real run of a new stage, and before a release that changes its limits |
| Smoke test | `<command>` | After each deploy |
| Evals | `<command>` | Only when a prompt, model, model setting or tool changed and the user asked |

Code tests never call a model or the network: they use fakes, fixtures and recorded responses. Evals are not checks; they measure models.

Tests are FIRST (`/tdd`): a unit test runs in under 100 ms. Tests that need a real database, network or browser are marked `<marker>`, so a quick run can leave them out (`<command to deselect them>`).

[drop a row the repo has no command for, and say so]

### Commits

[the repo's commit rules, or a pointer to where they live; when the repo has none, propose a format from its recent titles and confirm it with the user]. `/implement` follows these.

### Run

`.claude/skills/run-<app>/SKILL.md` starts, uses and stops the app, writing only to the sandbox it names. Follow it to show a change working.

### Domain docs

[one-line summary of layout: "single-context" or "multi-context"]. See `docs/agents/domain.md`.
```

Then set up the tracker, following the **Labels** and **Issue templates** sections of its seed file below:

- **Labels**: on GitHub or GitLab, create each configured label the tracker lacks. Local files need none.
- **Relabel and retire**, for an established repo, exactly as the user confirmed in step 3; report what changed.
- **Issue templates**, if the user said yes: one per kind, each holding the body of `/write-issue`'s template for that kind (`templates/bug.md`, `feature.md`, `chore.md` in that skill's folder), placed where the tracker reads them.

Then write the docs files using the seed templates in this skill folder as a starting point:

- [issue-tracker-github.md](./issue-tracker-github.md): GitHub issue tracker
- [issue-tracker-gitlab.md](./issue-tracker-gitlab.md): GitLab issue tracker
- [issue-tracker-local.md](./issue-tracker-local.md): local-markdown issue tracker
- [domain.md](./domain.md): domain doc consumer rules + layout

For "other" issue trackers, write `docs/agents/issue-tracker.md` from scratch using the user's description.

Then write the run recipe to `.claude/skills/run-<app>/SKILL.md` from [run-recipe.md](./run-recipe.md), one per app the repo starts, and add `.sandbox/` to `.gitignore`. Prove it: from a fresh shell in a new worktree, follow only the recipe to start the app, use it once, capture one screenshot or output, and stop it. It's done when that works and nothing was written outside the sandbox; fix the recipe until it holds.

### 5. Done

Tell the user the setup is complete, what changed on the tracker, which engineering skills will now read from these files, and where the sandbox is, so they can open what the agents' runs produce. Mention they can edit `docs/agents/*.md` directly later; re-running this skill is only necessary if they want to switch issue trackers or restart from scratch.
