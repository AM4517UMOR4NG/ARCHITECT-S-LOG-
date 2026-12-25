# Source Code Audit

Back to [`README.md`](../README.md).

## First 15 Minutes in an Unfamiliar Repo

1. **Manifests & lockfiles** (`package.json`, `go.mod`, `pyproject.toml`, `Cargo.toml`): framework, versions, auth libraries.
2. **Entry points:** HTTP routers, GraphQL schema/resolvers, queue consumers, webhook handlers.
3. **Auth middleware:** where session/JWT context is attached and which routes opt out.
4. **Data layer:** ORM wrappers, raw SQL helpers, tenant filter hooks.
5. **Runtime defaults:** CORS, cookie options, debug flags, startup env validation.

## Quick Read-Only Orientation Commands

Run locally inside an authorized repository clone using `rg` (ripgrep):

```bash
# Find auth exemptions, public decorators, or middleware skips
rg -n "(skipAuth|allowAnonymous|publicRoute|csrf.*false|ignorePath)" src/

# Locate raw SQL or dynamic query construction
rg -n "(queryRaw|executeRaw|dangerouslySetInnerHTML|raw\()" src/

# Find outbound HTTP calls worth checking for URL/egress guards
rg -n "(fetch\(|axios\.|http\.Get\(|requests\.get\()" src/
```

## Example: Missing Tenant Predicate

Buggy helper (checks only record ID after assuming the router checked ownership):

```ts
export async function getExportJob(db: Db, jobId: string) {
  return db.exportJob.findUnique({
    where: { id: jobId },
  });
}
```

Fixed helper (requires verified `tenantId` from session context inside the data layer):

```ts
export async function getExportJob(db: Db, tenantId: string, jobId: string) {
  return db.exportJob.findFirst({
    where: { id: jobId, tenantId },
  });
}
```

Enforcing `tenantId` in the repository method closes the bug class for every caller (detail route, retry handler, webhook poller, admin helper), instead of patching one controller at a time.
