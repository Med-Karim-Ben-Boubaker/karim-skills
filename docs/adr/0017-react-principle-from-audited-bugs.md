---
status: accepted
---

# A React principle, built from React's model and from audited bugs

Agent-built React apps (a case-work workspace and a statute reader) kept shipping bugs. Their fix history (73 bugs) showed the same shapes again and again: state with two owners, late async answers, figures computed in several places, flags that allow impossible screens, loose API mapping, components coordinating children through ever more props. The existing principles cover the general idea (`principle-design-the-core`) but not how it looks in React.

**Decision.** A new principle, `principle-write-production-react`, states React's own model (pure render, one owner per state, effects only for syncing, identity by position and key, composition) as eleven principles in the order a feature meets them. Each names the failure it prevents. Six reference files carry the depth: state and data patterns with code, components, project structure, testing, four production codebases read file by file (bulletproof-react, twenty, tldraw, excalidraw), and a catalog of the audited bug shapes. `rules/engineering-defaults.md` tells agents to load it before any work on React code.

**Considered options:** a strict lint config instead (it flagged none of the audited bugs and raised hundreds of warnings); folding the rules into `principle-design-the-core` (React's specifics would crowd a language-neutral principle); judging the skill by an eval harness (on small feature tickets the base model already passed almost every hidden test, so the harness measured the tickets more than the principles; it stays outside the repo).

**Revisit when:** React bugs keep landing in a class the skill names, which means a principle is unclear; or a new class appears that none covers.
