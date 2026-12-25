# Auth & Identity

Back to [`README.md`](../README.md).

## JWT Verification Checklist

Verify every claim on the server against a strict allowlist (never trust client-decoded headers or payloads):

| Claim / Header | Expected Check | Common Mistake |
| :--- | :--- | :--- |
| `alg` | Fixed allowlist in verifier (e.g., `RS256` or `EdDSA`) | Reading `alg` from the token header dynamically |
| `iss` | Exact match to expected issuer URL | Checking substring or skipping issuer check |
| `aud` | Matches this specific service audience | Accepting tokens issued for another microservice |
| `exp` / `nbf` | Strictly enforced with small clock skew (<= 60s) | Ignoring expiry on internal routes |
| `kid` | Resolved from an allowlisted JWKS cache | Treating `kid` as a file path or arbitrary URL |

## OAuth 2.0 & OIDC Checks

- **`redirect_uri`:** Require exact string match against pre-registered URIs (avoid wildcard prefixes or open path segments).
- **`state`:** Cryptographically random, bound to the initiating user session, verified and consumed once on callback.
- **PKCE (`S256`):** Enabled for public and confidential clients alike to bind the authorization code to the initiating client.
- **Account linking:** Do not merge an external SSO/OAuth identity into an existing local account unless email ownership is explicitly verified by the IdP for the authorized tenant domain.

## Session Lifecycle & Revocation Triggers

Confirm active sessions, refresh tokens, and WebSocket auth states are invalidated when any of these happen:

1. Explicit logout.
2. Password change or MFA reset.
3. Org role downgrade or member removal from a tenant.
4. Compromised API key rotation.

For cookies, expect `HttpOnly`, `Secure`, and `SameSite=Lax` (or `Strict` where compatible). When a user switches organizations in a multi-tenant UI, verify server-side that cached API responses and client state cannot bleed across workspaces.
