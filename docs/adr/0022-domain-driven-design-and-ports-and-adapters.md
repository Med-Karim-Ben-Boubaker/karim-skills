---
status: accepted
---

# Domain-driven design as a principle, ports and adapters as a pattern

Two skills written in a work project join this repo. `principle-let-the-domain-drive-design` (from `domain-driven-design`, distilled from Vlad Khononov, *Learning Domain-Driven Design*, O'Reilly 2021) becomes a principle the agent always keeps in mind: `rules/engineering-defaults.md` carries its one-line core. `ports-and-adapters` (Alistair Cockburn's Hexagonal Architecture, 2005) stays a pattern, keeps its term-of-art name like `tdd`, and is reached from `design-patterns` and `codebase-design`. The ports drop every employer-specific name and example, evals included, and move source URLs out of the skill folders into `docs/research/2026-12-17-ports-and-adapters-sources.md`; skills cite sources by author, title and year.

Each term now has one owner, and the other skills point to it:

| Topic | Owner | Was also in |
|---|---|---|
| Ports, adapters, fakes, contract tests, composition root, "a port pays rent" | `ports-and-adapters` | `principle-design-the-core`, `principle-write-production-react`, `principle-test-what-breaks` |
| Subdomains, bounded contexts, aggregates, anticorruption layer | `principle-let-the-domain-drive-design` | `principle-design-the-core`, `design-patterns` |
| The glossary and ADRs (the ubiquitous language in practice) | `model-domain` | `principle-keep-it-simple` (Terms) |
| Outbox and at-least-once delivery mechanics | `principle-design-for-operations` | `principle-let-the-domain-drive-design` |
| Test shape per logic pattern | `principle-let-the-domain-drive-design`, read from `tdd`'s pyramid | — |

The same change adds the points pstack's principles held and these lacked (suspect the observation, build the lever as a file in the diff, the noise floor before measuring, commit order and scaffold first, the two-edit test check, the 30-second reader test, deleting tests that pin a replaced API, the user comes first, failure distribution when attacking a premise, always-on signals after a deep dig, instructions are not concurrency control, the instruction is the symptom). pstack's outcome-oriented execution is not adopted: "Stop at red" stays. The description budget in `scripts/check-skills.py` rises from 2020 to 2040 words after trimming six descriptions; descriptions stand at 2037.

**Considered options:** keeping `domain-driven-design` as a noun-named reference skill: clearer name, but the user wants it applied on every design, which is what a principle and its line in `engineering-defaults.md` do. Merging `ports-and-adapters` into `principle-design-the-core`: one fewer skill, but it would bury a build order, layouts and naming conventions inside a principle about data shape.

**Revisit when:** `skill-usage.py` shows either skill unused for 60 days, or reviews keep finding a term explained in two skills.
