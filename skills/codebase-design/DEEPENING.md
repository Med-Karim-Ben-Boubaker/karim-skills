# Deepening

How to deepen a cluster of shallow modules safely, given its dependencies. Assumes the vocabulary in [SKILL.md](SKILL.md): **module**, **interface**, **seam**, **adapter**.

## Dependency categories

When assessing a candidate for deepening, classify its dependencies. The category determines how the deepened module is tested across its seam.

### 1. In-process

Pure computation, in-memory state, no I/O. Always deepenable: merge the modules and test through the new interface directly. No adapter needed.

### 2. Local-substitutable

Dependencies that have local test stand-ins (an in-process database such as PGLite, an in-memory filesystem). Deepenable if the stand-in exists. A stand-in that runs in memory within `tdd`'s FIRST limits serves the unit tests; one that needs a real engine or a container is a marked integration test, and the unit tests use an in-memory fake instead (`tdd`'s mocking.md). Either way the seam is internal: the stand-in is swapped in there, and the module's external interface gains nothing. Inside an application built with ports and adapters, this internal seam lives in the driven adapter; the application still reaches the database through a port (`ports-and-adapters`).

### 3. Remote but owned (Ports & Adapters)

Your own services across a network boundary (microservices, internal APIs). Define a **port** (interface) at the seam. The deep module owns the logic; the transport is injected as an **adapter**. Tests use the port's fake adapter (`Fake` + the port). Production uses an HTTP/gRPC/queue adapter.

Recommendation shape: *"Define a port at the seam, implement an HTTP adapter for production and a fake adapter (`Fake` + the port) for testing, so the logic sits in one deep module even though it's deployed across a network."*

### 4. True external (Fake)

Third-party services (Stripe, Twilio, etc.) you don't control. The deepened module takes the external dependency as an injected port; tests use the port's fake (`ports-and-adapters`).

## Seam discipline

- **One adapter means a hypothetical seam. Two adapters means a real one.** Don't introduce a port unless at least two adapters are justified (typically production + test). A single-adapter seam is just indirection.
- **Internal seams vs external seams.** A deep module can have internal seams (private to its implementation, where its tests swap in a stand-in) as well as the external seam at its interface. Don't expose internal seams through the interface just because tests use them.

## Testing strategy: replace, don't layer

- Old unit tests on shallow modules become waste once tests at the deepened module's interface exist; delete them.
- Write new tests at the deepened module's interface. The **interface is the test surface**.
- Tests assert on observable outcomes through the interface, not internal state.
- Tests should survive internal refactors, since they describe behaviour, not implementation. If a test has to change when the implementation changes, it's testing past the interface.
