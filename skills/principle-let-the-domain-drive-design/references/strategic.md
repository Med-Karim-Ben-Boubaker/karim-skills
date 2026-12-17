# Strategic design: subdomains, language, bounded contexts, integration

Strategic design answers **what** is built and **why**. Page numbers are book pages of Khononov, *Learning Domain-Driven Design* (2021), chapters 1 to 4.

## Contents

- Subdomains: types, tests, boundaries
- Ubiquitous language
- Bounded contexts
- Integration patterns
- The context map

## Subdomains

A **business domain** is the company's main area of activity. A **subdomain** is a fine-grained area of business activity inside it (p. 3-4).

| Type | What it is | How to get it | Who builds it |
|---|---|---|---|
| **Core** | What the company does differently from competitors: a new product, or the same one cheaper through optimisation (p. 4-5) | In-house only. It cannot be bought, and outsourcing a strategic investment is a risk (p. 10) | The most skilled people, with the most advanced techniques, because requirements change often |
| **Generic** | What all companies do the same way. Complex, but solved, with proven implementations (p. 6) | Buy a product or adopt open source (p. 10) | Nobody in-house; integrate it |
| **Supporting** | Supports the business without advantage. Simple: data entry and ETL (p. 6-7) | Build simply, with a rapid framework and no elaborate patterns, or outsource (p. 10) | Juniors or a contractor |

Tests for the type (p. 8):

- **Side business test.** Would someone pay for this subdomain on its own? Then it is core, not supporting.
- **Build or integrate test.** Is hacking your own simpler and cheaper than integrating an external one? Then it is supporting, not generic.
- **Logic test.** Complex algorithms, rules and invariants point to core. CRUD screens point to supporting.
- **Copy test.** A core that is simple to implement gives only a short-lived advantage (p. 5). A core solved on the first attempt is suspect (p. 9).

Finding the boundaries:

- Start from departments and organisational units, then distil each. A coarse unit hides types: one department can hold a generic part, a supporting part and a core algorithm (p. 11).
- Stop at **sets of coherent use cases**: the same actor, the same business entities, closely related data (p. 12).
- Distil core subdomains as far as you can, so the generic and supporting parts come out and effort concentrates. For the other types, stop when drilling further would not change a decision (p. 13).
- Acknowledge business functions that involve no software and set them aside (p. 14).
- The types come from business strategy. The business rarely states them in these words, so the analysis is yours to do and to confirm with them (p. 11).

What to keep in mind:

- **Core is not necessarily technical.** If the advantage is craft, relationships or human judgement, the software around it is not core (p. 5).
- **Generic is not simple, and supporting is not unimportant.** Remove either and the business stops (p. 8, 10).
- **Effort on a supporting subdomain buys little**; the same effort on the core buys advantage (p. 9).
- **Domain experts** are the people who state the requirements or use the software. Analysts and engineers are not domain experts (p. 17).

## Ubiquitous language

The cornerstone practice: one language for the business domain, spoken by engineers and domain experts alike, so that nothing is lost in translation (p. 24-25). `model-domain` owns the working method and the glossary format. The book's rules it rests on:

- **Business terms only.** "At least one of its placements is active" passes; "the active-placements table" fails (p. 25).
- **One meaning per term.** A term with two meanings becomes two terms (p. 26).
- **Synonyms usually hide different concepts.** Model each in its own context instead of treating them as interchangeable (p. 26).
- **A model is a deliberate simplification**: just enough of the domain to solve the problem, never a copy of the real world (p. 27-28).
- **Use it everywhere**: requirements, tests, documentation, source code (p. 29).
- **A glossary captures nouns.** Behaviour, rules and invariants need use cases or Gherkin tests beside it (p. 29).
- **Ask questions.** Experts tend to describe the happy path; edge cases surface only when asked, and the model is created together (p. 30).
- **In an existing system**, use the correct language where you control it, in the documentation and the code, and be patient (p. 31).
- The language is the strongest predictor of success in the author's own projects, for every subdomain type: it is what made a growing subdomain visible early (Appendix A, p. 283-284).

## Bounded contexts

When domain experts hold conflicting mental models of one term, split the language into smaller languages, each with an explicit context where it applies. That context is a **bounded context**: the consistency boundary of one ubiquitous language (p. 35-36, 46).

Rules:

- **Reject the two shortcuts.** One enterprise-wide model suits everything and is effective for nothing. Prefixed terms in one model add cognitive load, and nobody says the prefixes aloud (p. 35).
- **Language sets the widest boundary; you may go narrower** (p. 37).
- **Size does not decide.** A wider context is harder to keep consistent; smaller contexts add integration overhead (p. 38).
- **Reasons to split further**: a new team, different non-functional requirements, a separate development lifecycle, independent scaling (p. 38).
- **Keep coherent use cases on the same data in one context.** Split them and the same change must be deployed to both at once (p. 38).
- **One context, one team.** A team may own several contexts; two teams never share one, because shared ownership breeds implicit assumptions (p. 42).
- **A bounded context is a physical boundary**: its own service or project, versioned and released on its own. Subdomains inside it are logical boundaries: modules, namespaces, packages (p. 41).
- **Several simple models beat one model that does everything** (p. 46).
- **Subdomains and contexts need not map one to one.** A context may span subdomains, and one subdomain may be modelled in several contexts (p. 41).

Sizing heuristics (ch. 10, p. 160-161; ch. 11, p. 179; Appendix A, p. 286):

- A change that touches several contexts signals ineffective boundaries.
- Such changes come from thin domain knowledge and from volatile requirements, which are both properties of core subdomains.
- So for a context that holds a core subdomain, start wide and include the subdomains it interacts with most. Decompose as knowledge settles: the less you know, the wider the first boundary.
- Extracting a service from a bigger one proved safer than starting with services that were too small.

## Integration patterns

Contexts evolve independently and still have to integrate. The patterns follow from how the teams collaborate (p. 49).

### Cooperation: teams with established communication or dependent goals

- **Partnership** (p. 50). Two-way, ad hoc coordination; neither team dictates the contract. Needs commitment, frequent synchronisation and continuous integration of both teams' changes. A poor fit for distributed teams.
- **Shared kernel** (p. 50-52). The same partial model implemented in several contexts.
  - Use only when the cost of duplication exceeds the cost of coordination. Volatile models raise the cost of duplication, so it fits core subdomains most.
  - Keep it minimal: ideally only the integration contracts and the data structures that cross the boundary.
  - Every change must reach all contexts at once and run every affected context's integration tests: shared files in one repository, or a linked library.
  - Fits when geography or politics block a partnership, as a temporary step in modernisation, and between contexts owned by one team.
  - It breaks the rule of one team per context, so justify it each time.

### Customer and supplier: each side can succeed alone, so power is unequal

- **Conformist** (p. 53-54). Power is upstream and the upstream model is acceptable: an industry standard or simply good enough. The downstream gives up autonomy.
- **Anticorruption layer** (p. 54). Power is upstream and conforming is unwanted. The downstream translates the upstream model into its own. Use it when:
  - the downstream contains a core subdomain;
  - the upstream model is inefficient or inconvenient, as legacy often is. A context that conforms to a mess becomes one;
  - the supplier's contract changes often, so changes stop at the translation.
- **Open-host service** (p. 55). Power is with the consumers. The upstream decouples its implementation model from a public interface in a **published language**: an integration-oriented model, not its own ubiquitous language. The two then evolve at different rates, and several versions of the published language can be served at once so consumers migrate gradually.

### Separate ways: no collaboration, duplicate the functionality (p. 56-57)

Use it when:

- communication is too hard, through size or politics;
- the subdomain is generic and trivial to integrate locally, like a logging library;
- the models differ so much that conforming is impossible and a translation would cost more than duplicating.

Never for a core subdomain: duplicating the core defeats the strategy of implementing it in the best possible way (p. 57).

### Implementing the translation (ch. 9, p. 137-142)

An anticorruption layer and an open-host service are the same mechanism, placed on opposite sides.

- **Stateless translation** maps each request or message on the fly: a proxy in the codebase, an API gateway for synchronous calls, a message proxy for asynchronous ones. A message proxy can also filter out noise.
- **Stateful translation** needs its own storage. Use it to aggregate incoming data (batching, merging fine-grained messages into one) or to unify several sources. An API gateway cannot do it; stream or batch platforms can.
- **An open-host service translates its events too.** Publishing internal domain events as they are exposes the implementation model (p. 140).
- A context with complex logic that consumes many sources benefits from an anticorruption layer in front that aggregates them, so integration complexity and business complexity stay apart (p. 142).

## The context map

A diagram of the system's bounded contexts and the integrations between them (p. 57-58).

- Introduce it at the start and keep it current. Each team updates its own integrations.
- Read it for organisational signals: all consumers of one upstream using anticorruption layers, or separate ways clustered around one team.
- One pair of contexts can carry several patterns when a context spans several subdomains.
