# Invariant Triage Decision Trees

Quick mapping from an observed feature to the security invariant worth checking. Back to [`README.md`](../README.md).

```mermaid
flowchart TD
    S["Observe Authorized Feature"] --> Q{"Boundary Crossed?"}
    Q -->|"Tenant or Role ID"| T1["Multi-Tenant Endpoint"]
    Q -->|"Queue / Callback"| T2["Async & Webhook Flow"]
    Q -->|"Upload / Export"| T3["File & Export Pipeline"]
    Q -->|"Token / Invite / Reset"| T4["Auth, Invite & Reset"]
    T1 --> V["Hypothesis -> Synthetic Check -> Root Cause"]
    T2 --> V
    T3 --> V
    T4 --> V
```

## Multi-Tenant Endpoints

| Observation | Invariant | Safe Check (Self-Owned Accounts) |
| :--- | :--- | :--- |
| URL or body carries resource ID / UUID / slug | Verified caller tenant owns the object | Request `tenant-a` synthetic ID with `tenant-b` session; expect `403`/`404` |
| Endpoint accepts an array of IDs | Every item in the batch is authorized individually | Send one `tenant-a` ID and one `tenant-b` ID from `tenant-b`; verify strict rejection |
| UI has a workspace/org switcher | Switching context clears auth scope and caches | Verify stale responses and old tokens cannot access the previous org after role removal |

## Async & Webhook Flows

| Observation | Invariant | Safe Check (Self-Owned Accounts) |
| :--- | :--- | :--- |
| Inbound webhook mutates state | Signature, timestamp, and replay window checked | Confirm in local/test harness that unsigned or stale payloads fail closed |
| Background job polled by `jobId` | Status endpoint checks tenant ownership | Poll `tenant-a` synthetic `jobId` from `tenant-b`; expect `403`/`404` |
| Feature fetches user-supplied URL | Scheme allowlist and private-IP egress blocks enforced | Review documented egress rules or local sandbox validation behavior |

## File & Export Pipelines

| Observation | Invariant | Safe Check (Self-Owned Accounts) |
| :--- | :--- | :--- |
| File upload accepted | Type, size, bucket prefix, and safe headers enforced | Upload benign test file; check `Content-Disposition` and `X-Content-Type-Options` |
| Export returns signed download URL | URL is short-lived, read-only, scoped to one object | Confirm quick expiry and minimal object scope |
| PDF/CSV export renders user fields | Dynamic strings escaped and scoped to caller tenant | Use benign marker strings in synthetic records; check escaping and scoping |

## Auth, Invite & Reset

| Observation | Invariant | Safe Check (Self-Owned Accounts) |
| :--- | :--- | :--- |
| Org invite grants membership | Bound to verified email/domain, role cap, single use | Verify test invite expiry, reuse rejection, and role ceiling |
| Password reset / magic link | High entropy, short TTL, single use, kills old sessions | Confirm token cannot be reused and prior test session stops working after reset |
| OAuth / SSO callback | Exact `redirect_uri`, `state`/PKCE, tenant-bound issuer | Confirm `state` and PKCE parameters in your own login flow |
