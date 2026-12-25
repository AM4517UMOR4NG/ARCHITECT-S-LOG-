# Threat Model Canvas

Copy into your private scratch directory before starting [`2-hypothesis-and-review.md`](../02-workflow/2-hypothesis-and-review.md). Keep real target names and credentials out of git. Back to [`README.md`](../README.md).

## 1. System Summary
- **Alias / Lab:** `<program-alias-or-lab>`
- **Scope Ref:** `<policy link or local date frozen>`
- **Purpose:** `<1-2 sentences>`
- **Stack:** `<e.g., SPA + REST API + Postgres + S3 + OIDC>`

## 2. Actors & Privileges

| Actor | Auth | Scope | Highest Allowed Action |
| :--- | :--- | :--- | :--- |
| Unauthenticated | None | Public | `<e.g., login, public docs>` |
| Member (`tenant-a`) | `<cookie / JWT>` | `tenant-a` | `<e.g., edit own records>` |
| Admin (`tenant-a`) | `<cookie + MFA>` | `tenant-a` | `<e.g., manage org settings>` |
| Service / Webhook | `<HMAC / scoped key>` | `<narrow>` | `<e.g., post signed event>` |

## 3. Trust Boundaries
1. `<Client -> API gateway>`
2. `<API service -> queue / worker>`
3. `<External webhook -> state machine>`
4. `<Tenant A context -> shared DB / cache / bucket>`

## 4. Invariants (Must Never Fail)
1. `<e.g., Tenant A cannot read, poll, or export Tenant B records.>`
2. `<e.g., Only Org Admin can change roles or send privileged invites.>`
3. `<e.g., Removed members lose active sessions and API keys immediately.>`

## 5. Ranked Hypotheses

| ID | Feature / Boundary | Testable Hypothesis | Priority | Synthetic Test Plan | Status |
| :--- | :--- | :--- | :--- | :--- | :--- |
| `H-01` | `<Export job status>` | `<Does tenant-b get 403/404 for tenant-a jobId?>` | `P1` | `<Two synthetic orgs>` | `Open` |
| `H-02` | `<Org invite>` | `<Are expired or reused invites rejected?>` | `P2` | `<Single test invite>` | `Open` |
