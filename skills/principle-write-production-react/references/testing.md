# Testing React features

Principle 11. How production codebases test, and what to test for each feature.

## The layers

| Layer | Tool | Tests | Speed |
|---|---|---|---|
| Pure functions | Vitest | derivations, mappers, parsers, reducers | ms |
| Components and routes | Vitest + Testing Library + jsdom, against a fake backend | user flows and their failure cases | 10–500 ms |
| Contracts | Vitest | each port's behaviour, run against every adapter | ms–s |
| Browser | Playwright | flows that need real layout, focus, navigation; geometry checks | s |
| Visual | screenshots per primitive and variant, light and dark | style regressions | s |

bulletproof-react uses Vitest + Testing Library + MSW + Playwright; twenty uses Jest + Testing Library + MSW + Storybook; excalidraw Vitest + Testing Library.

## Query like a user

Find elements by role and accessible name, then by label or visible text (Testing Library, *Guiding Principles*). A test that needs a test id is often pointing at an element a screen reader can't name either.

```tsx
const select = await screen.findByRole('combobox', { name: 'Assignee' })
await user.selectOptions(select, 'Ana Ruiz (ana@example.com)')
expect(await screen.findByRole('link', { name: /Assigned to me \(3\)/ })).toBeInTheDocument()
```

bulletproof-react renders the whole app around a route (`src/testing/test-utils.tsx`: `renderApp`) so a test sees the sidebar and the page together.

## A fake backend you can control

The fake decides when each answer arrives and whether it fails. MSW at the network level (bulletproof-react: `src/testing/mocks/handlers/*.ts`, with `server.listen({ onUnhandledRequest: 'error' })`), or an in-memory implementation of each port.

Useful controls:

```ts
backend.control.delay('tickets.search', 50)            // slow one call
backend.control.failNext('tickets.assign', new Error('Network down'))
const gate = backend.control.hold('activity.list')     // answer later, in any order
await gate.release('t2'); await gate.release('t1')   // resolves after the answer is delivered
```

## What to test for each feature

Write the user flow, then the cases that break real apps:

| Case | Test |
|---|---|
| Fast switching | open item A, then B before A answers; release A last; only B shows |
| Write, then every view | after saving, the detail, the list row and the count all show the new value |
| Double submit | click twice fast; one request, one result |
| Failure | the stated message shows, with a retry that works; nothing pretends to have saved |
| Empty | no items shows the empty message, not a blank area |
| Loading | a status shows while waiting |
| Entity change | state from item A (draft, error, conversation) is gone on item B |
| Identity | two records with the same display name stay apart |
| Unknown data | an unknown variant from the API takes the defined path, not a crash or a silent default |

```tsx
test('a late answer for the previous ticket never shows', async () => {
  const gate = backend.control.hold('activity.list')
  renderApp('/tickets/t1')
  await user.click(await screen.findByRole('link', { name: '#2 Printer offline' }))
  await gate.release('t2')
  const list = await screen.findByRole('list', { name: 'Activity' })
  await within(list).findByText(/Printer offline/)       // t2's data is on screen
  await gate.release('t1')                               // the old answer arrives last
  await act(async () => {})                              // let it settle before asserting
  expect(within(list).queryByText(/Billing question/)).not.toBeInTheDocument()
})
```

Check the test can fail: remove the guard (the `key`, the abort, the refresh) once and see it go red.

## Pure functions and reducers

```ts
test.each([
  [[], { all: 0, needsWork: 0 }],
  [[open, waiting, closed], { all: 3, needsWork: 2 }],
])('countBy %#', (tickets, expected) => {
  expect(countBy(tickets)).toMatchObject(expected)
})
```

Test reducers as tables of `(state, event) → state`, including events that must be ignored (a chunk from an old request, a stop after the answer finished).

## Contract tests

A port's contract is a function that takes an adapter factory and runs the same tests on each:

```ts
export function ticketsContract(make: () => Promise<TicketsPort>) {
  test('assign then get returns the new assignee', async () => { … })
  test('assign to an unknown agent fails', async () => { … })
}
// adapters/fake/tickets.test.ts  → ticketsContract(() => fakeTickets())
// adapters/http/tickets.test.ts  → ticketsContract(() => httpTickets(testServerUrl))
```

Run it against the HTTP adapter in CI too, including failure paths. Before encoding an expectation, check it matches what the user should see: a contract can encode the bug.

## Layout, motion and style

jsdom has no layout, so these need a browser:

- **Geometry** (Playwright): put the page in the state where the rule applies (popover open, narrow window, after a jump) and assert boxes: inside the viewport, no horizontal overflow, heading at the top.
- **Motion:** test CSS rules that can be checked statically (one `view-transition-name` per layer), and record a short video for anything else (`prove-change`).
- **Primitives:** screenshot every `ui/*` primitive and variant, in light and dark.
