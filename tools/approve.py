#!/usr/bin/env python3
"""Record the approved versions of the dashboard pages.

Run this only after a change to dashboard.html or me.html has been checked
(see SECURITY.md). It works out the SHA-256 fingerprint of each page and
writes it into index.html, so that buttons made from new set-up links will
only send data to these exact versions.

    python3 tools/approve.py          update index.html
    python3 tools/approve.py --check  report whether index.html is up to date
"""
import hashlib
import pathlib
import re
import sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
PAGES = ["dashboard.html", "me.html"]
LINE = re.compile(r'const APPROVED = \{[^}]*\};')


def fingerprints():
    return {p: hashlib.sha256((ROOT / p).read_bytes()).hexdigest() for p in PAGES}


def main():
    index = ROOT / "index.html"
    text = index.read_text(encoding="utf-8")
    if len(LINE.findall(text)) != 1:
        sys.exit("Couldn't find the APPROVED line in index.html.")
    fp = fingerprints()
    new = "const APPROVED = {" + ", ".join(f'"{p}": "{h}"' for p, h in fp.items()) + "};"
    current = LINE.search(text).group(0)
    if "--check" in sys.argv:
        if current == new:
            print("index.html matches the current pages.")
            return
        sys.exit("index.html does NOT match the current pages. Run tools/approve.py once the change is checked.")
    index.write_text(text.replace(current, new), encoding="utf-8", newline="")
    for p, h in fp.items():
        print(f"{p}: {h[:8]} ({h})")
    print("index.html updated. Commit, then send everyone a fresh set-up link.")


if __name__ == "__main__":
    main()
