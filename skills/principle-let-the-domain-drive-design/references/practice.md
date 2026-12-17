# Applying it: evolution, legacy systems, EventStorming, events, data

Page numbers are book pages of Khononov, *Learning Domain-Driven Design* (2021), chapters 11 to 16 and Appendix A.

## Contents

- How design decisions evolve
- Modernising an existing system
- Introducing the approach without the label
- EventStorming
- Microservices
- Event-driven architecture
- Analytical data and data mesh

## How design decisions evolve

Four forces change a design: the business domain, the organisation, domain knowledge, and growth (p. 169).

**Subdomain types change** (p. 170-172):

| From | To | Trigger | Consequence |
|---|---|---|---|
| Core | Generic | A product or service now does it as well or better | Buy or adopt; stop investing |
| Generic | Core | The off-the-shelf solution limits the business | Build in-house |
| Supporting | Generic | A product or open-source project appears with more features | Replace and integrate |
| Supporting | Core | The logic is optimised until it cuts cost or earns money | Move in-house, adopt a domain model |
| Core | Supporting | The complexity no longer pays | Cut it back to the minimum; may be outsourced |
| Generic | Supporting | Integrating costs more than a simple in-house version | Build simply |

- The symptom of supporting becoming core is growing complexity. Ask why the logic became complicated. If it does not affect profit, it is **accidental business complexity** and the requirements can be simplified; if it does, the subdomain is becoming core (p. 171; Appendix A, p. 285).
- A type change moves integration too: a new core needs an anticorruption layer and a published language, and teams that went separate ways must now integrate (p. 172-173).
- **Pain is the signal.** When adding functionality hurts because the design cannot carry the complexity, reassess the subdomain and the pattern (p. 173; Appendix A, p. 286).
- Changing the pattern is normal. It is cheap when the first choice was made knowingly (p. 173).

**The reverse check** (Appendix A, p. 285). Choose the logic pattern the requirements need, without speculation. Map it to a subdomain type. Compare with what the business says:

- The business says core, and it can be built in a day: look for finer subdomains, or ask where the advantage really lies. It may not be in the software at all.
- The business says supporting, and only a domain model will do: either the requirements have grown accidental complexity, or the business has not yet noticed a new source of advantage.

**Refactoring between patterns** (p. 174-178):

1. **Transaction script to active record**, when working with the data becomes hard: wrap the complicated structures in active records.
2. **Active record to domain model**, when logic duplicates and state goes inconsistent:
   - find value objects first, and move their logic into them;
   - make every setter private. The compile errors show where outside code changes state; move that logic inside;
   - look for the smallest sets of data that must be strongly consistent. These are the aggregates. Reference the others by ID;
   - choose each aggregate's root and make it the only public interface.
3. **Domain model to event-sourced**, only once the aggregate boundaries are right. Deal with the missing history by generated past events or an explicit migration event.

Go one step at a time. A wrong transaction boundary is far cheaper to fix in a state-based aggregate than in an event-sourced one (p. 210).

**Organisational change** (p. 178-179): new teams split a wide context so each owns one. Partners who lose close contact move to customer and supplier patterns. Teams that cannot cooperate at all may go separate ways, for non-core functionality.

**Knowledge** (p. 179-180): complexity is often hidden at first, and new insight can force a rebuild of the model. So draw wide boundaries while the logic is unclear, and narrow them as it stabilises. Knowledge is also lost over time; an EventStorming session recovers it.

**Growth** (p. 180-183): growth without re-examining decisions produces a big ball of mud. Remove **accidental complexity**, the kind caused by outdated decisions, and manage the essential kind with the tools here:

- subdomains: look again for finer ones, above all inside the core;
- bounded contexts: extract models that have drifted in, and treat contexts that cannot work without calling each other as a boundary problem;
- aggregates: when one holds data that not all its rules need strongly consistent, extract a new aggregate.

## Modernising an existing system

Existing systems benefit most. The approach is not all-or-nothing (p. 201).

**Analyse first** (p. 202-204):

1. Understand the business: its domain, customers, value and competitors.
2. Recover subdomains, starting from the organisation chart.
   - Core: the differentiator, such as in-house algorithms or patents. Also the worst-designed components that everyone dislikes and the business will not let anyone rewrite.
   - Generic: wherever a product, a subscription or open-source software is integrated.
   - Supporting: the rest.
3. Recover the current design. A high-level component is whatever can evolve, be tested and be deployed on its own, even inside one repository.
4. Judge the tactical fit per component: which subdomains it holds, which pattern it uses, whether the pattern matches the complexity.
5. Draw a context map of the components and mark the trouble: several teams on one component, a core implemented twice, a core outsourced, integrations that keep failing, awkward models spreading from legacy or external systems.
6. Where knowledge is lost, run EventStorming.

**Then modernise gradually** (p. 204-210):

- **Avoid the big rewrite.** It carries more risk than business value. Think big, start small.
- **Logical boundaries before physical ones.** First align modules, namespaces and packages with the subdomains. Moving types changes no logic, so it is a safe refactoring. Watch for code that loads types by name, and carry the boundaries into stored procedures and schemas.
- **Make a boundary physical only where it pays**: several teams share one codebase, or one codebase holds conflicting models.
- **Fix the worst mismatch first**: a core subdomain implemented as scripts or active records.
- **Strangler**: build the replacement as a new context, send new requirements to it, move old functionality over piece by piece, and put a thin facade in front to route requests. The legacy and the new context may share a database while this lasts, on condition that the legacy part is retired, and soon.
- **Refactor in place** by the pattern steps above, introducing value objects first.
- **Protect both sides while it lasts**: an anticorruption layer keeps legacy models out of the new code, and an open-host service keeps consumers stable while the inside changes.

## Introducing the approach without the label

Use it as a personal toolbox; an organisational mandate is not needed (p. 211-213).

- **Language**: listen for the experts' terms, ask why two names exist for one thing, use the terms in code and in every conversation.
- **Boundaries**: argue from the reasons. One model per problem, because all-in-one solutions are rarely effective. No conflicting models in one place, because of cognitive load. One team per codebase, because of friction.
- **Patterns**: argue from logic, never from authority. Explicit transaction boundaries protect consistency. Logic in one place stops duplicated rules drifting apart. Small aggregates limit complexity and load.

## EventStorming

A workshop in which a mixed group models one business process on a wall with sticky notes. The model is a bonus; the value is the shared understanding and the language that come out of building it (p. 185, 195).

**Who and what** (p. 186-187): engineers, domain experts, product owners, testers, designers, support staff. At most about 10 people, two to four hours, a long wall, a marker each, room to stand and move.

**The ten steps** (p. 187-195):

| # | Step | What happens | Note |
|---|---|---|---|
| 1 | Unstructured exploration | Everyone writes **domain events**, past tense, in any order, until the flow slows | Orange |
| 2 | Timelines | Order the events: happy path first, then alternatives and errors; remove duplicates, add missing ones | |
| 3 | Pain points | Mark bottlenecks, manual steps, missing knowledge. Keep adding in later steps | Pink, turned as a diamond |
| 4 | Pivotal events | Mark events where the context or phase changes. They hint at bounded-context boundaries | Vertical bar |
| 5 | Commands | What triggers each event, in the imperative; add the **actor** where obvious | Light blue; small yellow for the actor |
| 6 | Policies | For a command with no actor, the event that triggers it, with its condition | Purple |
| 7 | Read models | The data the actor looks at before issuing the command | Green |
| 8 | External systems | Systems outside the domain that issue commands or receive events | Pink |
| 9 | Aggregates | Group related commands and events | Large yellow |
| 10 | Bounded contexts | Group aggregates that are related by function or coupled through policies | Drawn boundaries |

After step 8, every command is issued by an actor, a policy or an external system (p. 194).

**How to use it**:

- Begin with steps 1 to 4 over the whole business for the big picture. Then run all ten per business process that matters (p. 195).
- Run it to build a language, model a process, explore new requirements, recover lost knowledge, improve a process, or onboard people (p. 196).
- Skip it for a simple, sequential process with no interesting logic (p. 196).
- The steps are guidance; adapt them (p. 195).
- Facilitation: show a legend of the colours, ask questions when energy drops or move to the next step, draw in quiet people, restart after a break by walking the model (p. 196-197).
- Remote sessions lose participation. If unavoidable, limit to about five people, run several sessions and merge the models (p. 197-198).

The output is a direct blueprint for an event-sourced domain model: contexts, aggregates, events (p. 195).

## Microservices

- A **service** is defined by its public interface. A **microservice** is a service with a very small public interface, which is why it hides its database (p. 217-219).
- **Local complexity** is inside each service; **global complexity** is in the interactions. Minimising one alone is a local optimum: a monolith can be all local complexity, and many tiny services all global (p. 221-222).
- Aim for **deep** services: a small interface over substantial logic. A shallow service adds an interface and moves no complexity out of sight (p. 222-224).
- Size-based definitions of a microservice ignore the system, which is the thing being designed (p. 224).
- **Bounded context: widest valid boundary. Microservice: narrowest. Aggregate: never split.** A service per aggregate is shallow whenever the aggregate works closely with others in its subdomain, shares value objects with them, or changes with them (p. 226-228).
- **Aligning services with subdomains is the safe default**, because a subdomain is a coherent set of use cases over the same data and so is deep by nature. A wider context, or a single aggregate as a service, are exceptions with a stated reason such as a non-functional requirement (p. 229).
- An open-host service and an anticorruption layer both make a service deeper: each narrows the interface that others see (p. 229-231).
- A wide bounded context run as one deployable is a valid design, not a big ball of mud (p. 226).

## Event-driven architecture

Event-driven architecture is how services talk; event sourcing is how one service stores state. The events of the second are not meant for the first (p. 233-234). An **event** states what has already happened and cannot be rejected. A **command** asks for an operation and can be (p. 235).

| Event type | Carries | Use when |
|---|---|---|
| **Event notification** (p. 236-237) | Just enough to say something changed; the consumer queries for details | The consumer must read the producer's latest state; the data is sensitive and the query can check authorisation; consumers compete and the query can lock |
| **Event-carried state transfer** (p. 237-238) | The state that changed, whole or as the changed fields | Consumers can work with eventually consistent data and keep a local copy, which survives the producer being down |
| **Domain event** (p. 239-240) | Everything that describes a business event | Modelling inside the context. Outside it, sparingly: one domain event is not a full picture of state |

Couplings to avoid (p. 241-244):

- **Implementation coupling**: consumers subscribe to a producer's internal events, so every internal change breaks them. Expose a restrained set of public events.
- **Functional coupling**: several consumers each rebuild the same projection of the producer's data. Let the producer build it once and publish it.
- **Temporal coupling**: a consumer assumes order by waiting a fixed time. Have the upstream announce completion with a notification.

Heuristics (p. 245-246):

- **Assume the worst**: slow networks, failing servers, messages late, duplicated and out of order. Publish through an outbox, let consumers deduplicate and reorder, and use a saga or process manager where compensation is needed.
- **Events are public interface.** Separate public events from private ones.
- **Pick the type by the consistency the consumer needs**: state transfer for eventual consistency, notification plus query to read the last write.

Events alone neither decouple a system nor make it resilient; applied carelessly they turn a modular monolith into a distributed big ball of mud (p. 233, 243).

## Analytical data and data mesh

- Operational models (OLTP) are built around entities and their lifecycles. Analytical models (OLAP) are built around **facts**, the business activities that happened and are appended and never changed, and **dimensions**, the attributes that describe them (p. 249-253). The two serve different users and should stay separate models.
- A warehouse aims at one enterprise-wide model, and a lake at one raw store. Both read operational databases directly, so an internal schema change breaks the pipelines, and both end in piles of ad hoc ETL owned by people far from the domain (p. 254-259).
- **Data mesh** applies the principles of this skill to analytical data (p. 259-264):

| Data mesh principle | The same idea here (the pairing for the last two rows is this skill's reading) |
|---|---|
| Decompose data around domains: each context owns its analytical model as well | Bounded contexts; no enterprise-wide model |
| Data as a product: served through public, versioned, monitored output ports | Open-host service with a published language; CQRS projects the analytical model |
| Enable autonomy: a platform team supplies the infrastructure | Teams own their contexts end to end |
| Build an ecosystem: federated governance sets the interoperability rules | Integration patterns between contexts |

- Analytics reads a context's published output, never its operational database (p. 256, 261).
- The team that owns the context owns the quality of its analytical data (p. 261).
