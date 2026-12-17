# Terms and their sources

Use the official term when naming code or explaining a design. Each row says who owns the term. "Checked" means the quote was read on the source page; "unchecked" means it comes from general knowledge or a secondary copy.

## The pattern

| Term | Meaning | Source | Status |
|---|---|---|---|
| Hexagonal Architecture, Ports and Adapters | "Allow an application to equally be driven by users, programs, automated test or batch scripts, and to be developed and tested in isolation from its eventual run-time devices and databases." | Alistair Cockburn, 2005, https://alistair.cockburn.us/hexagonal-architecture/ | checked |
| Port | A purposeful conversation the application has with the outside, defined in the application's terms. A driven port "is expressed purely in terms of concepts that make sense in the application language". | Cockburn 2005; Cockburn and Garrido de Paz, *Hexagonal Architecture Explained*, 2024, updates 2025 | checked |
| Primary / driving port, secondary / driven port | Driving: what the app offers (an API). Driven: what the app needs (an SPI). The book names ports `For…ing`, e.g. `ForGettingTaxRates`. | Cockburn 2005; Juan Manuel Garrido de Paz, 2018, https://jmgarridopaz.github.io/content/hexagonalarchitecture.html | checked |
| Adapter, driving adapter, driven adapter | An adapter "allows a technology to interact with a port". "A graphical user interface or GUI is an example of an adapter." | Cockburn 2005; Garrido de Paz 2018 | checked |
| Application, domain | The inside of the hexagon. The pattern "says nothing about the structure of the inside", so other patterns fill it. | Garrido de Paz 2018; Cockburn updates 2025 | checked |
| Configurable Dependency, configurator | "The property we want is that the dependency is configurable"; dependency injection is one way to get it. The configurator wires adapters to ports. | Cockburn 2012, read in Garrido de Paz's copy, https://jmgarridopaz.github.io/content/confdep.html | copy only |
| Number of ports | Cockburn favours "a small number, two, three or four ports", but sees no "particular damage in choosing the 'wrong' number". | Cockburn 2005 | checked |

## The inside of the hexagon

| Term | Meaning | Source | Status |
|---|---|---|---|
| Clean Architecture, Dependency Rule | "Source code dependencies can only point inwards." Circles: Entities, Use Cases, Interface Adapters, Frameworks and Drivers. | Robert C. Martin, 2012, https://blog.cleancoder.com/uncle-bob/2012/08/13/the-clean-architecture.html | checked |
| Use case | Application-specific business rules: one thing the app does. | Martin 2012 | checked |
| Functional Core, Imperative Shell | A pure core "surrounded by a shell of imperative code" that does the I/O "based on values produced by the functional core". | Gary Bernhardt, 2012, https://www.destroyallsoftware.com/screencasts/catalog/functional-core-imperative-shell | description only |
| Dependency Inversion Principle | "High-level modules should not depend on low-level modules. Both should depend on abstractions." | Robert C. Martin, 1996; quoted on Cockburn's 2005 page | via Cockburn |

## Contracts and independence

| Term | Meaning | Source | Status |
|---|---|---|---|
| Consumer-Driven Contracts | The consumer states what it needs from a provider; the provider is tested against those needs. | Ian Robinson, martinfowler.com, 2006; tool: Pact | unchecked |
| Design by Contract | A call's contract: preconditions, postconditions, invariants. | Bertrand Meyer, 1986 | unchecked |
| Liskov Substitution Principle | Any implementation of an interface can replace another without the caller noticing. | Barbara Liskov, 1987 | unchecked |
| Contract tests | One test suite, written against the interface, run against every implementation. | J.B. Rainsberger, "Integrated Tests Are a Scam", 2009 | unchecked |
| Role interface | An interface cut by what one client needs, not by what one provider has. | Martin Fowler, bliki, 2006 | unchecked |
| Required and provided interface | The interface a component needs, and the one it offers. | UML 2 component diagrams | unchecked |
| Command-Query Separation | A method either changes state (command) or returns data (query), not both. | Bertrand Meyer | unchecked |

## Wiring

| Term | Meaning | Source | Status |
|---|---|---|---|
| Composition Root | "A (preferably) unique location in an application where modules are composed together", "as close as possible to the application's entry point". Application code "is never composed": it receives its dependencies. | Mark Seemann, 2011, https://blog.ploeh.dk/2011/07/28/CompositionRoot/ | checked |
| OpenAPI, generated clients | OAS "defines a standard, language-agnostic interface to HTTP APIs" that tools use "to generate servers and clients". FastAPI derives the document from code (code-first). | OpenAPI 3.1.0, https://spec.openapis.org/oas/v3.1.0.html; https://fastapi.tiangolo.com/advanced/generate-clients/ | checked |

## Domain-Driven Design terms used with it

| Term | Meaning | Source | Status |
|---|---|---|---|
| Repository | "Mediates between the domain and data mapping layers using a collection-like interface for accessing domain objects." A driven port that stays collection-like. | Hieatt and Mee, in Fowler's PoEAA, https://martinfowler.com/eaaCatalog/repository.html | checked |
| Anti-Corruption Layer | "An isolating layer to provide your system with functionality of the upstream system in terms of your own domain model." For a cooperative upstream, a simple translation layer is enough. | Eric Evans, *DDD Reference*, 2015 | checked |
| Ubiquitous Language | "Use the model as the backbone of a language", in all communication "and in the code". | Evans, *DDD Reference*, 2015 | checked |

## Terms that do not fit

- **Backend for Frontend (BFF)** (Phil Calçado, 2015; Sam Newman, 2015): an extra server-side layer per user experience, in front of general-purpose services. An API shaped by one UI that holds the use cases itself is not a BFF; call it the backend's HTTP driving adapter, or a UI-shaped API.
- **Onion Architecture** (Jeffrey Palermo, 2008): same inward coupling, but "unashamedly biased toward object-oriented programming". Adds nothing Clean Architecture doesn't give.
- **Contract-first, API-first**: no primary source owns these terms. With FastAPI the contract is generated from code; say "OpenAPI generated from the backend".
