# Security & Redaction Policy

This repository contains documentation, checklists, study notes, and small defensive helper scripts only.

## What Does Not Belong Here

- Live target hostnames, unpatched vulnerability details, or active program data.
- Credentials, API keys, JWTs, session cookies, private keys, or personal data.
- Uncropped screenshots, HAR captures, or weaponized exploit code.

## Reporting an Accidental Leak or Issue

If you spot an unredacted secret, hostname, personal identifier, or bug in any script under `scripts/`:

1. **Do not paste the sensitive value in a public issue or PR.**
2. Use GitHub's **Security -> Report a vulnerability** option (Private Vulnerability Reporting) if enabled on this repository.
3. Otherwise, open a minimal GitHub issue naming only the file path and line range (for example, `report leak in <file> lines <start>-<end>`) with zero copied content so it can be rotated and scrubbed promptly.

## Helper Scripts Scope

Scripts in [`scripts/`](scripts/README.md) are meant for authorized targets, personal repositories, and local labs only.
