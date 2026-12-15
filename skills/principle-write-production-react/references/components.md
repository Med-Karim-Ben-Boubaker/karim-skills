# Components

Patterns for principles 1, 6, 7 and 9.

## Contents

1. What a component is
2. Composition over props
3. Hooks hold the logic
4. Identity, keys and resets
5. Regions: four states and their boundaries
6. Lazy loading
7. Memoization and the Compiler
8. Accessibility comes from the primitive

## 1. What a component is

A function from props and state to JSX, pure during render (react.dev, *Keeping Components Pure*). It owns the state only it needs and receives the rest.

Split a component when:

- it does two jobs (fetching and laying out, or two unrelated panels);
- part of it has its own state or lifecycle (a region that loads on its own);
- a block repeats with small differences;
- it passes props through to children it doesn't use.

Don't split for line count alone. Medians in production codebases: 53 lines (bulletproof-react), 64 (twenty), 72 (tldraw), 89 (excalidraw).

## 2. Composition over props

A component that grows a prop per use case becomes a switchboard. Pass children instead.

```tsx
// Switchboard: every new panel adds a prop and a branch
<PageStack showVersions showCitations citedLaw={law} versionsPinned onCloseCitations={…} />

// Composition: the page decides what goes in; the layout only lays out
<PageStack>
  <LawPane law={law} />
  {selection.kind === 'citation' && <CitationsPane law={selection.law} />}
  {selection.kind === 'versions' && <VersionsPane law={law} />}
</PageStack>
```

When a parent must coordinate several children (which pane is open, which is pinned), model that coordination as one value, a union like `selection` above, owned by the parent or the URL. Don't add another boolean per pane.

**Compound components** share state through context for widgets with parts (`<Tabs><Tabs.List/><Tabs.Panel/></Tabs>`). **Headless primitives** (Radix, React Aria, shadcn/ui) give behaviour and ARIA; you own the markup and style.

## 3. Hooks hold the logic

- A custom hook is the unit of logic reuse: `useTicketSearch(text)` returns a union; the component renders it.
- Name it `useX` only if it calls hooks. A pure function stays a function and gets unit tests.
- A hook returns domain values, not setters for its internals.

## 4. Identity, keys and resets

React keeps state for a component at the same position in the tree with the same key (react.dev, *Preserving and Resetting State*).

```tsx
// The draft, conversation and error belong to one ticket: a new ticket gets a fresh panel
<AssistantPanel key={ticket.id} ticketId={ticket.id} />
```

- Use the entity id as the key. Never the array index for a list that can reorder, filter or insert.
- Match and look things up by id. Display names repeat ("Sam Lee" twice in the same team).
- Never declare a component inside another component's body: it becomes a new type on every render and loses its state.
- Resetting state in an effect when a prop changes (`useEffect(() => setDraft(''), [ticketId])`) renders once with stale state first. Use `key`.

## 5. Regions: four states and their boundaries

A **region** is part of a page that loads or fails on its own: a list, a side panel, a widget, a count in the sidebar.

Each region renders:

| State | What the user sees |
|---|---|
| Loading | The repo's loading indicator (`role="status"`), sized like the loaded view |
| Empty | A sentence saying there is nothing yet, and what to do |
| Error | The message, its cause, and a retry that reloads this region's owner |
| Loaded | The content |

**Boundaries per region.** bulletproof-react wraps the comments region of a discussion so comments fail alone (`src/app/routes/app/discussions/discussion.tsx`):

```tsx
<ContentLayout title={discussion.title}>
  <DiscussionView discussionId={discussionId} />
  <ErrorBoundary fallback={<div>Failed to load comments. Try to refresh the page.</div>}>
    <Comments discussionId={discussionId} />
  </ErrorBoundary>
</ContentLayout>
```

Give each boundary `resetKeys={[entityId]}` (react-error-boundary) so moving to another entity clears the error. Don't wrap every component: one root boundary, one per route, one per independent region.

**Don't block the page on a secondary region.** A route loader can return the main data awaited and a secondary promise not awaited; the region renders it with `use()` or `<Await>` inside its own Suspense and error boundary. A failure in the secondary data then stays in its region.

## 6. Lazy loading

- **Routes:** bulletproof-react's router lazy-loads every route (`src/app/router.tsx`: `lazy: () => import('./routes/landing')`); tldraw does the same (`apps/dotcom/client/src/routes.tsx`).
- **Heavy libraries** load where they are used:

```tsx
const WeeklyChart = lazy(() => import('./weekly-chart'))   // recharts lives only in this chunk

<Suspense fallback={<Loading label="Loading chart" />}>
  <WeeklyChart weeks={weeks} />
</Suspense>
```

excalidraw loads Firebase and the socket client on first use (`excalidraw-app/data/firebase.ts`, `excalidraw-app/collab/Collab.tsx`); twenty lazy-loads its code editor (`src/modules/workflow/.../WorkflowActionCode.tsx`).

- Libraries worth splitting: charts, maps (maplibre), PDF (pdfjs), rich-text and code editors, markdown and syntax highlighters (mermaid, katex, shiki).
- Check the result: after `vite build`, the main chunk should hold only what the first screen needs. Handle `vite:preloadError` (reload once) so a deploy doesn't strand open tabs on missing chunks.

## 7. Memoization and the Compiler

- With the React Compiler enabled, write plain code: don't add `useMemo`, `useCallback` or `memo` by default, and keep the ones that exist.
- Without it, memoize only what the Profiler shows is slow, or a value an effect depends on.

## 8. Accessibility comes from the primitive

- Use a real `<button>`, `<label>` and `<select>`, or a headless primitive that provides roles, focus and keyboard handling.
- Fix shared styling (focus ring, table header, dark-mode variant) in the `ui/*` primitive once, not at call sites.
- Label lists and regions (`aria-label`) so both users and tests can find them by role and name.
