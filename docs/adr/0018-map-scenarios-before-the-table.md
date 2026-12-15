---
status: accepted
---

# Scenarios are mapped by their own skill, from measurements and the domain owner, before the table is written

ADR 0013 put a scenarios table in every feature's brief and rejected a separate scenarios skill. The table's format worked, but its rows stayed thin. In the session logs up to 2026-12-15, at least 71 of 4,941 unique user messages asked an agent to think through scenarios, edge cases or failure modes, and 90 of the 118 keyword matches came in December. The 581 rows in the 51 tables written since ADR 0013 were 49% happy, 30% edge, 12% failure and 10% resilience. On 7 of the 49 tables the user corrected the agent by hand: 3 domain or scope rules (legal cases, requests to decline), 1 persona, 1 UI state and 2 asking for more scenarios in general.

A blind backtest ran on design documents written before 11 escaped defects: 7 from lexi-municipal-etl, plus 4 from stellplatz-agent that the draft never saw. It compared the existing method (`SCENARIOS.md`, the spec's Limits and Failure Modes, the fault checklist) with a draft scenarios skill, one Opus run per arm. The existing method named 5.5 of the 11 defects and the draft 7, inside the noise of single runs. Both missed the same four, for reasons no wording fixes:

- An A0 page's full-size bitmaps ran the OCR service out of memory, and a 5-minute stale window was shorter than the planning phase it guarded. Neither arm rendered the largest real page or timed the step. One even claimed the lease was safe.
- A Satzung (statute) that is not a Bebauungsplan stopped the workflow. Only the domain owner could say which kinds should stop it.
- An anyio cancel scope crashed the stream. Only running code shows that.

The tables also ran to 20–76 rows per feature, more than a person approves with care.

**Decision.** A new skill, `map-scenarios`, maps what a unit must survive before code, at any layer from a function to a product journey. It does two things the method lacked:

- It **measures the envelope**: the worst real sample through every component, the callee's caps included, and every fixed number cited by `file:line` against the step it guards.
- It runs **Example Mapping** with the user over a decision table of the real category values and the personas.

Rows only running code can show go to `break-change` as named attacks. The rows for one ticket are cut to about fifteen; the rest of the envelope goes into the spec as numbers. `SCENARIOS.md` keeps the table's format, levels, size and approval, and takes its rows from the map. `consult` takes its behaviour rounds from it. `write-spec` fills Limits and Failure Modes from its envelope. `implement` maps a missing table with it. `principle-test-what-breaks` points to it as the step that finds the limits. The description budget stays at 1,800 words: eight other descriptions were shortened to make room.

**Considered options.**

- *Gherkin `.feature` files and Cucumber automation.* Not adopted: the declarative Given / When / Then rows already exist, and each row's test follows `tdd`.
- *A larger fault checklist.* Not adopted: the existing one scored the same as the draft's fault lists.
- *Ranking by FMEA's risk priority number.* Not adopted: the AIAG & VDA handbook replaces it with action priority, so rows are ranked by blast radius, then measured likelihood.
- *One scenarios skill per layer.* Not adopted: the method is the same at every layer, and only the inventory's weight shifts.

**Revisit when:** a defect escapes from a feature whose map measured its envelope (log each escaped defect with the design doc written before it, so the backtest can be rerun on fresh cases); or maps keep exceeding fifteen rows per ticket; or the user still adds domain rows at approval after a map's Example Mapping round.
