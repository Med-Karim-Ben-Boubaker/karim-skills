# Review baseline

The checks the Standards axis carries on top of the repo's documented standards. Each is a labelled judgement call ("possible duct tape"), never a hard violation; a documented repo standard overrides it, and anything tooling already enforces is skipped.

Each check reads *signal* → *fix*; match it against the diff. The skill named in each heading holds the reasoning; where a fix names a pattern, the `design-patterns` skill says which one the code has earned and its simplest form.

**Keep it simple** (`principle-keep-it-simple`)
- **Unrequested**: code, options, files or tests the request didn't ask for. Tests of a limit, bad input or fault the spec or brief names, and the tests a `break-change` pass kept, are requested. → cut, or list under "Noticed, not done".
- **Speculative Generality**: an abstraction, parameter, hook or interface with one user. → inline it until a real need shows.
- **Shotgun Surgery / Divergent Change**: one change edits many files, or one module changes for unrelated reasons. → put what changes together in one place.
- **Second path**: a shim, alias, flag or old code path kept for callers we control. → migrate the callers, delete the old path.
- **Mysterious Name**: a name that doesn't say what the thing is, or two names for one concept. → rename to the glossary's term; if no honest name comes, the design is murky.
- **Duplicated knowledge**: the same rule encoded in two places. → one source of truth.
- **Middle Man**: a function or class that only delegates. → call the real target.
- **Comments**: any comment, docstring or commented-out code outside the keep-list of `remove-comments`. → run `remove-comments`; it deletes them and fixes what they covered for.

**Fix root causes** (`principle-fix-root-causes`)
- **Duct tape**: a new branch, fallback, default, retry, broad `except` or magic number with no state that can really happen behind it. → find and fix the cause.
- **Masked failure**: a caught error turned into a default, a placeholder or a success status. → let it raise.
- **One instance as a rule**: a town, file, layout or fixture named as a rule in code, prompts or tests. → write the general case.
- **No guard against recurrence**: a fix with no test, type or lint that goes red without it. → add one.

**Design the core** (`principle-design-the-core`)
- **Flag bag / Primitive Obsession / Data Clumps**: booleans or optionals whose valid combinations live in a comment, a string standing in for a concept, fields that always travel together. → a sum type, a value object, one type.
- **Repeated Switches**: the same `if`/`match` on a type in several places. → one table or one exhaustive match.
- **Re-validation**: input checked again inside the core. → parse once where it enters.
- **I/O in the core**: core code importing a database, HTTP, SDK or LLM client, or reading the environment or the clock. → pass it in.
- **Rent-free port**: an interface with one implementation and no test fake. → remove it.

**Design for operations** (`principle-design-for-operations`)
- **Non-idempotent rerun**: a rerun duplicates rows, files or messages. → upsert, key or completion marker.
- **Shared writer**: two writers on one file, key or partition. → one each.
- **Unbounded wait**: a remote call with no timeout, or a retry on a non-idempotent call. → bound it, or don't retry.
- **Config in code**: a deploy-specific value with a default in code, an `export` in a script, or config passed as a flag. → read it from the environment.
- **Exposed secret**: a secret printed, logged or committed. → remove it and tell the user to rotate it.

**Let models judge** (`principle-let-models-judge`)
- **Rule doing a model's job**: a regex, word list or layout check for fuzzy input. → put it in the prompt or the model's answer.
- **Patch prompt**: a prompt line naming one case, town, file or fixture. → state the concept.
- **Verbatim check**: code requiring quoted text to match exactly. → check pointers and structure.

**FIRST tests** (`tdd`)
- **Slow test**: a unit test that sleeps, waits on a real clock or timeout, calls the network, a model or a GPU, touches a database or a bucket, starts a server, browser or container, or loads a large fixture. → inject the clock, fake the I/O or replay a recorded response, and shrink the input; a test that needs the real thing is a marked integration test, and model behaviour belongs in evals.
- **Order-dependent or flaky test**: state shared between tests, or a reliance on run order, `now()`, randomness or timing. → each test arranges its own state; inject the clock and the seed.
- **Test that can't fail**: tautological, asserts nothing, or mocks the thing under test. → rewrite against the public interface.

**Test what breaks** (`principle-test-what-breaks`)
- **Unnamed limit**: an external or resource cap (bytes, tokens, pixels, workers, TTL) as a bare literal, or met only when the call is refused. → a named constant, checked at the edge, with a boundary test.
- **Happy path only**: code that takes outside data or calls a service, tested on expected input only. → robustness cases, each at the outcome the spec states.
- **Per-item cost**: a remote call, file open or large allocation inside a loop over input items, with no test counting it. → batch it, and count the calls through a fake.

**Small verified steps** (`principle-take-small-verified-steps`)
- **Unproven claim**: a number or a "works" with no command and output behind it. → measure or drop.
- **Mixed commit**: a refactor and a behaviour change in one commit. → split.

**Other smells**
- **Feature Envy**: a method that reaches into another object's data more than its own. → move it onto the data it envies.
- **Message Chains**: long `a.b().c().d()` navigation the caller shouldn't depend on. → hide the walk behind one method.
- **Refused Bequest**: a subclass that ignores or overrides most of what it inherits. → drop the inheritance, use composition.
