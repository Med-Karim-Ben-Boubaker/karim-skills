---
name: principle-let-the-domain-drive-design
description: "Domain-driven design as a decision procedure: classify subdomains as core, supporting or generic, then choose bounded contexts, team integration, logic pattern, architecture and testing per subdomain. Use when sizing a module's design, drawing a module or service boundary, integrating systems, or weighing aggregates, event sourcing, CQRS or sagas."
---

# Let the Domain Drive Design

**The business domain drives the design.** Find out what the business does and where it competes, then spend design effort in proportion: the most careful modelling where the company wins, the simplest thing that works everywhere else. One pattern applied to every module is the mistake this approach exists to prevent, in both directions: aggregates around CRUD screens are wasted effort, and scripts around the company's hardest rules rot.

Everything here is a **heuristic**: a rule of thumb that gives a sound starting point and is revisited when the code starts to hurt. Say which heuristic you applied and what would change the answer.

Source: Vlad Khononov, *Learning Domain-Driven Design* (O'Reilly, 2021). The three reference files carry the detail with book page numbers; read the one a step points to.

Neighbouring skills own parts of the ground. Use them instead of restating them:

| Topic | Skill |
|---|---|
| Building the ubiquitous language: glossary entries, challenged terms, ADRs | `model-domain` |
| Value objects, sum types, state machines, the pure core | `principle-design-the-core` |
| Ports, adapters, fakes, contract tests, folder layout | `ports-and-adapters` |
| Deep modules and seams | `codebase-design` |

## The procedure

Work top down. Each step ends on something you can state in one line per subdomain.

1. **List the subdomains and classify each.** Start from the company's departments and distil each into sets of coherent use cases: same actor, same entities, same data. Classify with the table below. *Done when every module in scope has a type and the reason for it.*
2. **Speak one language with the domain experts.** Business terms only, one meaning per term, used in conversation, tests and code. *Done when the terms in the design are the experts' terms* (`model-domain`).
3. **Draw bounded contexts.** A bounded context is the boundary inside which one model and its language stay consistent, owned by one team. Split where experts mean different things by the same word; keep coherent use cases on the same data together; start wide where knowledge is thin. *Done when each context has one owner and no term with two meanings.*
4. **Choose how contexts integrate** from how the teams relate, and draw the context map. *Done when every arrow between contexts names a pattern.*
5. **Choose the tactical design per subdomain**, not per system: logic pattern, then architecture, then testing strategy, with the decision tree below. *Done when each subdomain has all three.*
6. **Cross-check type against pattern.** Pick the logic pattern the requirements at hand need, map it back to a subdomain type, and compare with step 1. A mismatch is a question for the business, not a detail to smooth over.
7. **Revisit on pain.** When adding features hurts, the subdomain or the knowledge has changed. Go back to step 1.

## Subdomain types (step 1)

| | Core | Generic | Supporting |
|---|---|---|---|
| Competitive advantage | yes | no | no |
| Complexity | high | high | low |
| Volatility | high | low | low |
| Problem | interesting | solved | obvious |
| Get it by | building in-house, best people | buying or adopting open source | building simply, or outsourcing |
| Logic looks like | rules, invariants, algorithms | someone else's product | CRUD screens, ETL |

Telling them apart:

- **Core or supporting?** Would someone pay for it on its own? Complex rules and invariants, or data entry?
- **Supporting or generic?** Is writing your own simpler and cheaper than integrating an existing one? Then supporting.
- **Core is a business fact, not a technical one.** A company can win through relationships, design or service while its software for that part stays simple; classify the part the software plays.
- **Types change.** A supporting subdomain that starts earning money becomes core; a core one becomes generic when a product or managed service does it better.

## Tactical decision tree (step 5)

Start from the simplest pattern and move up only when the subdomain forces it. First ask whether the logic is **complex** (rules, invariants, state transitions, algorithms: a core subdomain) or **simple** (mostly input validation: a supporting subdomain, or the integration of a generic one). Then ask the second question on that side:

| Logic | Second question | Logic pattern | Architecture | Testing emphasis |
|---|---|---|---|---|
| Simple | Simple data structures | Transaction script | Minimal layered (3 layers) | Reversed pyramid: whole-flow tests at `tdd`'s integration size |
| Simple | Complex data structures: trees, many-to-many | Active record | Layered with a service layer (4 layers) | Diamond: integration tests |
| Complex | No need for the history | Domain model | Ports and adapters | Pyramid: unit tests |
| Complex | Moves money, owes a legal audit log, or needs deep analysis of its own behaviour over time | Event-sourced domain model | CQRS (required) | Pyramid: unit tests |

- **Simple tools are the default.** The advanced patterns (domain model, event sourcing, CQRS) are for when nothing simpler carries the logic. Complex rules in a transaction script or active record turn the module to mud; a domain model around input validation is accidental complexity.
- **An audit requirement on simple logic stays simple.** The history question is asked only on the complex side: a CRUD module that must record who changed what gets a history table, not event sourcing.
- **Event sourcing is the costliest row**: a learning curve, immutable event schemas to evolve, more moving parts. Choose it when the history itself is a requirement of complex logic, and name the simpler design that would do otherwise, for example immutable result records beside a state-based model.
- **CQRS also fits any row** whose data must live in more than one persistent model, such as a search index or a reporting store beside the operational one.
- **The choice is per subdomain.** One bounded context can hold vertical slices with different patterns; a context-wide architecture forces the heaviest pattern on the simplest slice.
- A team fluent in one advanced pattern may use it more widely. That is their context, not a default.

`references/tactical.md` defines each pattern and gives the rules for aggregates, event sourcing, CQRS projections, publishing events and long-running processes.

## Boundaries (step 3)

- **Subdomains are discovered, bounded contexts are designed.** The business decides the first; you decide the second, and one context may hold several subdomains.
- **Language sets the widest boundary.** Two meanings of one term cannot share a context. Prefixed names (`SalesLead`, `MarketingLead`) and one enterprise-wide model are both signs that a split is being avoided.
- **Coherent use cases on the same data stay together.** Split them and every change lands in two contexts at once.
- **Start wide, narrow later.** Core subdomains are volatile, and moving a logical boundary (a module) costs far less than moving a physical one (a service). Give a core subdomain a context that also holds the subdomains it talks to most, and split when the knowledge has settled.
- **A bounded context is the widest valid service; a microservice is the narrowest.** Wider than a context gives a big ball of mud; narrower than the use cases allow gives a distributed one, where every service must call the others to finish anything. A service per aggregate is usually too narrow. Aligning services with subdomains is the safe default.
- **Size is a result, never a target.**

## Integration between contexts (step 4)

| The teams' relationship | Pattern | Use it when |
|---|---|---|
| Collaborate closely, succeed or fail together | **Partnership** | Both sides can coordinate changes ad hoc and integrate continuously. |
| Collaborate, or one team owns both contexts | **Shared kernel** | Duplicating the shared model would cost more than coordinating every change to it. Keep it to the contracts that cross the boundary. |
| Upstream holds the power, its model is good enough | **Conformist** | The downstream accepts the upstream model as it is, such as an industry standard. |
| Upstream holds the power, its model must stay out | **Anticorruption layer** | The downstream is core, the upstream model is a mess, or its contract changes often. The downstream translates. |
| The upstream serves its consumers | **Open-host service** | The upstream publishes a **published language**, separate from its internal model and versioned, so it can refactor freely. |
| Collaboration costs more than duplication | **Separate ways** | Each side builds its own. Acceptable for generic and supporting subdomains, never for a core one. |

Draw the **context map**: every context, every arrow, the pattern on the arrow. It also shows organisational trouble, for example every consumer of one team hiding behind an anticorruption layer. `references/strategic.md` has each pattern's cost and how to implement the translation.

## Inside a domain model

The rules that most often decide a design. `references/tactical.md` has the rest.

- **One aggregate instance per database transaction.** Needing to commit two together means the aggregate boundaries are wrong.
- **Aggregates stay small.** Inside goes only the data whose rules would break if it were merely eventually consistent. Everything else is another aggregate, referenced by ID.
- **Only the aggregate changes its own state**, through commands on its root, and it carries a version for optimistic concurrency.
- **Only data inside one aggregate is strongly consistent.** Across aggregates and contexts, design for eventual consistency. A saga is for a process that spans aggregates by nature, never a patch for a boundary drawn wrongly.
- **Publish domain events through an outbox**: state and events in one transaction, a relay publishes at least once, consumers tolerate duplicates (relay and publishing: `references/tactical.md`, Publishing events; idempotent consumers: `principle-design-for-operations`).
- **Events that leave the context are public interface.** Design a small set of public events; keep internal domain events private.

## Signals to change the design (step 7)

| Signal | Likely meaning | Move |
|---|---|---|
| Duplicated rules and inconsistent state around active records | Supporting is becoming core | Refactor to a domain model: value objects first, then private setters, then aggregate boundaries |
| The experts' language outgrows the model | The same, seen earlier | The same, before the code hurts |
| A change regularly touches several contexts | Boundaries cut through coherent use cases | Merge or redraw |
| Contexts cannot finish an operation without calling each other | Boundaries too narrow | Widen for autonomy |
| An aggregate holds data that not all its rules need consistent | Growth by convenience | Extract an aggregate |
| A product now does what you built | Core or supporting became generic | Buy or adopt, integrate behind a translation |
| Teams that integrated as partners stop talking | The organisation changed | Move to customer and supplier patterns |

Step up one pattern at a time: script, active record, domain model, event-sourced. Fix aggregate boundaries while the model is still state-based; a wrong transaction boundary costs far more once events are the source of truth.

## Existing systems and workshops

`references/practice.md` covers:

- **Modernising a legacy system**: recover subdomains from the organisation and the code, align logical boundaries first, extract physical ones only where teams or models collide, strangle instead of rewriting.
- **EventStorming**: who attends, the ten steps, when it pays.
- **Event-driven integration**: the three event types and the three couplings to avoid.
- **Analytical data**: data mesh as these same principles applied to reporting.

## Reviewing a design

- Does every module have a subdomain type, and does its pattern match that type?
- Is the heaviest pattern confined to the core, and are core rules kept out of scripts and CRUD objects?
- Does any term carry two meanings inside one context?
- Does any operation commit more than one aggregate in a transaction?
- Does a consumer read another context's database or its internal events?
- Does a core context take an upstream model in without translation?
- Is any core logic implemented twice by two teams?
- Were service boundaries chosen by size or by entity instead of by use cases and language?

## Common misreadings

- **"DDD means aggregates and repositories."** Those are one logic pattern, for complex logic. The approach is letting the domain choose, and for most modules it chooses something simpler.
- **"Ubiquitous means company-wide."** A language is consistent inside its bounded context only.
- **"One bounded context per subdomain, one microservice per context."** Both are possible and neither is required.
- **"Active record is an antipattern."** It is the right tool for simple logic on complex data.
- **"CQRS commands return nothing."** A command may return data from the strongly consistent model.
- **"CQRS needs event sourcing."** Event sourcing needs CQRS; CQRS alone fits any pattern with several persistent models.
- **"Event-driven means event sourcing."** Event sourcing is how one service stores state; event-driven architecture is how services talk.
- **"A saga with branches."** Linear event-to-command mapping is a saga; a flow with state and decisions is a process manager.

## When it bends

A script, a prototype or a single-team CRUD app needs steps 1 and 2 only: know which parts would be core, and use the experts' words. Take the rest up when a second team, a second model or real rules appear.

## References

| File | Read when |
|---|---|
| `references/strategic.md` | classifying subdomains, building the language, drawing bounded contexts, choosing an integration pattern, drawing the context map |
| `references/tactical.md` | choosing the logic pattern and architecture, designing aggregates, events, event sourcing, CQRS, the outbox or a long-running process |
| `references/practice.md` | the design is changing, modernising a legacy system, running EventStorming, event-driven integration, analytical data |

**Terms:** domain-driven design (Evans, *Domain-Driven Design*, 2003), ubiquitous language, bounded context, context map, core and generic subdomain, shared kernel, customer–supplier, conformist, anticorruption layer, open-host service, published language, separate ways (Evans, 2003); supporting subdomain, partnership (Vernon, 2013; Evans, *DDD Reference*, 2015); transaction script, active record, domain model (Fowler, *PoEAA*, 2002), value object, entity, aggregate, domain service (Evans, 2003), domain event (Vernon, *Implementing Domain-Driven Design*, 2013; Evans, *DDD Reference*, 2015), event sourcing, CQRS (Young, 2010), transactional outbox, saga (Garcia-Molina and Salem, 1987), process manager (Hohpe and Woolf, *Enterprise Integration Patterns*, 2003), EventStorming (Brandolini, 2013), strangler fig (Fowler, 2004), big ball of mud (Foote and Yoder, 1997), heuristic (Khononov, *Learning Domain-Driven Design*, 2021).
