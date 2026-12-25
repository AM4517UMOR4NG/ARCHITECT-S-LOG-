# Mental Models

Back to [`README.md`](../README.md).

These five models cover most real-world authorization and architecture bugs without relying on payload lists.

## 1. Trust Boundaries

A trust boundary sits anywhere data moves from lower trust to higher trust: browser to API gateway, user request to internal worker, tenant A context to shared cache, external webhook to billing state.

Ask: *Where is the check enforced, and is there any alternate path that reaches the layer behind it?*

## 2. AuthN vs. AuthZ vs. Tenant Isolation

Do not blur these three:

- **AuthN (Authentication):** Who made the request? (session, JWT, mTLS, API key)
- **AuthZ (Authorization):** Can this caller run *this* action on *this* object?
- **Tenant Isolation:** Can Org A ever read, infer, export, or modify Org B's data through shared tables, caches, search indexes, or async jobs?

## 3. State Machines

Multi-step flows (signup -> verify -> onboard, draft -> review -> approve, pending -> paid -> shipped) break when transitions are enforced only in the UI or checked non-atomically.

Ask: *Can a step be skipped, repeated, run out of order, or raced under two concurrent requests?*

## 4. Layer & Parser Differentials

Bugs hide where two layers interpret the same input differently:

- Reverse proxy vs. app router (trailing slashes, URL decoding, duplicate headers).
- Auth middleware vs. handler (content-type switching, duplicate JSON keys).
- Client validation vs. backend ORM/DB (extra fields, type coercion, string truncation).

## 5. Invariants

An invariant is a rule that must always hold true:

- *"A member cannot promote their own role or issue an admin invite."*
- *"Every query for a tenant-scoped entity filters by the verified session `tenant_id`."*
- *"An export job created in Org A can only be polled or downloaded by authorized members of Org A before expiry."*

Write down the invariant first. Verification is just checking whether the code enforces it everywhere.
