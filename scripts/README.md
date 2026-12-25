# Defensive Helper Scripts

Small Python 3 utilities using only the standard library (no third-party installs). Back to [`README.md`](../README.md).

Use network scripts strictly against your own services, local labs, or explicitly authorized targets.

| Script | Purpose | Network Access |
| :--- | :--- | :--- |
| [`check_repo.py`](check_repo.py) | Checks all Markdown files for broken relative links, secret patterns, non-placeholder emails, and RFC 1918 private IPs | None (local only) |
| [`check_headers.py`](check_headers.py) | Sends one read-only HTTP request to inspect standard security headers and risky CORS combinations | Single request to target URL |
| [`decode_jwt.py`](decode_jwt.py) | Decodes JWT header/payload offline, formats timestamps in UTC, and flags basic claim issues (`alg: none`, missing/expired `exp`, missing `iss`/`aud`) | None (local only) |

## Usage

```bash
# Validate Markdown links and redaction hygiene across this repo
python3 scripts/check_repo.py

# Inspect HTTP security headers on an authorized URL
python3 scripts/check_headers.py https://example.com

# Inspect a JWT offline via argument or stdin
python3 scripts/decode_jwt.py "<jwt-token>"
printf '%s\n' "<jwt-token>" | python3 scripts/decode_jwt.py
```

Note: `decode_jwt.py` does **not** verify cryptographic signatures; it is strictly for inspecting decoded claims locally.
