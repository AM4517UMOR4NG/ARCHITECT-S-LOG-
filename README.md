# ARCHITECT-S-LOG-

Bug bounty notes, defensive auditing workflows, checklists, and sanitized write-ups organized into plain, direct folders.

## Folder Structure

```text
ARCHITECT-S-LOG-/
├── README.md
├── PLAYBOOK.md
├── .gitignore
├── 01-start-here/
│   ├── rules-of-engagement.md
│   ├── mental-models.md
│   └── lab-setup.md
├── 02-workflow/
│   ├── 1-scope-and-mapping.md
│   ├── 2-hypothesis-and-review.md
│   ├── 3-verification.md
│   └── 4-root-cause-and-fix.md
├── 03-topics/
│   ├── web-and-api.md
│   ├── auth-and-identity.md
│   ├── cloud-and-infra.md
│   ├── mobile-and-client.md
│   └── source-code-audit.md
├── 04-checklists-and-templates/
│   ├── audit-checklist.md
│   ├── feature-triage-guide.md
│   ├── threat-model-template.md
│   └── report-template.md
└── 05-reports-and-notes/
    ├── lessons-learned.md
    └── reports/
        ├── README.md
        └── ASL-2026-000-lab-tenant-export-isolation.md
```

## Quick Links

- **Operating summary & redaction gate:** [`PLAYBOOK.md`](PLAYBOOK.md)
- **01 Start Here:** [`rules-of-engagement.md`](01-start-here/rules-of-engagement.md) | [`mental-models.md`](01-start-here/mental-models.md) | [`lab-setup.md`](01-start-here/lab-setup.md)
- **02 Workflow:** [`1-scope-and-mapping.md`](02-workflow/1-scope-and-mapping.md) | [`2-hypothesis-and-review.md`](02-workflow/2-hypothesis-and-review.md) | [`3-verification.md`](02-workflow/3-verification.md) | [`4-root-cause-and-fix.md`](02-workflow/4-root-cause-and-fix.md)
- **03 Topics:** [`web-and-api.md`](03-topics/web-and-api.md) | [`auth-and-identity.md`](03-topics/auth-and-identity.md) | [`cloud-and-infra.md`](03-topics/cloud-and-infra.md) | [`mobile-and-client.md`](03-topics/mobile-and-client.md) | [`source-code-audit.md`](03-topics/source-code-audit.md)
- **04 Checklists & Templates:** [`audit-checklist.md`](04-checklists-and-templates/audit-checklist.md) | [`feature-triage-guide.md`](04-checklists-and-templates/feature-triage-guide.md) | [`threat-model-template.md`](04-checklists-and-templates/threat-model-template.md) | [`report-template.md`](04-checklists-and-templates/report-template.md)
- **05 Reports & Notes:** [`lessons-learned.md`](05-reports-and-notes/lessons-learned.md) | [`reports/`](05-reports-and-notes/reports/README.md)

## Scope & Disclosure

Everything here is strictly for authorized testing, defensive engineering, and lab study. No live target hostnames, unpatched findings, credentials, personal data, or weaponized payloads belong in this repo. Public write-ups under [`05-reports-and-notes/reports/`](05-reports-and-notes/reports/README.md) must clear the sanitization gate in [`PLAYBOOK.md`](PLAYBOOK.md) first.
