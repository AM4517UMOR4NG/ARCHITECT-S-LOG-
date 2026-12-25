# 03: Minimal Verification

Back to [`README.md`](../README.md).

Prove whether the control holds using the smallest check on your own synthetic data.

## Stop-on-Proof Rule

- Test only between self-owned test accounts (`tenant-a`, `tenant-b`) with dummy records and synthetic strings.
- The moment a response confirms the broken invariant (for example, `tenant-b` receives `200 OK` with your synthetic `tenant-a` marker), stop.
- Do not enumerate more IDs, download real records, add persistence, or chain destructive actions.

## Evidence to Save

| Item | Keep | Leave Out |
| :--- | :--- | :--- |
| Request / response | Method, anonymized path, status, relevant headers | Live cookies, tokens, unrelated PII |
| Account labels | Synthetic roles (`Org A Admin`, `Org B Member`) | Personal emails, third-party IDs |
| Time & version | UTC timestamp, visible app version or region | Local OS paths, browser tabs/bookmarks |
| Expected vs. actual | One-line gap against the documented invariant | Speculative worst-case scenarios |

## Sanity Checks Before Reporting

- Was the object intentionally shared or public by default?
- Did a stale browser cookie or shared tab mix your two test sessions?
- Does the behavior repeat cleanly in a fresh isolated session?

Next: [`4-root-cause-and-fix.md`](4-root-cause-and-fix.md)
