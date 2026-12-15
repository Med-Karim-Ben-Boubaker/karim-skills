# State and data

Patterns for principles 1–5 and 8. Code is TypeScript with React 19. Adapt names to the repo; keep the shape.

## Contents

1. Choosing the owner
2. Reading server data: loaders or a query cache
3. Writing: refresh every view
4. Late answers
5. Several tabs or users
6. Flows as unions
7. The API edge
8. Derived values

## 1. Choosing the owner

Ask in order; the first yes is the owner.

1. Did it come from the server? → the data layer.
2. Should a reload or a shared link keep it? → the URL.
3. Is it a draft the user is editing? → a form.
4. Does more than one component need it? → the nearest common parent (context or a small store only if passing it gets deep).
5. Otherwise → `useState` in the component that uses it.

Servers own their data; the client borrows it (TkDodo, *React Query as a State Manager*). Once server data moves into a cache, the client state left is "usually very tiny" (TanStack Query docs).

## 2. Reading server data

Pick the one the repo already uses. Both give one owner per piece of data.

**Route loaders** (React Router data routers). The route reads; components get the data from the route.

```tsx
// routes/ticket.tsx
export async function loader({ params, request }: LoaderFunctionArgs) {
  return { ticket: await ports.tickets.get(params.ticketId!, { signal: request.signal }) }
}

export default function TicketRoute() {
  const { ticket } = useLoaderData<typeof loader>()
  return <TicketView key={ticket.id} ticket={ticket} />
}
```

Loaders can't call hooks, so they get their dependencies from the route factory (`createRoutes(ports)`) or a module the configurator sets up. The router aborts `request.signal` when a new navigation interrupts this one, so a late answer for the previous route is dropped.

**A query cache** (TanStack Query). One file per call: a plain function, a `queryOptions` factory, a hook. This is bulletproof-react's layout (`src/features/discussions/api/get-discussions.ts`):

```ts
export const getDiscussions = (page = 1) =>
  api.get<{ data: Discussion[]; meta: Meta }>('/discussions', { params: { page } })

export const getDiscussionsQueryOptions = ({ page }: { page?: number } = {}) =>
  queryOptions({
    queryKey: page ? ['discussions', { page }] : ['discussions'],
    queryFn: () => getDiscussions(page),
  })

export const useDiscussions = ({ page }: { page?: number }) =>
  useQuery(getDiscussionsQueryOptions({ page }))
```

Keep keys in one factory per feature (TkDodo, *Effective React Query Keys*): `ticketKeys.all`, `ticketKeys.list(filters)`, `ticketKeys.detail(id)`, so one invalidation reaches every list.

**Never copy into local state:**

```tsx
// Wrong: a second owner, stale after the next write
const { ticket } = useLoaderData<typeof loader>()
const [assignee, setAssignee] = useState(ticket.assignee)

// Right: read the owner; keep only the draft, and only while editing
const { ticket } = useLoaderData<typeof loader>()
```

A form draft is the one deliberate copy (TkDodo, *React Query and Forms*): seed it once, reset it with `key`, and discard it after save.

## 3. Writing: refresh every view

After a write, every view of that data must show the new value: the detail page, the list row, the sidebar count. Refresh the owner, don't patch each view.

**With loaders:**

```tsx
function CloseTicketButton({ ticket }: { ticket: Ticket }) {
  const ports = usePorts()
  const revalidator = useRevalidator()
  const [state, setState] = useState<SaveState>({ status: 'idle' })

  async function handleClose() {
    if (state.status === 'saving') return              // serialize: one write at a time
    setState({ status: 'saving' })
    try {
      await ports.tickets.setStatus(ticket.id, 'closed')
      setState({ status: 'idle' })
    } catch (cause) {
      setState({ status: 'failed', cause: errorText(cause) })
    } finally {
      await revalidator.revalidate()                   // every loader on screen reloads
    }
  }
  return (
    <>
      <button onClick={handleClose} disabled={state.status === 'saving'}>Close ticket</button>
      {state.status === 'failed' && (
        <ErrorMessage message="Could not update the ticket." detail={state.cause} />
      )}
    </>
  )
}
```

Refreshing after a failure too makes the screen show what is actually saved. `useFetcher` with a route action does the same with less code when the repo uses actions.

**With a query cache** (bulletproof-react, `src/features/discussions/api/create-discussion.ts`):

```ts
export const useCreateDiscussion = () => {
  const queryClient = useQueryClient()
  return useMutation({
    mutationFn: createDiscussion,
    onSuccess: () => queryClient.invalidateQueries({ queryKey: getDiscussionsQueryOptions().queryKey }),
  })
}
```

Read `mutation.isPending` to disable the control. For an optimistic update, use `onMutate` to update the cache, return the previous value, and restore it in `onError`.

**Figures that depend on the write.** If a sidebar count and a list both derive from the same data, load that data once in a parent route (or one query) and derive both with the same function. Then one refresh updates both.

## 4. Late answers

Every async read keyed by something the user can change (an id, a search text, a filter) can come back out of order.

**Data layer does it for you:** a loader gets `request.signal`; a query keyed by `['search', text]` shows only the current key's data.

**Inside an effect** (when the repo has no data layer for this read), cancel the request and ignore stale results. Mount the component with `key={ticketId}` so each ticket starts from `loading`; the effect then never resets state synchronously:

```tsx
function useActivity(ticketId: string, attempt: number): Load<Activity[]> {
  const ports = usePorts()
  const [load, setLoad] = useState<Load<Activity[]>>({ status: 'loading' })
  useEffect(() => {
    const controller = new AbortController()
    ports.activity.list(ticketId, { signal: controller.signal })
      .then((data) => { if (!controller.signal.aborted) setLoad({ status: 'done', data }) })
      .catch((cause) => { if (!controller.signal.aborted) setLoad({ status: 'error', cause: errorText(cause) }) })
    return () => controller.abort()
  }, [ports, ticketId, attempt])
  return load
}
```

Bump `attempt` from the retry button to reload.

If the API can't take a signal, use a flag: `let ignore = false; … if (!ignore) setState(…); return () => { ignore = true }` (react.dev, *Synchronizing with Effects*).

**Streams** (chat, SSE): pass the signal, stop appending after abort, and give each request an id so chunks of an old request are dropped:

```ts
type TurnEvent =
  | { type: 'chunk'; requestId: number; text: string }
  | { type: 'stop' }
  | { type: 'fail'; cause: string }

type Turn =
  | { status: 'ready' }
  | { status: 'streaming'; requestId: number; text: string }
  | { status: 'stopped'; text: string }
  | { status: 'failed'; question: string; cause: string }

function reducer(turn: Turn, event: TurnEvent): Turn {
  switch (event.type) {
    case 'chunk':
      return turn.status === 'streaming' && turn.requestId === event.requestId
        ? { ...turn, text: turn.text + event.text }
        : turn                                          // a chunk from an old request: drop it
    // …
  }
}
```

## 5. Several tabs or users

Decide this once per app, before it shows up as a bug:

- **Same browser, several tabs:** post on a `BroadcastChannel` after a write; other tabs invalidate or revalidate on the message.
- **Several users or long-running work on the server:** server events (SSE, WebSocket) or polling while the screen is open. A running job started in another tab must show as running here too.
- **Conflicting writes:** the server rejects a stale write (version or ETag); the UI refreshes and says why.

## 6. Flows as unions

```ts
type Load<T> =
  | { status: 'loading' }
  | { status: 'error'; cause: string }
  | { status: 'done'; data: T }

function assertNever(x: never): never {
  throw new Error(`Unhandled state: ${JSON.stringify(x)}`)
}

function ActivityRegion({ load, onRetry }: { load: Load<Activity[]>; onRetry: () => void }) {
  switch (load.status) {
    case 'loading': return <Loading />
    case 'error':   return <ErrorMessage message="Could not load the activity." detail={load.cause} onRetry={onRetry} />
    case 'done':    return load.data.length === 0 ? <EmptyState>No activity yet.</EmptyState> : <ActivityList items={load.data} />
    default:        return assertNever(load)
  }
}
```

The `assertNever` default turns a new status into a type error at every switch that misses it. The type-aware lint rule `switch-exhaustiveness-check` does the same without the helper; `noImplicitReturns` in tsconfig catches a missing branch that would silently return `undefined`.

**Boolean soup to avoid:** `isLoading && !error && data.length === 0 && !isSending` decides what renders. Each flag combination is a state nobody designed (Kent C. Dodds, *Stop using isLoading booleans*).

**When to reach further** (Stately, *Choose XState*): plain state for a toggle or a field; a reducer over a union for one flow; a state-machine library for nested or parallel states, timeouts, cancel and retry policies, or several event sources. None of four production codebases studied uses XState; all use plain unions or a store.

## 7. The API edge

- Generate types from the schema: `openapi-typescript` + `openapi-fetch` (typed `data` and `error`), or GraphQL codegen. Regenerate in CI and fail on drift.
- A field typed as `object` or a free string id is a schema bug. Fix the schema to a discriminated union or an enum, then switch on the generated type.
- One adapter per backend translates generated types into domain types, field by field. Unknown variants become an explicit `unknown` case or an error, never a silent default.
- When the app has a fake or demo adapter beside the HTTP one, both run the same contract tests, including failures and the adapter set a production build actually wires. A fake that is more forgiving than the server hides bugs until production.
- Validate what crosses the edge at runtime when the source isn't trusted (zod or valibot), once, in the adapter.

## 8. Derived values

```ts
// domain/ticket-counts.ts: the only place these numbers are computed
export const needsWork = (t: Ticket) => t.status === 'open' || t.status === 'waiting'
export const countBy = (tickets: Ticket[]) => ({
  all: tickets.length,
  open: tickets.filter((t) => t.status === 'open').length,
  waiting: tickets.filter((t) => t.status === 'waiting').length,
  closed: tickets.filter((t) => t.status === 'closed').length,
  needsWork: tickets.filter(needsWork).length,
})
```

The sidebar, the filter buttons and the header all call `countBy`. Before writing a new figure, search for an existing one.
