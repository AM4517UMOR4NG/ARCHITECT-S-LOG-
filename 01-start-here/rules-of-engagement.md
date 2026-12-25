# Rules of Engagement

Back to [`README.md`](../README.md).

## Scope Matrix

Record these fields before sending requests or cloning private assets:

| Field | Verify | If Unclear |
| :--- | :--- | :--- |
| In-scope assets | Exact domains, wildcards, API versions, repos, mobile app IDs | Treat as out of scope until confirmed |
| Out-of-scope assets | Third-party SaaS, marketing sites, acquired legacy apps, staging | Keep out of proxy logs and notes |
| Safe harbor | Protection clauses, required identifying headers, legal notes | Skip programs without clear authorization |
| Prohibited testing | DoS, load tests, phishing, social engineering, physical access | Hard stop |
| Rate limits | Max req/s, scan rules, required test-account naming | Stay low; favor manual inspection |
| Disclosure policy | Private-only vs. coordinated public disclosure timeline | Default to private only |

## Picking Worthwhile Targets

Good targets for focused manual research usually have:

- Public API docs, clear role models, and transparent out-of-scope lists.
- Recent triage activity with fair severity grading.
- Multi-tenant state, permission hierarchies, webhooks, or export pipelines (where logic bugs outlive automated scanners).
- Source code you can read directly when open source or authorized.

## Hard Stop Triggers

Stop immediately and reassess if:

1. A response contains data belonging to a real third-party user. Do not read further, save copies, or enumerate more IDs; follow the program's incident note policy if required.
2. A check triggers errors, outages, emails to other users, or irreversible state changes.
3. A redirect lands on a third-party vendor outside scope.
4. You are unsure whether the next step is allowed. Ask first.
