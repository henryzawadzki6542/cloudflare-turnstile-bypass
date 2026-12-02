#!/usr/bin/env python3
"""Find a Turnstile sitekey in a saved page, with the spellings Cloudflare actually uses.

    python examples/find_sitekey.py saved_page.html

Prints each sitekey together with the attribute pattern it matched, so a page with several
embeds does not turn into a guessing game.
"""
import re
import sys

PATTERNS = [
    r"data-sitekey=["']([0-9a-zA-Z_-]{10,})["']",
    r"turnstile[^"']*sitekey=([0-9a-zA-Z_-]{10,})",
    r"render=([0-9a-zA-Z_-]{20,})",
]


def find(html: str) -> list[tuple[str, str]]:
    seen, out = set(), []
    for pat in PATTERNS:
        for m in re.finditer(pat, html):
            key = m.group(1)
            if key in seen:
                continue
            seen.add(key)
            out.append((key, pat))
    return out


def main() -> int:
    if len(sys.argv) < 2:
        print(__doc__)
        return 2
    html = open(sys.argv[1], encoding="utf-8", errors="replace").read()
    hits = find(html)
    if not hits:
        print("no sitekey found")
        return 1
    for key, pat in hits:
        print(f"{key}   ({pat})")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
