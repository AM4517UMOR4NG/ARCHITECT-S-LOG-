# Playbook

Operating baseline for authorized bug bounty work, defensive auditing, and sanitized public notes.

## 1. Rules of Engagement

Check all five before inspecting any system (details in [`rules-of-engagement.md`](01-start-here/rules-of-engagement.md)):

- [ ] **Written authorization:** Active program policy, signed engagement scope, or personal lab ownership.
- [ ] **Explicit scope:** In-scope domains, API versions, repos, and package IDs documented; third-party SaaS excluded.
- [ ] **Safe harbor & limits:** Rate caps, identifying headers, prohibited test classes (DoS, phishing, social engineering, physical access), and disclosure rules reviewed.
- [ ] **Isolated accounts:** Dedicated test accounts and synthetic data only. Do not touch real customer records.
- [ ] **Stop at proof:** Confirm the missing control with the smallest reversible check, then stop.

## 2. Four-Phase Workflow

Full step-by-step guides live in `02-workflow/`:

| Phase | Guide | Output |
| :--- | :--- | :--- |
| 1. Scope & Mapping | [`1-scope-and-mapping.md`](02-workflow/1-scope-and-mapping.md) | Asset list, role matrix, threat-model template |
| 2. Hypothesis & Review | [`2-hypothesis-and-review.md`](02-workflow/2-hypothesis-and-review.md) | Ranked review queue |
| 3. Verification | [`3-verification.md`](02-workflow/3-verification.md) | Redacted request/response proof |
| 4. Root Cause & Fix | [`4-root-cause-and-fix.md`](02-workflow/4-root-cause-and-fix.md) | Fix proposal and regression test spec |

## 3. Defensive Audit Baseline

| Area | Check | Expected State |
| :--- | :--- | :--- |
| Access control | Object and function checks on read, write, batch, and export paths | Server derives identity and tenant from verified session; deny by default |
| Auth & sessions | Cookie flags, token expiry, refresh rotation, logout revocation | `HttpOnly`, `Secure`, `SameSite`; server-side revocation on logout and role change |
| Input & output | Server-side schema allowlists, parameterized queries, output encoding | Unknown and server-owned fields rejected; safe parsing and encoding |
| Transport & headers | HTTPS, HSTS, CSP, framing rules, `X-Content-Type-Options`, CORS | Strict HTTPS; explicit CORS allowlist (never reflect arbitrary origins with credentials) |
| Secrets & CI/CD | Repo history, client bundles, token scopes, pinned dependencies | Least-privilege CI tokens; no secrets in source or client artifacts |
| Logging | Auth events, authZ denials, admin mutations | Structured logs with correlation IDs; zero tokens, passwords, or raw PII |

## 4. Report Template

Keep one template as the source of truth: [`04-checklists-and-templates/report-template.md`](04-checklists-and-templates/report-template.md).
See [`ASL-2026-000-lab-tenant-export-isolation.md`](05-reports-and-notes/reports/ASL-2026-000-lab-tenant-export-isolation.md) for a completed synthetic lab example.

## 5. Pre-Publication Sanitization Gate

Before committing any write-up to a public branch:

- [ ] Fix is deployed and verified (or the note comes strictly from a local synthetic lab).
- [ ] Disclosure approval is confirmed where program rules require it.
- [ ] Real hostnames, IPs, org names, bucket names, and account IDs replaced with RFC 2606 placeholders (`example.test`, `api.example.test`, `192.0.2.x`).
- [ ] Tokens, cookies, API keys, CSRF values, emails, and user IDs replaced with `<REDACTED_*>`.
- [ ] Screenshots cropped (no tabs, bookmarks, or OS paths); HAR/EXIF metadata removed.
- [ ] No active exploit payloads or automated abuse scripts included.
- [ ] Run `python3 scripts/check_repo.py` locally (also runs in GitHub Actions on push/PR).
- [ ] `git diff --cached` and commit history checked before push.

## 6. Repository Layout

See [`README.md`](README.md) for the full file map:

- `LOG.md` : dated study and audit log
- `SECURITY.md` : leak reporting and redaction rules
- `LICENSE` : MIT license
- `scripts/` : local stdlib defensive utilities and repo validator
- `01-start-here/` : scope rules, mental models, lab setup, practice resources
- `02-workflow/` : four-step audit workflow
- `03-topics/` : stack-specific notes and code snippets
- `04-checklists-and-templates/` : checklists, feature triage guide, report and threat-model templates
- `05-reports-and-notes/` : sanitized post-fix reports and lessons learned
