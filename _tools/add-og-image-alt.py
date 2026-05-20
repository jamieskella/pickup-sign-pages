#!/usr/bin/env python3
"""Add og:image:alt meta to any HTML page that has og:image but not og:image:alt.
Skips pages that already have it.
"""
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent

ALT_TEXT = "PickUp Sign: full-screen airport pickup name display"


def update(path: Path):
    html = path.read_text(encoding="utf-8")
    if 'property="og:image:alt"' in html:
        return False
    new = re.sub(
        r'(<meta property="og:image" content="[^"]+">)',
        f'\\1\n  <meta property="og:image:alt" content="{ALT_TEXT}">',
        html, count=1,
    )
    if new == html:
        return False
    path.write_text(new, encoding="utf-8")
    return True


def main():
    pages = sorted(ROOT.rglob("*.html"))
    pages = [p for p in pages if not any(part in (".git", "node_modules") for part in p.parts)]
    changed = 0
    for p in pages:
        if update(p):
            changed += 1
            print(f"  {p.relative_to(ROOT)}")
    print(f"\nUpdated {changed} pages.")


if __name__ == "__main__":
    main()
