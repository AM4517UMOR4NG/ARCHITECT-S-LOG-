# Legal Practice Labs & Primary Specs

Back to [`README.md`](../README.md).

Safe places to practice manual auditing and authoritative specs worth reading directly instead of relying on recycled blog posts.

## Practice Labs (Authorized Local / Sandbox Use)

- [PortSwigger Web Security Academy](https://portswigger.net/web-security): Free structured labs covering auth, access control, CSRF, SSRF, OAuth, and HTTP request handling.
- [OWASP Juice Shop](https://owasp.org/www-project-juice-shop/): Intentionally vulnerable web app you can run locally to practice code tracing and remediation.

## Security Standards & Taxonomies

- [OWASP ASVS](https://owasp.org/www-project-application-security-verification-standard/): Concrete verification checklist for web apps and APIs; useful for writing falsifiable invariants.
- [OWASP API Security Top 10](https://owasp.org/API-Security/): Common API failure patterns (object/function authZ, mass assignment, resource limits, SSRF).
- [CWE Top 25](https://cwe.mitre.org/top25/): Standard naming when classifying root causes in reports.

## Protocol Specs (Read the Real Rules)

- [RFC 9110 (HTTP Semantics)](https://www.rfc-editor.org/rfc/rfc9110): Ground truth for methods, status codes, headers, and caching.
- [RFC 8725 (JWT Best Current Practices)](https://www.rfc-editor.org/rfc/rfc8725): Algorithm allowlists, `iss`/`aud`/`exp` validation, and key handling.
- [RFC 9700 (OAuth 2.0 Security Best Current Practice)](https://www.rfc-editor.org/rfc/rfc9700): `redirect_uri` exact matching, PKCE, `state`, and token protection.

## Reading Disclosed Reports

- [HackerOne Hacktivity](https://hackerone.com/hacktivity/overview): Filter for disclosed reports to study how concise root-cause write-ups and remediation notes are structured.
