---
status: accepted
---

# `consult` replaces `grill`, and `plan-large-work` drops the wayfinder vocabulary

`grill` (forked from upstream `grilling`) asked too many detail questions: its finish line was "every branch of the design tree visited", it treated limits and failure modes as their own branches, and `plan-large-work` paired it with `model-domain`'s edge-case invention. It also never stated its own understanding back, so "shared understanding" had no artifact the user could check. `plan-large-work` still carried upstream's `wayfinder` labels and "Wayfinding operations" sections, and its tracker docs described a stale map layout.

**Decision.** `grill` is renamed `consult` and rewritten. The user is treated as the manager who owns outcome, scope and words; the agent as the staff engineer who owns the mechanics. A question reaches the user only if it passes one of three tests (outcome, one-way door, meaning), and covers goal, scope, behaviour as rules confirmed through concrete examples, the few end-to-end journeys, terms, and structure (components, interfaces, stored data, how parts communicate). Function-level detail is decided and listed under "Decided without asking". The session ends with a written **contract** the user confirms before anything is built, because users who have just answered good questions check less (see `docs/research/2026-12-15-questions-for-human-agent-alignment.md`). `plan-large-work`'s ticket types become `research`, `prototype`, `consultation` and `task`, its labels `plan:map` and `plan:<type>`; its reference moves to `MAP.md`, and research tickets record findings on the ticket instead of pushing a never-merged branch.

**Evidence** (`docs/research/2026-12-15-consult-and-plan-large-work-evals.md`, six cases, one run each against the old versions; 38 of 39 assertions for the new skills, 25 of 39 for the old). The clear behavioural gap is the contract: asked to wrap up, the old `grill` opened another round instead of playing one back (1 of 9 against 9 of 9). On the first round and on a request whose outcomes were already settled, both versions asked outcome-level questions and decided the mechanics, so the evals do not yet show the old skill asking more detail. Part of the `plan-large-work` gap is by definition: the old vocabulary assertions, and a fixture that uses the new ticket type.

**Considered options:** keep `grill` beside a new `consult`: two interview skills would split the triggers and the callers. Add a "shared understanding" principle: the description budget had 94 words left, and the contract belongs to the one skill that produces it.

**Revisit when:** users still answer detail questions in consultations, or confirm contracts that later turn out to miss a decision they cared about.
