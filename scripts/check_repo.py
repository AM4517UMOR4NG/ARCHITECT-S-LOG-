#!/usr/bin/env python3
"""Validate Markdown relative links and basic sanitization hygiene."""

from __future__ import annotations

import ipaddress
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent

LINK_RE = re.compile(r"\[[^\]]+\]\(([^)]+)\)")
FENCE_RE = re.compile(r"```[\s\S]*?```")
EMAIL_RE = re.compile(r"\b[A-Za-z0-9._%+-]+@([A-Za-z0-9.-]+\.[A-Za-z]{2,})\b")
IPV4_RE = re.compile(r"\b(?:\d{1,3}\.){3}\d{1,3}\b")

SECRET_PATTERNS = [
    ("AWS access key", re.compile(r"\bAKIA[0-9A-Z]{16}\b")),
    ("GitHub token", re.compile(r"\b(?:ghp|gho|ghu|ghs|ghr)_[A-Za-z0-9]{20,}\b")),
    ("GitHub fine-grained token", re.compile(r"\bgithub_pat_[A-Za-z0-9_]{20,}\b")),
    ("Slack token", re.compile(r"\bxox[baprs]-[A-Za-z0-9-]{10,}\b")),
    ("PEM private key", re.compile(r"-----BEGIN [A-Z ]*PRIVATE KEY-----")),
    (
        "Raw JWT",
        re.compile(r"\beyJ[A-Za-z0-9_-]{8,}\.eyJ[A-Za-z0-9_-]{8,}\.[A-Za-z0-9_-]{8,}\b"),
    ),
]

ALLOWED_EMAIL_DOMAINS = (
    "example.com",
    "example.test",
    "example.org",
    "users.noreply.github.com",
)

DOC_NETWORKS = (
    ipaddress.ip_network("192.0.2.0/24"),
    ipaddress.ip_network("198.51.100.0/24"),
    ipaddress.ip_network("203.0.113.0/24"),
)

RFC1918_NETWORKS = (
    ipaddress.ip_network("10.0.0.0/8"),
    ipaddress.ip_network("172.16.0.0/12"),
    ipaddress.ip_network("192.168.0.0/16"),
)


def is_allowed_email(domain: str) -> bool:
    d = domain.lower()
    return any(d == allowed or d.endswith("." + allowed) for allowed in ALLOWED_EMAIL_DOMAINS)


def check_file(path: Path) -> tuple[int, list[str]]:
    rel = path.relative_to(ROOT)
    text = path.read_text(encoding="utf-8")
    issues: list[str] = []
    links_checked = 0

    for lineno, line in enumerate(text.splitlines(), 1):
        for label, pattern in SECRET_PATTERNS:
            if pattern.search(line):
                issues.append(f"{rel}:{lineno}: potential {label}")

        for match in EMAIL_RE.finditer(line):
            domain = match.group(1)
            if not is_allowed_email(domain):
                issues.append(f"{rel}:{lineno}: non-placeholder email domain ({domain})")

        for match in IPV4_RE.finditer(line):
            raw_ip = match.group(0)
            try:
                addr = ipaddress.IPv4Address(raw_ip)
            except ipaddress.AddressValueError:
                continue
            if any(addr in net for net in DOC_NETWORKS):
                continue
            if any(addr in net for net in RFC1918_NETWORKS):
                issues.append(f"{rel}:{lineno}: RFC 1918 private IP ({raw_ip})")

    # Check relative Markdown links outside fenced code blocks
    cleaned = FENCE_RE.sub("", text)
    for match in LINK_RE.finditer(cleaned):
        raw_target = match.group(1).strip()
        if raw_target.startswith(("http://", "https://", "mailto:", "#", "file://")):
            continue
        target = raw_target.split("#", 1)[0]
        if not target:
            continue
        links_checked += 1
        resolved = (path.parent / target).resolve()
        if not resolved.exists():
            issues.append(f"{rel}: broken relative link -> {raw_target}")

    return links_checked, issues


def main() -> int:
    md_files = sorted(
        p for p in ROOT.rglob("*.md") if ".git" not in p.parts
    )
    total_links = 0
    all_issues: list[str] = []

    for md in md_files:
        count, issues = check_file(md)
        total_links += count
        all_issues.extend(issues)

    print(f"Checked {len(md_files)} markdown files and {total_links} relative links.")
    if all_issues:
        print(f"Found {len(all_issues)} issue(s):")
        for issue in all_issues:
            print(f"  - {issue}")
        return 1

    print("OK: zero broken links and zero sanitization findings.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
