---
status: accepted
---

# Route worker models by task: Haiku gathers, Opus decides, Fable advises

The `workers` rule (since 2026-12-06) said Haiku for "exploration, lookups and summaries" and Opus for anything needing judgement. It named no research, browser or mechanical case, and research kept going to Opus, even though `~/.claude/CLAUDE.md` (since 2026-11-07) already sends "any sweep that collects and summarises" to Haiku.

**Evidence** (Claude Code subagent transcripts in `~/.claude/projects/`, 2026-11-09 to 2026-12-15, priced at API list prices from T3 Code's `usage-model-rates.json`; native `Agent` spawns only). Before the rule: 30 subagents ran on Fable (13 asked for it, 14 inherited it, 3 were forks) and 145 spawns set no model. After it: none of either. Opus research spawns rose from 10 to 41 (book, company and docs research, "report writer", session mining), about $103, while every Haiku subagent after the rule cost $20 combined. Haiku 5.5 is 20x cheaper than Opus 5.5 per cache-read token and 40x per output token. Research is about 3% of post-rule spend; main sessions are about 65%, and build and review workers are most of the subagent spend and stay on Opus.

**Decision.** Rule 3 becomes a task table. Haiku 5.5 takes fact-gathering (exploration, web and docs research, mining, aggregation, wide fan-outs) and any task whose brief leaves no decision open (browser automation, scripted walkthroughs, test runs, mechanical edits). Opus 5.5 at effort `medium` takes code, review, planning, design, diagnosis and synthesis. Fable 5.2 is only the advisor: never a subagent, delegated agent, workflow agent or fork. Every call sets the model, and the effort for Opus, because an unset model inherits the parent's. `research` names Haiku at its spawn site.

**Considered options:** a `PreToolUse` hook that rejects an `Agent` or `delegate_task` call without a model or with Fable. Not added: after the rule, no spawn lacked a model and none used Fable, so prose already holds that line. A hook cannot tell research from a build, so the research case rests on the rule's wording.

**Revisit when:** a run of spawns without a model or on Fable appears again (add the hook), or Haiku research comes back wrong often enough that tasks are rerun on Opus.
