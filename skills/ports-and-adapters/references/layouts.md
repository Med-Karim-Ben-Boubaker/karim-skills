# Code for each part

One small example carried through every part: a `CaseStore` driven port, one use case, two driving adapters, and the frontend side. Names are examples; use the domain's own words.

## Contents

- Backend (Python): driven port, fake, contract tests, real adapter, use case, HTTP driving adapter, MCP driving adapter, configurator
- Frontend (TypeScript, React): port, fake adapter, http adapter with generated types, contract tests, configurator

## Backend (Python)

### Driven port with its contract: `application/ports.py`

```python
from typing import Protocol

class NotFound(Exception): ...
class Conflict(Exception): ...

class CaseStore(Protocol):
    """Cases of the building office.

    get: the case with this id; raises NotFound when there is none.
    add: stores a new case; raises Conflict when its id is taken. Returns the stored case.
    all: every case, most recently changed first. Empty list when there are none.
    """
    def get(self, case_id: str) -> Case: ...
    def add(self, case: Case) -> Case: ...
    def all(self) -> list[Case]: ...
```

`Case` is a domain type from `domain/`, never an ORM row or a Pydantic request model.

### Fake adapter: `adapters/driven/fake/case_store.py`

```python
class FakeCaseStore:
    def __init__(self, cases: list[Case] = ()):
        self._cases = {c.id: c for c in cases}

    def get(self, case_id):
        if case_id not in self._cases:
            raise NotFound(case_id)
        return self._cases[case_id]

    def add(self, case):
        if case.id in self._cases:
            raise Conflict(case.id)
        self._cases[case.id] = case
        return case

    def all(self):
        return sorted(self._cases.values(), key=lambda c: c.changed_at, reverse=True)
```

### Contract tests: `tests/contracts/test_case_store.py`

One suite, parametrized over every adapter. The real adapter runs against a sandbox database, behind a marker so unit runs stay fast.

```python
import pytest

@pytest.fixture(params=["fake", pytest.param("postgres", marks=pytest.mark.integration)])
def store(request, sandbox_db):
    if request.param == "fake":
        return FakeCaseStore()
    return PostgresCaseStore(sandbox_db)

def test_get_unknown_raises_not_found(store):
    with pytest.raises(NotFound):
        store.get("missing")

def test_add_then_get_returns_the_case(store):
    case = a_case(id="c1")
    store.add(case)
    assert store.get("c1") == case

def test_add_twice_raises_conflict(store):
    store.add(a_case(id="c1"))
    with pytest.raises(Conflict):
        store.add(a_case(id="c1"))
```

### Real adapter: `adapters/driven/postgres/case_store.py`

It translates rows to domain types and database errors to port errors. Nothing else.

```python
class PostgresCaseStore:
    def __init__(self, engine):
        self._engine = engine

    def get(self, case_id):
        row = self._query_one(case_id)
        if row is None:
            raise NotFound(case_id)
        return _to_case(row)
    ...
```

### Use case (driving port): `application/use_cases/open_case.py`

```python
def open_case(store: CaseStore, draft: CaseDraft, now: datetime) -> Case:
    case = new_case(draft, now)        # pure core decides
    return store.add(case)
```

Ports and the clock arrive as arguments. Test it with `FakeCaseStore` and a fixed `now`.

### HTTP driving adapter: `adapters/driving/http/cases.py`

```python
from fastapi import APIRouter, Depends, HTTPException

def cases_router(deps: Deps) -> APIRouter:
    router = APIRouter(prefix="/api/cases")

    @router.post("", response_model=CaseOut)
    def create(body: CaseIn, user=Depends(deps.current_user)):
        try:
            case = open_case(deps.case_store, body.to_draft(), deps.clock())
        except Conflict as e:
            raise HTTPException(409, str(e))
        return CaseOut.from_case(case)

    return router
```

Parse, call one use case, map port errors to status codes, format. No rules here.

### MCP driving adapter: `adapters/driving/mcp/server.py`

```python
from mcp.server.fastmcp import FastMCP

def build_mcp(deps: Deps) -> FastMCP:
    mcp = FastMCP("cases")

    @mcp.tool()
    def open_case_tool(address: str) -> dict:
        """Open a new case for this address."""
        return to_json(open_case(deps.case_store, CaseDraft(address=address), deps.clock()))

    return mcp
```

The same use case as the HTTP route, so the two channels can't drift.

### Configurator: `main.py`

```python
def build_deps(settings: Settings) -> Deps:
    match settings.case_store:
        case "fake":
            store = FakeCaseStore()
        case "postgres":
            store = PostgresCaseStore(create_engine(settings.database_url))
    return Deps(case_store=store, clock=lambda: datetime.now(UTC), ...)

def create_app(settings: Settings) -> FastAPI:
    deps = build_deps(settings)
    app = FastAPI()
    app.include_router(cases_router(deps))
    return app
```

The only module that imports adapters. Settings come from the environment.

## Frontend (TypeScript, React)

### Port with its contract: `ports/cases.ts`

```ts
/** Cases of the building office. Throws NotFound for an unknown id, Conflict for a taken id. */
export interface Cases {
  /** Every case, most recently changed first. */
  all(): Promise<Case[]>
  /** One case; NotFound when there is none. */
  byId(id: string): Promise<Case>
  /** Opens a case; resolves to the case as stored. */
  open(draft: CaseDraft): Promise<Case>
}
```

The frontend port may be shaped by its screens; it need not mirror the backend's ports.

### Fake adapter: `adapters/fake/cases.ts`

```ts
export function fakeCases(seed: Case[]): Cases {
  const store = new Map(seed.map((c) => [c.id, c]))
  return {
    async all() { return [...store.values()].sort(byChangedDesc) },
    async byId(id) { const c = store.get(id); if (!c) throw new NotFound(id); return c },
    async open(draft) { const c = newCase(draft); store.set(c.id, c); return c },
  }
}
```

### http adapter with generated types: `adapters/http/cases.ts`

Generate the types from the backend's OpenAPI document, and commit the generated file so a change in the API breaks the frontend's typecheck:

```bash
npx openapi-typescript http://localhost:8000/openapi.json -o src/adapters/http/api.gen.ts
```

```ts
import createClient from 'openapi-fetch'
import type { paths } from './api.gen'

export function httpCases(baseUrl: string, token: () => string): Cases {
  const api = createClient<paths>({ baseUrl, headers: { Authorization: `Bearer ${token()}` } })
  return {
    async byId(id) {
      const { data, error, response } = await api.GET('/api/cases/{case_id}', { params: { path: { case_id: id } } })
      if (response.status === 404) throw new NotFound(id)
      if (error) throw new Unavailable(String(response.status))
      return toCase(data)
    },
    ...
  }
}
```

The adapter maps HTTP status codes back to the port's errors and payloads to domain types.

### Contract tests: `ports/cases.contract.ts`

```ts
export function casesContract(make: () => Cases) {
  it('byId throws NotFound for an unknown id', async () => {
    await expect(make().byId('missing')).rejects.toBeInstanceOf(NotFound)
  })
  it('open then byId returns the case', async () => {
    const cases = make()
    const c = await cases.open(aDraft())
    expect(await cases.byId(c.id)).toEqual(c)
  })
}

// adapters/fake/cases.test.ts
describe('fake Cases', () => casesContract(() => fakeCases([])))
```

Run the same suite against the `http` adapter in an integration run against a sandbox backend.

### Configurator: `main.tsx`

```tsx
const ports: Ports = import.meta.env.VITE_ADAPTERS === 'http'
  ? { cases: httpCases(import.meta.env.VITE_API_URL, getToken) }
  : { cases: fakeCases(seedCases) }

createRoot(root).render(
  <PortsContext.Provider value={ports}>
    <App />
  </PortsContext.Provider>,
)

// in a component
const { cases } = usePorts()
```

Components receive ports through context. They never import an adapter, so a test can render any screen with any adapter.
