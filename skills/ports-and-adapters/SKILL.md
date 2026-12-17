---
name: ports-and-adapters
description: "Hexagonal Architecture (Ports and Adapters) so parts are built independently: consumer-owned ports, a fake and a contract test suite per port, a composition root, the layout and build order. Use when designing or reviewing an app's structure, or adding a data source, API, database, LLM client or fake backend."
---

# Ports and Adapters

The goal is **independent development**: each developer builds their part against a port and a fake, and the parts fit when they meet. Two ideas carry it:

- **The consumer owns the port.** Whoever needs data or a service states what it needs, in its own domain words. How the data is fetched is the adapter's job alone.
- **The contract test suite defines "complies".** Every adapter of a port, fake or real, must pass the same suite. A passing adapter can be swapped in without anyone else changing code.

The pattern is Alistair Cockburn's **Hexagonal Architecture**, also called **Ports and Adapters** (2005). Its intent: let an application "be driven by users, programs, automated test or batch scripts, and be developed and tested in isolation from its eventual run-time devices and databases." Domain types and the pure core are `principle-design-the-core`; how much design a module deserves, and whether it needs a hexagon at all, is `principle-let-the-domain-drive-design`; the seam vocabulary is `codebase-design`.

## The parts and their official names

```
driving actor → driving adapter → [driving port → APPLICATION → driven port] → driven adapter → driven actor
 (user, UI,       (HTTP routes,     (use cases the  (use cases +   (what the app   (Postgres, Stripe, (database,
  MCP host,        MCP server,       app offers)     pure domain     needs, in its    LLM client,        other service,
  test, cron)      CLI, test)                        core)           own words)       in-memory fake)    model)
```

| Term | What it is |
|---|---|
| **Application** (the hexagon) | Use cases plus the domain core. Knows ports only, never a technology. |
| **Domain core** | Pure functions over domain types: the business rules. No I/O, no clock, no config. |
| **Use case** | One thing the app does: load through driven ports, call the core, save. |
| **Driving port** (primary) | What the application offers: its use cases, as functions or an interface. |
| **Driven port** (secondary) | What the application needs: an interface it owns, e.g. `CaseStore`, `Catalog`, `Payments`, `Model`. |
| **Driving adapter** | Turns an outside call into a use-case call: HTTP routes, MCP server, CLI, agent tools, a test. |
| **Driven adapter** | Implements a driven port with a technology: Postgres, an MCP client, an LLM endpoint, an in-memory fake. |
| **Driving / driven actor** | The thing outside: a user or UI that starts calls; a database or service that is called. |
| **Configurator** (composition root) | The one place, at the entry point, that picks an adapter per port and hands it in. |
| **Fake adapter** | A working in-memory or recorded implementation of a port, for tests, demos and parallel work. |

## Rules

1. **Cut driven ports by need, not by technology.** `CaseStore`, `Catalog`, `Payments`, not `SqlPort` or `HttpPort`. SQL versus NoSQL is a choice between two adapters of `CaseStore`.
2. **Write ports in the domain's words.** Port names, method names and types use the team's ubiquitous language, the same words the API, database and people use. No ORM rows, HTTP payloads or SDK types cross a port; adapters translate.
3. **A port is a contract, not only a type.** Next to each method, state what it guarantees, which errors it raises (`NotFound`, `Invalid`, `Conflict`, `Unavailable`), and what it refuses. Separate **commands** (change state, return the new state) from **queries** (read, change nothing).
4. **Every port has a fake and a contract test suite.** The fake is a real implementation, in memory or replaying recorded data, that passes the same suite as the production adapter. That is what lets a consumer start before the provider exists, and it keeps the fake from promising more than the real adapter must deliver.
5. **A port holds only what every real adapter can deliver.** No optional capabilities, no `supports_x()` flags: they make every consumer ask "can you?" before each call, which couples it to the adapter plugged in, and the contract suite can no longer say what "complies" means. First ask where the gap is:
   - **No source can serve the method at all:** drop the method and the feature, and extend the port when a source exists.
   - **The source exists but lacks data for some records** (reviews for some products only): keep the method and make the gap a value of its return type, e.g. `{ kind: "recorded", items } | { kind: "notRecorded" }`. Every adapter serves both cases. Never return an empty list for "unknown": it claims "none", which is false.
6. **Only adapters know a technology.** Use cases and the core import no database driver, HTTP client, MCP SDK or model SDK. Grep for those imports outside `adapters/`: any hit is a leak.
7. **Inject, don't import.** The configurator builds adapters from settings and passes them in: constructor arguments in Python, React context or props in the UI. Use cases and components never import an adapter module.
8. **Every driving adapter calls the same driving port.** The HTTP API, the MCP server, the agent's tools and the tests all call the same use cases, so behaviour can't drift between channels. A driving adapter parses, checks auth, calls one use case, and formats the reply; no business rules.
9. **Across a network, each side is its own hexagon.** A frontend has its own ports (`Cases`, `Sites`), an `http` adapter and a `fake` adapter. Its `http` adapter talks to the backend's HTTP driving adapter, never to the backend's ports directly, and never to a data source: data sources need secrets and some data is licensed. Generate the frontend's API types from the backend's OpenAPI document so the two cannot drift.
10. **A port pays rent.** Don't add a port where nothing varies. Two adapters (real and fake) count as varying when the dependency is I/O and a test or a consumer needs the fake today; logic you can test in memory directly needs no port. How much structure a module deserves at all: `principle-let-the-domain-drive-design`, step 5.

## Layout

Use these folder names unless the repo already has its own; then map the repo's names to these terms in its `AGENTS.md`. `references/layouts.md` has code for each part in Python and TypeScript.

```
backend/src/<app>/
  domain/              pure rules and domain types
  application/
    ports.py           driven ports (typing.Protocol) with their contracts
    use_cases/         one module per use case; this is the driving port
  adapters/
    driving/http/      FastAPI routers
    driving/mcp/       MCP server tools
    driven/postgres/   one folder per technology
    driven/fake/       fakes (Fake…), fixture files in fake/fixtures/
    driven/missing/    placeholders (Missing…)
  main.py              configurator: settings → adapters → app
tests/contracts/       one suite per driven port, run against every adapter

frontend/src/
  ports/               TypeScript interfaces with their contracts
  adapters/http/       calls the backend API, using generated types
  adapters/fake/       fixtures
  app/                 routes and components; receive ports through context
  main.tsx             configurator
```

## Naming adapters

The name says where an adapter's data comes from, so a fake never passes for the real thing:

| Kind | Class | Folder | Setting value |
|---|---|---|---|
| Real: calls the real source | the source + the port: `StripePayments`, `PostgresCaseStore` | `driven/<source>/` | the source: `stripe`, `postgres` |
| Fake: fixture data for tests and demos, never production | `Fake` + the port, one per port: `FakeCatalog`, `FakeShippingRates` | `driven/fake/`, data in `driven/fake/fixtures/` | `fake` |
| Placeholder: the real adapter is not built yet (build step 5), every call raises `Unavailable`; never for a source that doesn't exist (rule 5) | `Missing` + the port: `MissingShippingRates` | `driven/missing/` | none; the configurator wires it |

One fake per port: it serves every test, demo and failure behaviour from its fixtures. Extend it rather than add a second; add one only when it truly can't serve, named `Fake` + qualifier + the port.

Don't use `Memory`, `InMemory`, `Recorded`, `Fixture` or `Scripted` as a prefix: they hide that the data is fake.

## Building a feature

Build each feature as a vertical slice, in this order. Each step can be done by a different person once the step before it is merged.

1. **Port.** The consumer writes or extends the port in domain words, with its contract.
2. **Contract tests.** Write the suite that any adapter of the port must pass.
3. **Fake adapter.** Make it pass the suite. Consumers can now build against it.
4. **Use case and core.** Test them with fakes only; these tests run in milliseconds.
5. **Real adapter.** Make it pass the same suite against the real system, in a sandbox.
6. **Driving adapter.** Add the route or MCP tool, then regenerate the frontend's API types.
7. **Frontend.** Extend the frontend port, its `fake` adapter, then its `http` adapter.

**Changing a port is changing a contract.** The consumer proposes the change, updates the contract tests and the fake in the same commit, and the providers update their adapters until the suite passes again.

## Reviewing a design or a diff

- Does a technology import appear outside `adapters/`?
- Does any port name a technology (`Sql…`, `Http…`, `Mcp…`)?
- Does every port have a fake, and does one contract suite run against all its adapters?
- Does a port hold a method one adapter can't serve (a `NotImplementedError`, a `supports_…` flag)?
- Does a component or use case import an adapter instead of receiving it?
- Do two driving adapters hold the same rule twice instead of calling one use case?
- Does the frontend call a data source, or the backend's internals, directly?
- Do ORM rows or HTTP payloads cross a port?

## Common misreadings

- **One port in the middle of the backend.** There are two kinds, with the application between them: driving ports in front, driven ports behind.
- **A frontend adapter plugged into a backend port.** It sends HTTP to the backend's driving adapter; the network boundary lies between the two adapters.
- **"BFF" for a UI-shaped API.** A Backend for Frontend is an extra layer in front of other services. An API shaped by one UI that holds the use cases itself is just the backend's HTTP driving adapter.
- **A second client reusing the first client's adapter.** An MCP host or a CLI gets its own driving adapter on the backend, calling the same use cases.

## When it bends

How much structure a module deserves, and whether it needs a hexagon at all: `principle-let-the-domain-drive-design`, step 5.

## References

| File | Read when |
|---|---|
| `references/terms.md` | naming a part, or explaining the design with its official terms and their sources |
| `references/layouts.md` | writing the code: a port with its contract, a fake, contract tests, a real adapter, a use case, driving adapters and the configurator, in Python and TypeScript |

**Terms:** Hexagonal Architecture (Cockburn, 2005), port, adapter, driving and driven (primary and secondary) port, configurable dependency, composition root (Seemann, 2011), Dependency Rule (Martin, "The Clean Architecture", 2012, and *Clean Architecture*, 2017), functional core imperative shell (Bernhardt, 2012), consumer-driven contracts (Robinson, 2006), contract test (Rainsberger, "Integrated Tests Are a Scam", 2009; the term itself in his 2017 writing), role interface (Fowler, 2006), Design by Contract (Meyer, "Applying Design by Contract", *IEEE Computer*, 1992), Liskov Substitution Principle (Liskov, 1987), Command-Query Separation (Meyer, *Object-Oriented Software Construction*, 1988), test double and fake (Meszaros, *xUnit Test Patterns*, 2007), Repository (Fowler, *PoEAA*, 2002), anticorruption layer (Evans, *Domain-Driven Design*, 2003).
