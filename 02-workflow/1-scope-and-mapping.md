# 01: Scope & Mapping

Back to [`README.md`](../README.md).

Map the authorized surface cleanly before forming any hypotheses.

## Asset Inventory

| Asset | Type | In Scope | Auth | Data Sensitivity |
| :--- | :--- | :--- | :--- | :--- |
| `app.example.test` | Web SPA | Yes | Session cookie / OIDC | Tenant workspace data |
| `api.example.test/v1` | REST / GraphQL | Yes | Bearer JWT | User and org records |
| `status.example.test` | Third-party SaaS | No | N/A | Excluded |

## Role Capability Matrix

List every role you can legally test using your own accounts:

| Role | Scope | Allowed | Forbidden |
| :--- | :--- | :--- | :--- |
| Unauthenticated | Public | Public docs, login, signup | Any tenant object or admin metadata |
| Member (`tenant-a`) | Org A | Own items per policy | Role changes, any `tenant-b` record |
| Admin (`tenant-a`) | Org A | Org A users and settings | Global admin, any `tenant-b` record |
| Integration / Webhook | Scoped token | Narrow callback/API scope | Interactive user or admin actions |

## Passive Mapping Steps

- [ ] Walk main product flows normally with your test accounts (skip aggressive scanning).
- [ ] List key entry points: routes, GraphQL fields, uploads, exports, webhooks, invites, OAuth callbacks.
- [ ] Note HTTP security headers and CORS behavior on authorized pages.
- [ ] Copy and fill [`threat-model-template.md`](../04-checklists-and-templates/threat-model-template.md) in your private scratch folder.

Next: [`2-hypothesis-and-review.md`](2-hypothesis-and-review.md)
