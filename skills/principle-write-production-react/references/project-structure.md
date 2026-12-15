# Project structure

Principle 10. Layouts, import rules and baseline config from production React codebases (paths verified in shallow clones; see `reference-codebases.md`).

## A feature-based layout

bulletproof-react (`apps/react-vite/src/`):

```
src/
├── app/                 routes, router, providers (the only place that wires everything)
│   ├── routes/
│   ├── router.tsx
│   └── provider.tsx
├── features/
│   ├── discussions/
│   │   ├── api/          one file per call: function + queryOptions + hook
│   │   ├── components/
│   │   ├── hooks/
│   │   └── types/
│   └── comments/
├── components/           shared, feature-free UI (ui/ primitives, layouts, seo)
├── hooks/                shared hooks
├── lib/                  configured libraries: api-client, react-query, auth
├── testing/              test utils, MSW server, data generators
├── types/  utils/  config/
```

A ports-and-adapters variant, when the app must run against a fake and a real backend:

```
src/
├── app/ or routes/
├── features/<name>/{components,hooks,domain}
├── domain/               pure types and functions shared by features
├── ports/                interfaces the UI depends on, plus their contract tests
├── adapters/{http,fake}/ implementations; only the configurator imports them
├── components/ui/        primitives
└── configure.ts          picks adapters at startup
```

twenty (`packages/twenty-front/src/`) uses `modules/<kebab-name>/` with fixed leaf folders `hooks`, `utils`, `states`, `types`, `graphql`, checked by `folderStructure.json` and a custom lint rule.

## Import direction

Dependencies flow **shared → features → app**. A feature never imports another feature; when two need the same thing it moves to shared.

ESLint zones (bulletproof-react, `apps/react-vite/.eslintrc.cjs`):

```js
'import/no-restricted-paths': ['error', { zones: [
  { target: './src/features/comments', from: './src/features', except: ['./comments'] },
  { target: './src/features', from: './src/app' },
  { target: ['./src/components', './src/hooks', './src/lib', './src/types', './src/utils'],
    from: ['./src/features', './src/app'] },
]}],
'import/no-cycle': 'error',
```

oxlint, patterns instead of zones (twenty, `packages/twenty-front/.oxlintrc.json`, bans parent-relative imports; a ports app bans adapters outside the configurator):

```json
"no-restricted-imports": ["error", { "patterns": [
  { "group": ["../*"], "message": "Use the @/ alias." },
  { "group": ["**/adapters/**"], "message": "Receive ports through usePorts(); only configure.ts imports adapters." }
]}]
```

## Naming files

| Repo | Components | Other files | Enforced |
|---|---|---|---|
| bulletproof-react | `discussions-list.tsx` | `create-discussion.ts` | yes, kebab-case (`check-file`) |
| twenty | `SettingsRoutes.tsx` | `profilingSessionRunsState.ts` | folders only |
| tldraw | `CommentsOnCanvas.tsx` | `cachedFileVisit.ts` | no |

Pick one per repo and keep it. Colocate `x.test.tsx` beside `x.tsx`.

## Baseline config

All four codebases studied run `strict: true` and the react-hooks rules. A starting point:

**tsconfig:** `strict` (set it explicitly even where recent TypeScript defaults it on), `noImplicitReturns`, `noUnusedLocals`, `noUnusedParameters`, `noFallthroughCasesInSwitch`, `verbatimModuleSyntax`, a `@/*` path alias.

**Lint (oxlint or ESLint):**

| Rule | Why |
|---|---|
| `react-hooks/rules-of-hooks` (error) | hooks only at the top level of components and hooks |
| `react-hooks/exhaustive-deps` (warn or error) | effects see current values |
| `switch-exhaustiveness-check` (type-aware) | a new union member breaks every switch that misses it |
| `no-floating-promises`, `no-misused-promises` (type-aware) | async handler errors aren't lost |
| an import-direction rule | features stay independent |

Keep `considerDefaultExhaustiveForUnions` at its default (`false`) so a `default:` branch can't hide a missing case.

## Scripts

`dev`, `build` (`tsc -b && vite build`), `typecheck`, `lint`, `test` (vitest run), plus `test:e2e` (Playwright) when the app has flows worth driving in a browser. CI runs typecheck, lint, test and build on every push.
