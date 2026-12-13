# Scenarios

A **scenario** is one behaviour the ticket makes true, written as a declarative Given / When / Then in the user's words: the final picture, with no commands, UI steps or test code. The `## Brief` of a `ready` feature carries its scenarios in one table. The user approves that table before building, so it is where they steer the work: it is the fence `implement` builds inside.

```
| Scenario                                                                           | Kind       | Level       |
|------------------------------------------------------------------------------------|------------|-------------|
| Given a 3-row file, when I import it, then 3 rows are stored                       | happy      | unit        |
| Given a file of 50,001 rows, when I import it, then it is refused, naming its      | edge       | unit        |
|   row count and the cap of 50,000                                                  |            |             |
| Given a row with no customer id, when I import the file, then that row is          | failure    | unit        |
|   quarantined with its reason and the rest are stored                              |            |             |
| Given the store refuses halfway, when the import runs, then no partial rows remain | resilience | unit        |
| Given a real Postgres, when I import the 3-row file, then the 3 rows can be read   | happy      | integration |
```

## Pick the rows

Walk the four kinds in this order, and stop adding rows to a kind when the next one would repeat an earlier row's reason for passing.

1. **Happy**: the flow the ticket exists for, once per meaningfully different input (split the input with **equivalence partitioning**: one row per class). Add the **repeat flow** (the same request again) or the **multi-user flow** (two at once) when the change can meet them.
2. **Failure**: each kind of bad input the change can receive, with the outcome the spec states for it: refused, scaled, quarantined or degraded. The outcome names what the user is told and how they put it right.
3. **Edge**: each limit at its boundary (just inside, at, just over), each state the behaviour depends on (**state transition**), and the combinations that decide the outcome (**decision table**; **pairwise** when they explode).
4. **Resilience**: each dependency the change calls, at each fault it can really produce (it refuses, hangs, answers garbage, slows down), and the rerun after a stop halfway.

Failure, edge and resilience rows come from the spec's **Limits and Failure Modes** and from the signals in `principle-test-what-breaks` (**What the change earns**). A change that shows no signal has happy rows only, and that is a complete table. An outcome the spec does not state is a question for the user, never a row you invent.

## Pick the level

Each row is tested once, at the smallest size of `tdd`'s **test pyramid** that reaches the behaviour: unit when a fake at the system's edge can show it, integration when only the real database, file system or local server can, e2e for the one flow that proves the wiring. Naming the level here, before building, is what stops the same check being written at every size (the **cupcake**).

An e2e row's test is written and run once with its ticket, then runs with the e2e checks before the merge into the default branch.

A row whose level is e2e, or that a person will want to see, also becomes an acceptance criterion of the `## Brief`, so `prove-change` shows it by running the software.

## Keep it small

- One ticket, one behaviour: write rows for this ticket's slice, not for the feature around it. A wide scope gives many shallow rows that repeat each other.
- A row earns its place when it would fail for a reason no other row fails for.
- A bug has one scenario: the check its `## Diagnosis` names, which goes red without the fix. A chore, or any ticket that changes no behaviour (a prefactor, a migration batch), has no table: the existing tests are its check.

## Approval

Show the table to the user with the brief, and ask once what is missing: an agent's table is a starting point, and the rows a person adds are usually about data, caching and how systems meet. A split shows every ticket's table in its one breakdown ([SPLIT.md](SPLIT.md), step 3). After approval, only the user adds a row.
