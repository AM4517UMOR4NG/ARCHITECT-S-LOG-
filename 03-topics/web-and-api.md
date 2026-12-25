# Web & API

Back to [`README.md`](../README.md).

## Defensive HTTP Header Baseline

Example response header baseline for a standard web app or JSON API (adjust CSP sources strictly to what the app needs):

```http
Strict-Transport-Security: max-age=31536000; includeSubDomains
Content-Security-Policy: default-src 'self'; frame-ancestors 'none'; object-src 'none'; base-uri 'self'
X-Content-Type-Options: nosniff
Referrer-Policy: strict-origin-when-cross-origin
Permissions-Policy: camera=(), microphone=(), geolocation=()
```

For CORS, prefer an explicit origin allowlist over reflection: never return `Access-Control-Allow-Origin: <attacker-origin>` together with `Access-Control-Allow-Credentials: true`.

## Object & Function Authorization Traps

- **Batch endpoints:** A single `POST /v1/items/bulk` handler often validates access for the caller's session but forgets to check ownership on every ID in the input array.
- **Exports & polling routes:** Async CSV/PDF export status endpoints (`GET /v1/exports/{jobId}`) frequently check only authentication, missing the `tenant_id` check applied on the main list endpoint.
- **GraphQL nested resolvers:** Top-level query checks can pass while a nested field (`organization -> auditLogs`) bypasses role filtering.
- **Alternate content types:** Endpoints that accept both JSON and `application/x-www-form-urlencoded` (or legacy API versions like `/v1/`) sometimes miss middleware attached only to newer paths.

## Input DTOs & State Rules

- Use explicit allowlist schemas (DTOs / Zod / Pydantic) rather than binding raw request JSON directly onto ORM models. Reject or ignore server-owned keys (`role`, `tenantId`, `isVerified`, `plan`, `status`).
- Validate workflow transitions atomically inside a DB transaction (e.g., `UPDATE orders SET status = 'paid' WHERE id = $1 AND status = 'pending'`) so concurrent requests cannot double-apply credits or skip checks.
- Cap pagination limits, GraphQL query depth/complexity, and export row counts server-side.
