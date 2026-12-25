# Mobile & Client

Back to [`README.md`](../README.md).

Rule of thumb: anything shipped to a phone, desktop app, or browser bundle is public to the user. Client checks improve UX; security boundaries live on the server.

## Android & iOS Focus Areas

- **Exported components (Android):** Check `AndroidManifest.xml` for `android:exported="true"` activities, services, broadcast receivers, or content providers that lack permission guards or strict intent validation.
- **Deep links & Universal Links:** Validate scheme, exact host, and path before routing. Do not let an external link silently trigger state-changing actions or forward session tokens to an untrusted URL.
- **WebView configuration:** Avoid exposing JavaScript bridges to untrusted origins. Restrict navigation to explicit HTTPS host allowlists and disable unnecessary file/content access settings.
- **Local storage:** Store session and refresh tokens in Keychain (iOS) or EncryptedSharedPreferences / Keystore (Android), not plaintext prefs, logs, or unprotected app backups.
- **Transport & debug leftovers:** Confirm HTTPS is enforced (`android:usesCleartextTraffic="false"`, App Transport Security enabled) and staging flags or verbose token logging are stripped from release builds.

## Backend API Parity

Mobile clients stay installed on old versions for months. When auditing mobile-facing APIs, check whether deprecated routes (`/api/v1/mobile/...`) still accept requests while skipping newer server controls:

- MFA or step-up authentication requirements.
- Tenant or object-level ownership checks.
- Rate limits and password-reset token rules.
