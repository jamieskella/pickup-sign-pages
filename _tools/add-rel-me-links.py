#!/usr/bin/env python3
"""
Mirror Organization.sameAs values as <link rel="me"> tags in every
locale homepage. Adds the tags immediately after <link rel="manifest">.

Per skill section 9: BRAND_SAME_AS array used in JSON-LD sameAs AND as
<link rel="me"> tags — both from a single source of truth.

For PickUp Sign the verified sameAs values are App Store + Play Store
(no socials yet). Idempotent.
"""
from __future__ import annotations
import re
import sys
from pathlib import Path

SAME_AS = [
    "https://apps.apple.com/app/pickup-sign/id6762237559",
    "https://play.google.com/store/apps/details?id=com.pickupsign.app",
]

ROOT = Path(__file__).resolve().parent.parent

def rel_me_block() -> str:
    return "\n".join(f'  <link rel="me" href="{u}">' for u in SAME_AS)

def process(path: Path) -> str:
    html = path.read_text(encoding="utf-8")
    if 'rel="me"' in html:
        return "skip-already"
    pattern = re.compile(r'(  <link rel="manifest"[^>]+>)')
    new_html, n = pattern.subn(lambda m: m.group(1) + "\n" + rel_me_block(), html, count=1)
    if n != 1:
        return "skip-no-anchor"
    path.write_text(new_html, encoding="utf-8")
    return "ok"

def main() -> int:
    # Target: only locale homepages (root index.html + each /<locale>/index.html)
    targets = [ROOT / "index.html"]
    for d in sorted(ROOT.iterdir()):
        if d.is_dir() and re.fullmatch(r"[a-z]{2}", d.name) and (d / "index.html").exists():
            targets.append(d / "index.html")

    counts: dict[str, int] = {}
    for t in targets:
        r = process(t)
        counts[r] = counts.get(r, 0) + 1
        print(f"{r:20s}  {t.relative_to(ROOT)}")
    print(f"\nSummary: {counts}")
    return 0

if __name__ == "__main__":
    sys.exit(main())
