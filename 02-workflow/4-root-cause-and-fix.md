# 04: Root Cause & Remediation

Back to [`README.md`](../README.md).

Good reports point to the underlying bug class so engineers fix the pattern once instead of patching one route at a time.

## Symptom vs. Root Cause

| Symptom | Root Cause |
| :--- | :--- |
| `/v1/exports/{id}` returns another test tenant's job metadata | Shared repository helper queries by `id` without `tenant_id` |
| Removed user still reads cached dashboard JSON | Cache key omits tenant/permission version; tokens stay active |
| Onboarding step 3 runs before email verification | Transition checked only in frontend routing, not server-side |

## Fix Patterns That Hold Up

- **Enforce centrally:** Push authorization and tenant scoping into the service/data layer (or DB row-level security) instead of repeating ad hoc checks per controller.
- **Deny by default:** Reject missing roles, unknown enums, and unmapped routes explicitly.
- **Server-owned state:** Take caller ID, tenant ID, price, and role from verified server state, never from request fields.
- **Pair with observability:** Emit structured audit logs on authZ denials and unexpected transitions.

## Regression Test Spec

Include a minimal test outline inside the report:

```text
Given:  tenant-a and tenant-b with synthetic records
When:   tenant-b requests tenant-a's resource via <route / method / job>
Then:   server returns 403 or 404, leaks no metadata, and logs an authZ denial
```

## Closeout

1. Draft the report using [`report-template.md`](../04-checklists-and-templates/report-template.md).
2. After the patch ships, re-run the same minimal check to confirm it fails closed.
3. Publish under [`05-reports-and-notes/reports/`](../05-reports-and-notes/reports/README.md) only after clearing the sanitization gate in [`PLAYBOOK.md`](../PLAYBOOK.md).
