# Tactical design: logic patterns, architecture, communication

Tactical design answers **how**. Page numbers are book pages of Khononov, *Learning Domain-Driven Design* (2021), chapters 5 to 10. These patterns are not what makes a design domain-driven: they are tools, and the domain decides which one a subdomain gets (p. 75, 211).

## Contents

- The four business-logic patterns
- Domain model: value objects, aggregates, domain events, domain services
- Event-sourced domain model
- Architecture: layered, ports and adapters, CQRS
- Testing strategy
- Publishing events: the outbox
- Long-running processes: saga and process manager
- Naming across this repo's skills

## The four business-logic patterns

| Pattern | What it is | Fits | Fails when |
|---|---|---|---|
| **Transaction script** (p. 63-69) | One procedure per public operation, each all-or-nothing | ETL-like logic: supporting subdomains, adapters to external systems, the inside of an anticorruption layer | Logic grows complex: rules duplicate across scripts and drift apart. Never for a core subdomain (p. 69) |
| **Active record** (p. 69-71) | Objects that wrap database rows with CRUD methods; a script on top holds the logic | Simple logic on complex data structures: object trees, one-to-many, many-to-many | Rules and invariants arrive: public setters let any caller corrupt state (p. 71, 76) |
| **Domain model** (p. 75-96) | Objects that hold behaviour and data together, free of infrastructure | Complex state transitions, rules and invariants: core subdomains | The logic is simple: the pattern is then accidental complexity (p. 71) |
| **Event-sourced domain model** (p. 99-115) | A domain model whose aggregates persist every change as a domain event; state is derived | Core subdomains that move money, owe an audit log, or need deep analysis of their history | No such need exists: the learning curve and the moving parts are not repaid (p. 111-112) |

The book's decision tree (figure 10-7, p. 166) branches on the subdomain type first: supporting or generic integration leads to the first two rows, core to the last two, and the history question is asked only for core. The author's stated preference is the simple tools, with the advanced patterns "only when absolutely necessary" (p. 167).

How to tell simple from complex logic (p. 162-163): complex logic has business rules, invariants and algorithms; simple logic mostly validates input. A second test is the language itself: does it describe CRUD operations, or processes and rules?

Every pattern keeps the transaction script's one duty: **each operation succeeds or fails as a whole** (p. 64). The ways it goes wrong (p. 65-68):

- several updates with no transaction around them;
- a database write plus a message publish, which is a distributed transaction. Use an outbox instead;
- a single update whose reply to the caller is lost, so the caller retries and the change applies twice. Make the operation idempotent or use optimistic concurrency.

The label "anemic domain model" for active record is a verdict on using it for complex logic, not on the pattern (p. 71).

## Domain model

### Value objects (p. 77-83)

- A value object is identified by its values, has no ID, is immutable, and compares by value. Operations return new instances.
- Use one wherever you can: for the elements that describe properties of other objects, such as IDs, names, phone numbers, statuses.
- Put the validation and the logic for the value inside it, so the check cannot be skipped.
- Money is always a value object.

`principle-design-the-core` covers the wider idea of encoding rules in types.

### Entities and aggregates (p. 83-91)

An **entity** has an explicit identity and changes over time. Entities exist only inside an **aggregate**: a hierarchy of entities and value objects that shares one transactional boundary and protects the consistency of its data. This differs from the common list that treats the entity as a building block of its own.

| Rule | Why |
|---|---|
| Only the aggregate's own logic changes its state; everything outside reads (p. 84) | The rules live in one place and cannot be bypassed |
| State changes go through **commands** on the public interface, which validates input and enforces every rule and invariant (p. 85) | Callers cannot leave the aggregate half-valid |
| The **aggregate root** is the only entry point; inner entities are reached through it (p. 90-91) | One door to guard |
| One aggregate instance per database transaction (p. 87) | The aggregate is the consistency boundary. Needing two in one commit signals wrong boundaries |
| Keep it as small as possible: inside goes only what must be strongly consistent (p. 89) | Large aggregates hurt performance and scale |
| Membership test: would the aggregate's logic reach an invalid state if this data were only eventually consistent? If yes, it belongs inside (p. 90) | Separates what the rules need from what is merely related |
| Reference other aggregates by ID (p. 90) | Makes the boundary visible in the code |
| Carry a version field, incremented on every update, checked on write (p. 86-87) | A concurrent writer must fail and retry instead of overwriting |
| Name the aggregate, its fields, its commands and its events in the ubiquitous language (p. 92) | The code reads as the experts speak |

The **application layer** around an aggregate stays thin: load, execute the command, save, return (p. 86).

Invariants reduce complexity even though the class looks busier: fewer independent values can vary, so behaviour is easier to predict (p. 94-95).

### Domain events (p. 91-92)

A message describing something significant that has happened in the business. Name it in the past tense, precisely for what happened, and include all the data related to the event. Events are part of the aggregate's public interface.

### Domain services (p. 92-93)

A stateless object for logic that belongs to no single aggregate or value object, typically a calculation that reads several aggregates. It does not lift the rule of one aggregate per transaction, and it has nothing to do with microservices.

## Event-sourced domain model

The events are the source of truth. An operation loads the aggregate's events, rebuilds state from them, executes the command, and appends the new events with the version it expects; the event store raises a concurrency error if events arrived in between (p. 107-109). The **event store** is append-only and is the only strongly consistent storage.

What it buys (p. 111):

- **Time travel**: any past state, and debugging after the fact.
- **Deep insight**: new projections over old events, for questions nobody asked when the data was written.
- **Audit log**: strongly consistent, and it falls out of the design.
- **Finer concurrency**: on conflict, read the events that arrived in between and decide whether they really collide.

What it costs (p. 112): a learning curve for the team; evolving event schemas, since events are immutable; more moving parts, CQRS included.

Answers to the usual objections:

| Objection | Answer |
|---|---|
| Rebuilding state from events is slow | Measure against the aggregate's expected lifetime. The cost shows only past roughly 10,000 events per aggregate; most stay under 100. A snapshot below that is accidental complexity. First recheck the aggregate's boundaries (p. 112-113) |
| The store will not scale | Shard by aggregate ID; all events of one instance in one shard (p. 114) |
| Data must be deletable | Encrypt sensitive fields with a key per aggregate and delete the key: a forgettable payload (p. 114) |
| A log file would do | A write to two stores is not consistent; the log drifts from the state (p. 114) |
| Write state and a log row in one transaction | Consistent, but nothing forces every change to be logged, and the log's shape decays (p. 115) |
| A database trigger into a history table | It records what changed, never why, which limits new projections (p. 115) |

Moving an existing state-based aggregate to events (p. 176-178): either generate plausible past events, which can be tested by projecting them back to the current state but invents history, or write one explicit migration event that admits the history is unknown, which stays in the store for good.

## Architecture

Terms vary between authors: service layer, application layer and use-case layer are one thing; business-logic layer, domain layer and core are one thing; hexagonal, onion and clean architecture are one pattern (p. 124, 128).

| Pattern | Shape | Fits |
|---|---|---|
| **Layered** (p. 118-125) | Presentation, business logic, data access, each depending on the one below. Add a **service layer** as a facade when the logic needs orchestration | Transaction script (three layers: the scripts are the service layer) and active record (four layers) |
| **Ports and adapters** (p. 125-128) | Business logic in the centre depending on nothing; infrastructure implements the ports it defines; an application layer as facade | Domain model, which must know nothing of persistence |
| **CQRS** (p. 128-134) | One **command execution model** that is the strongly consistent source of truth, plus read-only **read models** projected from it | Required with an event-sourced domain model, which can otherwise only fetch one aggregate by ID. Useful with any pattern whose data must live in several models or databases |

A layer is a logical boundary; a tier is a physical one (p. 125). `ports-and-adapters` owns the layout, the fakes and the contract tests.

CQRS rules (p. 130-133):

- Commands act only on the command model. Read models are read-only.
- A projection can be wiped and rebuilt from scratch at any time.
- **Synchronous projection** uses a catch-up subscription: fetch the records after the last checkpoint, update the read model, store the new checkpoint. The checkpoint must be monotonic or records are skipped. Reset it to zero to rebuild.
- **Asynchronous projection** publishes changes on a message bus. Out-of-order and duplicate messages corrupt read models, and rebuilding is hard. Start with a synchronous projection and add an asynchronous one on top only if needed.
- A command may return data, and often should, as long as the data comes from the strongly consistent model.

**Choose per subdomain.** Architecture is not a system-wide or context-wide principle: slice a bounded context vertically, one module per subdomain, each with the pattern it needs (p. 134).

## Testing strategy (p. 164-165)

| Logic pattern | Emphasis | Why |
|---|---|---|
| Domain model, event-sourced or not | **Pyramid**: mostly unit tests | Aggregates and value objects are self-contained units of business logic |
| Active record | **Diamond**: mostly integration tests | The logic is spread over the service layer and the records, so the joint is what needs testing |
| Transaction script | **Reversed pyramid**: mostly end-to-end tests | The logic is simple and the layers few, so the whole flow is the cheapest thing to verify |

The book's text for the diamond names the pyramid by mistake (p. 165); its decision tree (figure 10-7, p. 166) shows the diamond for active record.

## Publishing events: the outbox (p. 143-147)

- Publishing from inside the aggregate sends the event before the commit; a failed commit cannot call it back.
- Publishing from the application layer after the commit loses the event when the process dies in between.
- **Outbox**: commit the state and the new events in one transaction, in an outbox table or inside the aggregate's own document. A relay then publishes them and marks them published, by polling or by tailing the database's transaction log.
- Delivery is at least once. A relay that crashes after publishing will publish again, so consumers handle duplicates.

## Long-running processes (p. 147-154)

| | **Saga** | **Process manager** |
|---|---|---|
| What it does | Listens for events and issues the matching commands; on failure issues compensating commands | Holds the state of a sequence and decides the next step |
| Shape | Linear matching of events to commands | Branching, with decisions |
| Starts | Implicitly, when an event is observed | Explicitly: no single source event defines it |
| Built as | A stateless handler, or an aggregate when it must track progress | An aggregate with its own ID and persistent state |

Rules:

- A saga with if-else logic choosing the course of action is a process manager (p. 151). Much writing calls both "saga".
- Both record the commands to send as events and let an outbox relay execute them, so a crash at any step loses nothing (p. 149-150).
- **Only data inside an aggregate is strongly consistent; everything outside is eventually consistent** (p. 150). Operations that need strong consistency belong in one aggregate. A saga used to hold two aggregates together is a wrong boundary in disguise.

## Naming across this repo's skills

This mapping is this skill's own, not the book's.

| Khononov | `ports-and-adapters`, `principle-design-the-core` |
|---|---|
| Application layer, service layer | Use cases |
| Business-logic layer, domain model | Domain core |
| Infrastructure layer | Adapters |
| Anticorruption layer | A driven adapter that translates a foreign model |
| Open-host service, published language | A driving adapter with its own public schema |
