#!/usr/bin/env python3
"""Scan this repository for private infrastructure and secret-like patterns.

Exit 0 only when there are zero hits. The scanner builds its own needles from
fragments so that this file does not contain the literals it searches for.
"""
from __future__ import annotations

import os
import re
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SKIP_DIRS = {".git"}

def frag(*parts: str) -> str:
    return "".join(parts)

NEEDLES = [
    frag("debian", "-6"),
    frag("pop", "-os"),
    frag("pavilion", "-17"),
    frag("giraffa", "-mirach"),
    frag("andrew", "jrosingana"),
    frag("andrew", "johnrosingana"),
    frag("dev", "mesh"),
    frag("/ho", "me/"),
    frag("/sd", "card"),
    frag("PIXEL", "_BRIDGE"),
    frag("ts", ".net"),
    frag("BEGIN ", "PRIVATE KEY"),
    frag("BEGIN ", "OPENSSH"),
]

# Whole-word username, assembled so the source does not spell it.
USER_WORD = frag("dr", "oid")

PATTERNS = [
    ("tailscale-or-cgnat-ip", re.compile(r"\b100\.(?:6[4-9]|[7-9]\d|1[01]\d|12[0-7])\.\d{1,3}\.\d{1,3}\b")),
    ("private-lan-ip", re.compile(r"\b192\.168\.\d{1,3}\.\d{1,3}\b")),
    ("private-10-ip", re.compile(r"\b10\.\d{1,3}\.\d{1,3}\.\d{1,3}\b")),
    ("email", re.compile(r"\b[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}\b")),
    ("home-path", re.compile(r"(?:^|[\s\"'(=])~/")),
    ("bearer-literal", re.compile(r"(?i)\bbearer\s+[A-Za-z0-9._\-]{12,}")),
    ("secret-assignment", re.compile(r"(?i)\b(?:api[_-]?key|secret|token|password)\s*[:=]\s*['\"][^'\"]{8,}")),
    ("service-port", re.compile(r"(?<!\d)" + frag(":", "(?:") + "|".join([frag("8","022"), frag("8","085"), frag("8","088"), frag("8","090"), frag("8","092"), frag("8","775"), frag("3","389"), frag("45","876"), frag("2","2")]) + frag(")", "\\b"))),
]

def iter_files(root: str):
    for dirpath, dirnames, filenames in os.walk(root):
        dirnames[:] = [d for d in dirnames if d not in SKIP_DIRS]
        for name in filenames:
            yield os.path.join(dirpath, name)

def scan_text(rel: str, text: str) -> list[str]:
    hits = []
    lower = text.lower()
    for needle in NEEDLES:
        if needle.lower() in lower:
            hits.append(f"{rel}: literal:{needle}")
    if re.search(r"\b" + re.escape(USER_WORD) + r"\b", text, re.IGNORECASE):
        hits.append(f"{rel}: username")
    for label, pattern in PATTERNS:
        for match in pattern.finditer(text):
            hits.append(f"{rel}: {label}: {match.group(0)}")
    return hits

def main() -> int:
    hits: list[str] = []
    scanned = 0
    for path in iter_files(ROOT):
        rel = os.path.relpath(path, ROOT)
        try:
            with open(path, "r", encoding="utf-8") as fh:
                text = fh.read()
        except UnicodeDecodeError:
            continue
        scanned += 1
        hits.extend(scan_text(rel, text))
    if hits:
        print(f"FAIL {len(hits)} hit(s) in {scanned} file(s)")
        for hit in hits:
            print(hit)
        return 1
    print(f"PASS 0 hits in {scanned} file(s)")
    return 0

if __name__ == "__main__":
    sys.exit(main())
