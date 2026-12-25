#!/usr/bin/env python3
"""Read-only HTTP security-header checker for authorized targets."""

from __future__ import annotations

import argparse
import sys
import urllib.error
import urllib.parse
import urllib.request

SECURITY_HEADERS = (
    "strict-transport-security",
    "content-security-policy",
    "x-content-type-options",
    "x-frame-options",
    "referrer-policy",
    "permissions-policy",
)


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(
        description="Inspect standard HTTP security headers with a single read-only request (authorized targets only)."
    )
    parser.add_argument("url", help="Target URL (http:// or https://)")
    parser.add_argument(
        "--method",
        choices=("GET", "HEAD"),
        default="GET",
        help="HTTP method to send (default: GET)",
    )
    parser.add_argument(
        "--timeout",
        type=float,
        default=10.0,
        help="Request timeout in seconds (default: 10)",
    )
    return parser.parse_args()


def print_report(final_url: str, status: int, headers: dict[str, str]) -> None:
    print(f"URL    : {final_url}")
    print(f"Status : {status}")
    print("\nSecurity Headers:")
    for name in SECURITY_HEADERS:
        val = headers.get(name)
        print(f"  {name}: {val if val else '(missing)'}")

    acao = headers.get("access-control-allow-origin", "")
    acac = headers.get("access-control-allow-credentials", "").lower()
    if acao:
        print("\nCORS:")
        print(f"  access-control-allow-origin: {acao}")
        if acac:
            print(f"  access-control-allow-credentials: {acac}")
        if acac == "true" and acao.strip() == "*":
            print("  WARNING: wildcard ACAO combined with ACAC=true")
        elif acac == "true" and acao.strip().startswith(("http://", "https://")):
            print("  NOTE: verify ACAO is strictly allowlisted and not reflecting arbitrary origins")


def main() -> int:
    args = parse_args()
    parsed = urllib.parse.urlparse(args.url)
    if parsed.scheme not in ("http", "https") or not parsed.netloc:
        print("Error: URL must include http:// or https:// and a valid host.", file=sys.stderr)
        return 2

    req = urllib.request.Request(
        args.url,
        method=args.method,
        headers={"User-Agent": "architects-log-header-check/1.0"},
    )

    try:
        with urllib.request.urlopen(req, timeout=args.timeout) as resp:
            headers = {k.lower(): v for k, v in resp.headers.items()}
            print_report(resp.geturl(), resp.status, headers)
            return 0
    except urllib.error.HTTPError as err:
        headers = {k.lower(): v for k, v in err.headers.items()}
        print_report(err.geturl() or args.url, err.code, headers)
        return 0
    except urllib.error.URLError as err:
        print(f"Request failed: {err.reason}", file=sys.stderr)
        return 1


if __name__ == "__main__":
    sys.exit(main())
