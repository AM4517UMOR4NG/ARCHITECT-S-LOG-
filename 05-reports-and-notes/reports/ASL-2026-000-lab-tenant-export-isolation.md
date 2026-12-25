# [ASL-2026-000] Cross-Tenant Export Job Status Read (Synthetic Lab Example)

> **Synthetic Lab Example:** This entry models a fictional local lab service (`api.example.test`) to show the expected format, depth, and redaction bar for future reports. It does not describe any real company or live target.

| Field | Value |
| :--- | :--- |
| Report ID | `ASL-2026-000` |
| Severity / CVSS | High (`7.5` example, `CVSS:3.1/AV:N/AC:L/PR:L/UI:N/S:U/C:H/I:N/A:N`) |
| CWE | `CWE-639: Authorization Bypass Through User-Controlled Key` |
| Status | Synthetic Lab Example |
| Disclosure Date | `2026-12-25` |
| Component (Anonymized) | Async CSV Export Status Service |

## Summary
An authenticated polling endpoint returned export job metadata (including file name, row count, and status) by looking up `jobId` directly without scoping the query to the caller's verified `tenantId`. Any authenticated test user in another tenant who supplied a job identifier could read metadata belonging to the originating tenant. The fix moves tenant scoping directly into the repository lookup helper.

## Environment & Preconditions
- **Endpoint (placeholder):** `GET https://api.example.test/v1/exports/{jobId}`
- **Account / Role:** Standard member in `tenant-b` polling a synthetic job created by `tenant-a`
- **Context:** Local Node.js + Prisma lab app (fictional)
- **Auth Header (redacted):** `Authorization: Bearer <REDACTED_TENANT_B_TOKEN>`

## Minimal Reproduction Steps
1. Create two isolated synthetic organizations in the local lab: `tenant-a` and `tenant-b`.
2. As `tenant-a`, trigger a synthetic CSV export containing dummy rows (`marker-tenant-a`) and note the returned ID (`<JOB_ID_A>`).
3. As `tenant-b`, send `GET https://api.example.test/v1/exports/<JOB_ID_A>` with `<REDACTED_TENANT_B_TOKEN>`.
4. Observe `HTTP 200 OK` returning `tenant-a`'s synthetic job status metadata instead of `404 Not Found`.

## Impact
Confirmed in the lab environment: cross-tenant disclosure of export job metadata (`status`, `fileName`, `createdBy`, `rowCount`). If the same pattern extended to download URL issuance, full exported records would be exposed.

## Root Cause
The controller verified that the caller was authenticated, then delegated to a shared helper querying strictly by primary key:

```ts
// Before: checks only jobId, ignores caller tenant
export async function findExportJob(db: Db, jobId: string) {
  return db.exportJob.findUnique({ where: { id: jobId } });
}
```

## Remediation & Regression Test
Require `tenantId` from the verified session context inside the repository helper so every caller inherits the boundary:

```ts
// After: enforces tenant isolation inside the data layer
export async function findExportJob(db: Db, tenantId: string, jobId: string) {
  return db.exportJob.findFirst({ where: { id: jobId, tenantId } });
}
```

- **Defense in depth:** Return `404 Not Found` (avoiding object existence oracle) and emit a structured `export_authz_denied` audit log entry.
- **Regression test:** Integration test asserts that `GET /v1/exports/<JOB_ID_A>` called with a `tenant-b` token returns `404` and contains zero fields from `tenant-a`.

## Timeline
- `2026-12-25`: Modeled and fixed in local synthetic lab environment.
- `2026-12-25`: Published as reference example for [`05-reports-and-notes/reports/`](README.md).
