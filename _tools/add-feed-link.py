#!/usr/bin/env python3
"""Add <link rel="alternate" type="application/atom+xml"> to relevant pages."""
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
LINK = '<link rel="alternate" type="application/atom+xml" title="PickUp Sign blog feed" href="/feed.xml">'


def update(path: Path):
    html = path.read_text(encoding="utf-8")
    if 'type="application/atom+xml"' in html:
        return False
    # Insert before </head>
    new = re.sub(r'(</head>)', f'  {LINK}\n\\1', html, count=1)
    if new == html:
        return False
    path.write_text(new, encoding="utf-8")
    return True


def main():
    # Homepage + locale homepages + country pages + blog posts (already added on blog hub manually)
    targets = []
    targets.append(ROOT / "index.html")
    # Lang and country homepages
    for d in sorted(ROOT.iterdir()):
        if d.is_dir() and (d / "index.html").exists() and d.name not in {"airport-pickup-sign", "blog", "privacy", ".git", ".github", ".well-known", "_tools"}:
            targets.append(d / "index.html")
    # Blog posts (EN + translated)
    targets += sorted(list(ROOT.glob("blog/*/index.html")) + list(ROOT.glob("*/blog/*/index.html")))
    targets = [t for t in targets if t.parent.name != "blog" or t.parent.parent.name in {"", "."}]
    # Dedup
    seen, deduped = set(), []
    for t in targets:
        r = str(t.resolve())
        if r in seen:
            continue
        seen.add(r)
        deduped.append(t)

    changed = 0
    for p in deduped:
        if update(p):
            changed += 1
            print(f"  {p.relative_to(ROOT)}")
    print(f"\nAdded feed link to {changed} pages.")


if __name__ == "__main__":
    main()
