#!/usr/bin/env python3
"""
Add article:section and article:tag meta tags to every blog post.

Idempotent: skips posts that already have article:section. Inserts the new
tags immediately after the existing article:publisher tag (which every blog
post already has).

Per-slug section + tag mapping is hardcoded below — kept small (3 posts,
14 locales = 18 files total). Tags are limited to 3-5 per post to stay
within Google's recommended density for article:tag.

Rule (from skella-new-product-discovery v3.3 §1): article:section and
article:tag are mandatory on any og:type="article" page.
"""
from __future__ import annotations
import re
import sys
from pathlib import Path

# slug → (section, tags)
POST_META = {
    "best-apps-for-airport-chauffeurs-2026": (
        "Chauffeur tools",
        ["chauffeur apps", "airport pickup", "private hire", "flight tracking", "navigation"],
    ),
    "chauffeur-professionalism": (
        "Chauffeur craft",
        ["chauffeur professionalism", "client experience", "private hire", "airport pickup"],
    ),
    "pickup-sign-etiquette": (
        "Chauffeur craft",
        ["pickup sign etiquette", "airport pickup", "passenger greeting", "first impressions"],
    ),
}

ROOT = Path(__file__).resolve().parent.parent

def build_tags(section: str, tags: list[str]) -> str:
    lines = [f'  <meta property="article:section" content="{section}">']
    for t in tags:
        lines.append(f'  <meta property="article:tag" content="{t}">')
    return "\n".join(lines)

def process(path: Path) -> str:
    html = path.read_text(encoding="utf-8")
    if 'article:section' in html or 'article:tag' in html:
        return "skip-already"

    slug = path.parent.name
    if slug not in POST_META:
        return f"skip-unknown-slug:{slug}"

    section, tags = POST_META[slug]
    insertion = build_tags(section, tags)

    pattern = re.compile(
        r'(  <meta property="article:publisher" content="[^"]+">)',
    )
    new_html, n = pattern.subn(lambda m: m.group(1) + "\n" + insertion, html, count=1)
    if n != 1:
        return "skip-no-anchor"

    path.write_text(new_html, encoding="utf-8")
    return "ok"

def main() -> int:
    posts = sorted(ROOT.rglob("blog/*/index.html"))
    posts = [p for p in posts if "node_modules" not in p.parts]
    counts: dict[str, int] = {}
    for p in posts:
        r = process(p)
        counts[r] = counts.get(r, 0) + 1
        print(f"{r:24s}  {p.relative_to(ROOT)}")
    print(f"\nSummary: {counts}")
    return 0

if __name__ == "__main__":
    sys.exit(main())
