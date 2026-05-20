#!/usr/bin/env python3
"""Add <link rel="manifest" href="/site.webmanifest"> after apple-touch-icon on every HTML page."""
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
LINK = '<link rel="manifest" href="/site.webmanifest">'


def update(path: Path):
    html = path.read_text(encoding="utf-8")
    if 'rel="manifest"' in html:
        return False
    # Insert after the apple-touch-icon line if present
    new = re.sub(
        r'(<link rel="apple-touch-icon"[^>]+>)',
        f'\\1\n  {LINK}',
        html, count=1,
    )
    if new == html:
        # Fallback: insert before </head>
        new = re.sub(r'(</head>)', f'  {LINK}\n\\1', html, count=1)
    if new == html:
        return False
    path.write_text(new, encoding="utf-8")
    return True


def main():
    pages = sorted(ROOT.rglob("*.html"))
    pages = [p for p in pages if not any(part in (".git", "node_modules", "_tools") for part in p.parts)]
    changed = 0
    for p in pages:
        if update(p):
            changed += 1
    print(f"Added manifest link to {changed} pages.")


if __name__ == "__main__":
    main()
