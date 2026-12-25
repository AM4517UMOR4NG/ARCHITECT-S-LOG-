# Pre-Audit & Review Checklist

Copy into your private scratch directory (outside git). Back to [`README.md`](../README.md).

## Pre-Engagement
- [ ] Written authorization / program policy saved locally with review date.
- [ ] In-scope targets and exclusions listed.
- [ ] Safe-harbor terms, rate limits, and prohibited classes noted.
- [ ] Separate synthetic test accounts created (`tenant-a`, `tenant-b`, distinct roles).
- [ ] Proxy include-list locked to authorized hosts; raw logs kept outside git.

## Auth & Access Control
- [ ] Object-level checks verified on read, write, delete, batch, and export endpoints.
- [ ] Role checks enforced server-side (deny by default).
- [ ] Multi-tenant queries scoped by verified session `tenant_id`, never client input.
- [ ] Cookies use `HttpOnly`, `Secure`, and appropriate `SameSite`.
- [ ] Logout, password change, and role removal invalidate active sessions and refresh tokens.
- [ ] OAuth/OIDC validates exact `redirect_uri`, `state`, PKCE, issuer, and audience.

## Data & State
- [ ] Server uses allowlist DTOs and ignores/rejects client-sent `role`, `tenantId`, `status`.
- [ ] Multi-step state changes validated atomically inside a DB transaction.
- [ ] Parameterized queries and context-aware output encoding used across sinks.
- [ ] Async jobs and webhooks re-verify signatures and tenant ownership.
- [ ] Uploads and exports check type, size, storage scoping, and short-lived download URLs.

## Transport & Config
- [ ] HTTPS + HSTS enforced.
- [ ] CSP, `frame-ancestors`, `X-Content-Type-Options`, and `Referrer-Policy` verified.
- [ ] CORS uses an explicit origin allowlist (no reflected origins with credentials).
- [ ] No hardcoded secrets, debug endpoints, or stray source maps exposed.
- [ ] Audit logs capture authZ denials without logging raw tokens or PII.

## Pre-Submission
- [ ] Re-verified cleanly on synthetic accounts with zero third-party impact.
- [ ] Root cause and architectural fix explained (not a single-route band-aid).
- [ ] Regression test outline attached.
- [ ] Sanitization gate in [`PLAYBOOK.md`](../PLAYBOOK.md) passed before any public copy.
