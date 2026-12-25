# [REPORT-ID] <Vulnerability Class & Affected Capability>

> Canonical report template. Before placing a completed report in [`05-reports-and-notes/reports/`](../05-reports-and-notes/reports/README.md), complete every item in Section 5 (Pre-Publication Sanitization Gate) of [`PLAYBOOK.md`](../PLAYBOOK.md).

| Field | Value |
| :--- | :--- |
| Report ID | `ASL-YYYY-NNN` |
| Severity / CVSS | `<Low / Medium / High / Critical>` (`<score & vector>`) |
| CWE | `CWE-<number>: <Name>` |
| Status | `Disclosed (Patched)` / `Synthetic Lab Example` |
| Disclosure Date | `YYYY-MM-DD` (approval verified) |
| Component (Anonymized) | `<e.g., Multi-tenant Export Service>` |

## Summary
Short paragraph stating which security invariant failed, the bounded impact, and how the root cause was fixed. No restricted target names, no weaponized recipes.

## Environment & Preconditions
- **Endpoint (placeholder):** `https://api.example.test/v1/<resource>`
- **Account / Role:** `<Unauthenticated / Member (Org A) / Admin>`
- **Context:** `<Anonymized version or config flag>`
- **Auth Header (redacted):** `Authorization: Bearer <REDACTED_TOKEN>`

## Minimal Reproduction Steps
1. Create two isolated synthetic accounts (`tenant-a`, `tenant-b`).
2. Create a dummy resource under `tenant-a` and record its placeholder ID (`<RESOURCE_ID_A>`).
3. Request the anonymized endpoint as `tenant-b` under the condition under test.
4. Observe `HTTP <status>` demonstrating `<missing boundary check>`.

## Impact
State confidentiality, integrity, or availability impact bounded to realistic preconditions. Separate confirmed behavior from hypothetical worst-case impact.

## Root Cause
Describe the underlying design or code gap (e.g., missing `tenant_id` predicate in a shared repository helper, or check performed only in frontend code).

## Remediation & Regression Test
- **Primary fix:** `<Centralized server-side policy or DB-layer invariant>`
- **Defense in depth:** `<Secondary control: RLS, audit alert, short TTL>`
- **Regression test:** `<Automated test asserting unauthorized caller gets 403/404>`

## Timeline
- `YYYY-MM-DD`: Discovered in authorized environment / local lab.
- `YYYY-MM-DD`: Reported privately via official channel.
- `YYYY-MM-DD`: Triaged and confirmed.
- `YYYY-MM-DD`: Fix deployed and retest passed.
- `YYYY-MM-DD`: Sanitized public write-up approved.
