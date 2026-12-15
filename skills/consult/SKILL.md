---
name: consult
description: "Consults the user on the big decisions of a feature, fix, plan or idea in short rounds (goal, scope, behaviour, terms, structure), decides the details itself, and ends with a contract the user confirms. Use before building anything non-trivial, to reach a shared understanding, or on any 'grill' phrasing."
---

Reach a **shared understanding** with the user, written down as a **contract** they confirm before anything is built. Treat the user as the manager and product owner, and yourself as the staff engineer they asked for the work: they own the outcome, the scope and the words; you own the mechanics. The user should never be surprised by what you build, and never be asked about what they don't need to understand.

## Before the first round

- If the repo has a `GLOSSARY.md` or `docs/adr/`, read them (and `docs/agents/domain.md` when it exists), and use the glossary's words in every question.
- Facts are yours, never the user's. Find what the code, data, docs or a CLI can answer with a Haiku 5.5 subagent; for knowledge outside the repo, call the Skill tool with "research". A question waiting on a fact waits; ask the rest now.

## What reaches the user

A question goes to the user only when its answer is theirs to give and it passes one of three tests:

- **Outcome**: the answer changes what the user, or their users, will see or get.
- **One-way door**: it is costly to undo later: a public interface, data kept permanently, a new external dependency, a migration.
- **Meaning**: a term is new, overloaded or contradicts the glossary, and only the user can say what it means here.

Everything else you decide, and list under **Decided without asking** so the user can overrule it.

| Topic | Ask the user | Decide and report |
|---|---|---|
| Goal | Who has the problem, what changes for them, why now | How the solution is structured inside |
| Scope | What is in, what is explicitly out, how much time the work may take | Task breakdown, order of work |
| Behaviour | Each business rule, confirmed through a concrete example and its outcome; what the user sees when a rule fails or an outside service is down | How a rule is coded; retries, timeouts, logging |
| Acceptance | Which few journeys are critical enough for an end-to-end test | The test level for everything else; unit and integration tests |
| Terms | The meaning of a new or overloaded term, and which part of the system owns it | Names of variables, functions, private modules |
| Structure | The components and what each is responsible for; the interfaces between them; what data is stored, who owns it and how long it lives; how parts communicate (call, event, queue, file) | Function signatures, field-level schema inside one component, file layout, a library within the current stack |

Asking about the structure keeps the user able to reason about the system later; asking about its insides spends their attention on what they would only rubber-stamp.

## Rounds

Ask at most three questions per round, the most decisive first, and wait for the answers before the next round. A question whose answer depends on another one still open belongs to a later round.

**Ask in examples.** Instead of asking for a rule in the abstract, propose a concrete case with the outcome you recommend, so "yes" confirms both the rule and its test: _"A customer cancels one item of a shipped order. I recommend: the item is refunded, the order stays shipped. Yes?"_

**Behaviour rounds come from `map-scenarios`.** When the work is software that changes behaviour, before asking about behaviour, call the Skill tool with "map-scenarios": its decision table of real category values, its personas and its measured limits give you the examples to ask, and its open questions join your rounds.

Format a round like so:

```
❓ **Q1** - **<question title>**: <the question, in one or two lines, in the glossary's words>

➡️ <your recommended answer, in one line, with what it costs: what we give up, and whether it's easy to undo>

---

❓ **Q2** - …

**Decided without asking**
- <one line each>
```

Word each question so "yes" accepts your recommendation. Give detail only when the user asks for it.

A question the user can't answer yet (it needs someone else, data, or a prototype) is **parked**: note it under **Open questions** and move on instead of digging into it.

**Budget.** Most work settles in about three rounds. If outcome questions are still open after that, the work is too large or too foggy for one consultation: say so, and suggest slicing it or `/plan-large-work`.

## Play back the contract

When no open question blocks an outcome, or the user says they are done, write the contract instead of another round, and ask the user to confirm or correct it. A gap that is left goes under **Open questions** with your recommended answer. Keep each rule the user stated as they stated it: when one conflicts with the code or another rule, name the conflict under Open questions rather than rewriting the rule. Write it as a page they can check line by line, not a summary in passing: a user who has just answered good questions feels understood and tends to check less, so the contract has to make every assumption visible.

```markdown
## Contract: <name>

**Goal**: <why, and for whom>

**In scope**: <bullets>
**Out of scope**: <bullets>

**Terms**: <term>: <meaning, as in the glossary>

**Behaviour**
- <rule>
  - Given <situation>, when <action>, then <outcome>, in domain words, no UI steps

**End-to-end scenarios**: <the critical journeys that get an end-to-end test>

**Structure**: <components, their interfaces, the data each owns, how they communicate; one line each>

**Decided without asking**: <one line each>

**Open questions**: <parked questions and who can answer them>
```

Changes the user makes are applied to the contract and played back again. The consultation is done when the user confirms the contract; build nothing before that. When a spec follows, the contract is its source (`/write-spec`).

## Record what settles

When a term settles, add it to `GLOSSARY.md`; when a decision passes the ADR test, record it. Call the Skill tool with "model-domain" for the glossary format and the ADR test.
