# ARCHITECT-S-LOG-

Maintained by Alogo Situmorang. Working notes on web/API security, auth boundaries, cloud IAM, and source code review.

Use [`PLAYBOOK.md`](PLAYBOOK.md) as the 1-page quick reference, [`LOG.md`](LOG.md) for dated study and audit activity, and `01-start-here/` + `02-workflow/` for the full step-by-step guides.

## Folder Structure

```text
ARCHITECT-S-LOG-/
├── README.md
├── PLAYBOOK.md
├── LOG.md
├── SECURITY.md
├── LICENSE
├── .gitignore
├── .github/workflows/
│   └── repo-check.yml
├── scripts/
│   ├── README.md
│   ├── check_repo.py
│   ├── check_headers.py
│   └── decode_jwt.py
├── 01-start-here/
│   ├── rules-of-engagement.md
│   ├── mental-models.md
│   ├── lab-setup.md
│   └── resources.md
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

- **Quick reference & redaction gate:** [`PLAYBOOK.md`](PLAYBOOK.md) | **Activity log:** [`LOG.md`](LOG.md) | **Leak reporting:** [`SECURITY.md`](SECURITY.md)
- **01 Start Here:** [`rules-of-engagement.md`](01-start-here/rules-of-engagement.md) | [`mental-models.md`](01-start-here/mental-models.md) | [`lab-setup.md`](01-start-here/lab-setup.md) | [`resources.md`](01-start-here/resources.md)
- **02 Workflow:** [`1-scope-and-mapping.md`](02-workflow/1-scope-and-mapping.md) | [`2-hypothesis-and-review.md`](02-workflow/2-hypothesis-and-review.md) | [`3-verification.md`](02-workflow/3-verification.md) | [`4-root-cause-and-fix.md`](02-workflow/4-root-cause-and-fix.md)
- **03 Topics:** [`web-and-api.md`](03-topics/web-and-api.md) | [`auth-and-identity.md`](03-topics/auth-and-identity.md) | [`cloud-and-infra.md`](03-topics/cloud-and-infra.md) | [`mobile-and-client.md`](03-topics/mobile-and-client.md) | [`source-code-audit.md`](03-topics/source-code-audit.md)
- **04 Checklists & Templates:** [`audit-checklist.md`](04-checklists-and-templates/audit-checklist.md) | [`feature-triage-guide.md`](04-checklists-and-templates/feature-triage-guide.md) | [`threat-model-template.md`](04-checklists-and-templates/threat-model-template.md) | [`report-template.md`](04-checklists-and-templates/report-template.md)
- **05 Reports & Notes:** [`lessons-learned.md`](05-reports-and-notes/lessons-learned.md) | [`reports/`](05-reports-and-notes/reports/README.md)
- **Scripts:** [`scripts/README.md`](scripts/README.md) ([`check_repo.py`](scripts/check_repo.py), [`check_headers.py`](scripts/check_headers.py), [`decode_jwt.py`](scripts/decode_jwt.py))

## Scope & Disclosure

Everything here is strictly for authorized testing, defensive engineering, and lab study. No live target hostnames, unpatched findings, credentials, personal data, or weaponized payloads belong in this repo. Public write-ups under [`05-reports-and-notes/reports/`](05-reports-and-notes/reports/README.md) must clear the sanitization gate in [`PLAYBOOK.md`](PLAYBOOK.md) first, and `python3 scripts/check_repo.py` runs automatically on push and pull request.
