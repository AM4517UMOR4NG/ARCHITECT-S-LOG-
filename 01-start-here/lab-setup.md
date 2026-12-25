# Lab Setup & Workspace Hygiene

Back to [`README.md`](../README.md).

## Isolation Basics

- **Local labs first:** Practice concepts on self-hosted open-source apps or local containers before looking at external programs.
- **One browser profile per role:** Keep `tenant-a-admin`, `tenant-a-member`, and `tenant-b-user` in separate profiles or containers so cookies and `localStorage` never mix.
- **Separate test identities:** Never reuse personal emails, passwords, recovery phones, or API keys on test accounts.

## Proxy & Capture Hygiene

- Set strict host include-lists in your intercepting proxy on day one so unrelated browser traffic never gets logged.
- Keep `.har`, `.pcap`, `.burp`, screenshots, and unredacted notes outside this git repo (`.gitignore` blocks common capture extensions as a backup).
- Delete temporary request logs and synthetic test artifacts once a report closes and retest passes.

## Note Hygiene

Draft private notes as if someone might glance at your screen:

- Swap real tokens and IDs for labels like `<ORG_A_TOKEN>`, `<JOB_ID_A>`, and `api.example.test` early.
- Keep private research notes separate from public write-ups:

```text
~/security-scratch/            # Outside git
└── <program-alias>/
    ├── scope.md               # Copy of policy and date reviewed
    ├── threat-model.md        # From 04-checklists-and-templates/threat-model-template.md
    ├── evidence/              # Temporary minimal proofs (wipe after closeout)
    └── draft-report.md        # Unredacted working draft
```
