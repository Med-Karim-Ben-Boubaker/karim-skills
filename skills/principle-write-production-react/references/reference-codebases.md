# Reference codebases

Four open-source React apps built with Vite (no Next.js), read file by file. Copy their patterns, not their outliers. Paths are relative to each repo root.

| Repo | App folder | Stack | Best example of |
|---|---|---|---|
| [bulletproof-react](https://github.com/alan2207/bulletproof-react) | `apps/react-vite` | React 18, TanStack Query, Zustand, zod, Vitest, MSW, Playwright | the whole architecture: feature folders, API layer, boundaries, tests |
| [twenty](https://github.com/twentyhq/twenty) | `packages/twenty-front` | React 19, Apollo, Jotai, oxlint, Jest, Storybook, MSW | a large app (3,670 components) kept in shape by lint-enforced structure |
| [tldraw](https://github.com/tldraw/tldraw) | `apps/dotcom/client` | React 19, Rocicorp Zero (sync), oxlint type-aware, Vitest, Playwright | status unions, route-level lazy loading and boundaries |
| [excalidraw](https://github.com/excalidraw/excalidraw) | `excalidraw-app`, `packages/excalidraw` | React 19, Jotai, Vitest | lazy-loading heavy dependencies on first use |

## What to copy

**Data layer, one file per call** — bulletproof-react `src/features/discussions/api/get-discussions.ts`, `create-discussion.ts`: plain function + `queryOptions` + hook; the mutation invalidates the list key on success; input validated with a zod schema.

**One configured client** — bulletproof-react `src/lib/api-client.ts` (one axios instance, response interceptor, 401 handling) and `src/lib/react-query.ts` (shared query defaults).

**Region boundary** — bulletproof-react `src/app/routes/app/discussions/discussion.tsx`: comments wrapped in their own `ErrorBoundary` so the discussion still renders when comments fail. Root boundary and Suspense in `src/app/provider.tsx`.

**Route-level lazy loading** — bulletproof-react `src/app/router.tsx` (`lazy: () => import('./routes/…')` for every route); tldraw `apps/dotcom/client/src/routes.tsx`.

**Heavy dependencies on first use** — excalidraw `excalidraw-app/data/firebase.ts` (Firebase SDK behind a dynamic import), `excalidraw-app/share/QRCode.tsx`; twenty `src/modules/workflow/workflow-steps/workflow-actions/code-action/components/WorkflowActionCode.tsx` (code editor via `lazy()`) and `src/utils/lazyWithPreload.tsx`.

**Status unions** — tldraw `apps/dotcom/client/src/pages/dev-reset-local-state.tsx` (`{ status: 'running' } | { status: 'complete' } | { status: 'error' }`), `src/tla/utils/cachedFileVisit.ts`.

**Import direction enforced** — bulletproof-react `apps/react-vite/.eslintrc.cjs` (`import/no-restricted-paths` zones, `import/no-cycle`, kebab-case file names); twenty `packages/twenty-front/.oxlintrc.json` (no parent-relative imports, wrapped libraries) and `folderStructure.json`; excalidraw `.eslintrc.json` (no direct `jotai` import: use the app's wrapper).

**Client state behind a wrapper** — excalidraw `excalidraw-app/app-jotai.ts`, twenty `src/ui/utilities/state/jotai/utils/createAtomState`. The rest of the app imports the wrapper, so the library can change in one place.

**Tests** — bulletproof-react `src/testing/` (`test-utils.tsx` with `renderApp`, `mocks/handlers/*.ts` MSW handlers over an `@mswjs/data` fake DB, `setup-tests.ts` with `onUnhandledRequest: 'error'`) and `src/app/routes/app/discussions/__tests__/discussions.test.tsx` (create, render and delete through the UI by role).

## What they agree on

| Practice | Repos |
|---|---|
| `strict: true` | 4 of 4 |
| react-hooks lint rules | 4 of 4 |
| some import-direction rule | 4 of 4 (zones, patterns, or custom rules) |
| route- or component-level lazy loading | 4 of 4 |
| root plus per-route or per-region error boundaries | 3 of 4 |
| Testing Library | 3 of 4 |
| Playwright e2e | 3 of 4 |

## Where they differ, and what that means

- **Server state:** TanStack Query, Apollo, a sync engine, and none. There is no single right library; there is always exactly one owner per piece of data.
- **Client state:** Zustand, Jotai, a class controller. All keep it small and behind one entry point.
- **State machines:** none of the four uses XState. Plain unions and reducers cover their flows.
- **File naming:** kebab-case (bulletproof-react), PascalCase components (twenty, tldraw). Consistency matters, not the choice.

## Outliers not to copy

- excalidraw's editor core is one class component, `packages/excalidraw/components/App.tsx`, 11,419 lines: a canvas engine, not a pattern for app screens.
- twenty's route table `src/modules/app/components/SettingsRoutes.tsx` is 1,426 lines: configuration, not a component to imitate.
- twenty calls Apollo hooks directly in many components instead of a feature API layer; it works because the hooks are generated and typed.
