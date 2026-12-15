# Failure catalog

The bug classes behind 73 fixed bugs in two agent-built React apps (a case-work tool with a streaming assistant, and a statute reader), grouped by the principle that prevents them. Use it when reviewing React code: each row is a shape to look for.

## Server data and the API edge (principles 3 and 8)

| Shape | What the user saw | Prevented by |
|---|---|---|
| A fake or demo adapter behaves differently from the real API (saves failed turns, sorts differently, wires ports production doesn't) | works in demo, breaks deployed | contract tests run against every adapter and the production wiring |
| A response field typed as a bare `object` or a free string id, read by guesswork in the client | wrong step state, wrong label, a question pointing at a guessed id | fix the schema to a union or enum; parse in the adapter |
| Mapping with a fallback (`a ?? b.otherId`) | the wrong record updated | map every field by name; a missing field is an error |
| A hand-rolled cache (module-level `Map`) | an edited record still showed its old related data | the data layer, with invalidation |
| A list kept in component state after a write | counts and rows stale until reload | refresh the owner after every write |

## Concurrency (principle 3)

| Shape | What the user saw | Prevented by |
|---|---|---|
| A long-running job in one tab, the same record open in another | the other tab didn't know it was running; a stop in one tab looked like a failure in the other | decide cross-tab sync (BroadcastChannel, server events, polling) up front |
| A fixed-interval poll and a global revalidate as the sync mechanism | status in the rail lagged or flickered | one owner per data, refreshed on events |
| Fast repeated confirms on the same item | a stale lock; two writes interleaved | serialize writes per resource; disable while saving |
| A late answer for the previous selection | the old item's data on the new item | key requests by entity; abort or ignore stale answers |

## Derived values (principle 1)

| Shape | What the user saw | Prevented by |
|---|---|---|
| The same count or total computed in the rail, the header, the chat and the form | "3 questions" in one place, "4" in another; a "don't know" answer counted twice | one tested function per figure |
| The same quote matcher or number parser written twice | a match in one view, a miss in another | one parser in the domain layer |

## Flows and errors (principle 5)

| Shape | What the user saw | Prevented by |
|---|---|---|
| What renders chosen by `turns.length === 0 && !sending` and similar flag chains | the welcome screen over a running turn; a turn that ended without a reply showed nothing | a union for the flow, rendered by exhaustive switch |
| Two URL params owning one exclusive choice | two panels open that must not be | one value for one choice |
| One generic error message per source | "Something went wrong" for a refusal, a timeout and a validation error alike | errors as a union with a cause, shown beside the message |
| A retry that always reloads the whole page | retry did nothing for the failing panel | retry reloads that region's owner |

## Identity (principle 6)

| Shape | What the user saw | Prevented by |
|---|---|---|
| A new session reused the previous session's component state | the old thread inside a new session | `key={session.id}` |
| A route showed a plan's id instead of its name, or matched by name | ids on screen; the wrong plan when two shared a name | identify by id, display by name |
| Several live findings for one key | duplicate cards | one item per id |

## Components and layout (principles 7 and 11)

| Shape | What the user saw | Prevented by |
|---|---|---|
| A route file that grew from ~200 to ~630 lines, each fix passing one more prop or adding one more layout branch | panes overlapping or vanishing at some widths and states | composition, and one typed model of which panes are open |
| Shared styling patched at call sites | a table header or focus ring styled differently per screen | fix it in the `ui/*` primitive |
| A light-only app with no explicit dark variant | outline buttons grey under OS dark mode | check every primitive in light and dark |
| Popovers, jumps and narrow columns never checked in a browser | a popup above the window; long words overflowing; a jump landing mid-section | geometry checks at the state and viewport |
| Motion rules sharing a transition name | a menu see-through during reflow; old and new page shown at once | static checks on motion CSS, video proof |
