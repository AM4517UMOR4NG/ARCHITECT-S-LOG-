#!/usr/bin/env python3
"""Offline JWT header and payload inspector (does not verify signatures)."""

from __future__ import annotations

import base64
import datetime as dt
import json
import sys


def b64url_decode(segment: str) -> bytes:
    padding = "=" * (-len(segment) % 4)
    return base64.urlsafe_b64decode(segment + padding)


def format_ts(value: object) -> str | None:
    if isinstance(value, (int, float)) and not isinstance(value, bool):
        return dt.datetime.fromtimestamp(value, tz=dt.timezone.utc).isoformat()
    return None


def main() -> int:
    if len(sys.argv) > 2 or (len(sys.argv) == 2 and sys.argv[1] in ("-h", "--help")):
        print("Usage: python3 scripts/decode_jwt.py <jwt-token>  (or pipe via stdin)")
        print("Decodes header/payload offline without verifying the signature.")
        return 0

    token = sys.argv[1].strip() if len(sys.argv) == 2 else sys.stdin.read().strip()
    if token.lower().startswith("bearer "):
        token = token[7:].strip()

    parts = token.split(".")
    if len(parts) != 3:
        print(f"Error: expected 3 dot-separated JWT segments, got {len(parts)}.", file=sys.stderr)
        return 2

    try:
        header = json.loads(b64url_decode(parts[0]).decode("utf-8"))
        payload = json.loads(b64url_decode(parts[1]).decode("utf-8"))
    except (ValueError, UnicodeDecodeError) as err:
        print(f"Error: failed to decode JWT JSON: {err}", file=sys.stderr)
        return 2

    print("Header:")
    print(json.dumps(header, indent=2, sort_keys=True))

    print("\nPayload:")
    print(json.dumps(payload, indent=2, sort_keys=True))

    print("\nTimestamps (UTC):")
    found_ts = False
    for claim in ("iat", "nbf", "exp"):
        if claim in payload:
            formatted = format_ts(payload[claim])
            print(f"  {claim}: {formatted if formatted else payload[claim]}")
            found_ts = True
    if not found_ts:
        print("  (none present)")

    notes: list[str] = []
    alg = str(header.get("alg", "")).lower()
    if not alg:
        notes.append("Header missing 'alg' claim.")
    elif alg == "none":
        notes.append("Algorithm is 'none' (verify server rejects unsigned tokens).")

    now = dt.datetime.now(tz=dt.timezone.utc).timestamp()
    if "exp" not in payload:
        notes.append("Payload missing 'exp' (no expiration claim).")
    elif isinstance(payload["exp"], (int, float)) and not isinstance(payload["exp"], bool):
        if payload["exp"] <= now:
            notes.append("Token appears expired based on 'exp'.")

    if "iss" not in payload:
        notes.append("Payload missing 'iss' (issuer).")
    if "aud" not in payload:
        notes.append("Payload missing 'aud' (audience).")

    print("\nDefensive Notes (signature NOT verified):")
    if notes:
        for note in notes:
            print(f"  - {note}")
    else:
        print("  - Standard claims (alg, exp, iss, aud) are present and unexpired.")

    return 0


if __name__ == "__main__":
    sys.exit(main())
