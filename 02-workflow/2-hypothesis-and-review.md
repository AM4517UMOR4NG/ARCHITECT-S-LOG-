# 02: Hypothesis & Review

Back to [`README.md`](../README.md).

Write falsifiable questions instead of poking endpoints blindly.

## Weak vs. Strong Hypotheses

- **Weak:** "Check `/api/reports` for IDOR."
- **Strong:** "Invariant: only Org A members with `billing:read` can view Org A export jobs. Question: does a `viewer` in Org A or a member of Org B get `403/404` when polling an export job ID belonging to Org A?"

## Five-Step Trace (Route to Sink)

1. **Entry point:** HTTP route, GraphQL resolver, queue consumer, CLI flag, or webhook handler.
2. **Caller context:** Where identity is verified and where `user_id`, `tenant_id`, and role are attached.
3. **AuthZ gate:** Confirm the check runs server-side on *every* code path (detail, list, batch, export, retry, legacy v1).
4. **State & validation:** Confirm transitions, ownership links, schemas, and idempotency keys are enforced atomically.
5. **Sink / output:** DB write, HTML/PDF template, email, signed URL, cache key, audit log.

## Triage Priority

| Tier | Focus |
| :--- | :--- |
| P1 | Cross-tenant access, privilege escalation, auth/session bypass |
| P2 | State skips in business logic, unverified webhooks, insecure export access |
| P3 | Missing hardening headers, verbose errors, defense-in-depth gaps (when in scope) |

Feature-specific invariants live in [`feature-triage-guide.md`](../04-checklists-and-templates/feature-triage-guide.md).

Next: [`3-verification.md`](3-verification.md)
