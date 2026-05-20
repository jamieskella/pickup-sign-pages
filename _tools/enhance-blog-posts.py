#!/usr/bin/env python3
"""Enhance blog post HTML: add datePublished/dateModified/image to Article JSON-LD,
add article:published_time and article:modified_time OG meta, add og:image:alt,
add author URL.

Idempotent: runs are safe to re-run.
"""
import json
import re
import subprocess
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent

posts = sorted(list(ROOT.glob("blog/*/index.html")) + list(ROOT.glob("*/blog/*/index.html")))
posts = [p for p in posts if p.parent.name != "blog"]


def git_date(file: Path, mode: str) -> str:
    if mode == "added":
        out = subprocess.check_output(
            ["git", "log", "--follow", "--diff-filter=A", "--format=%aI", "--", str(file)],
            cwd=ROOT, text=True
        ).strip().splitlines()
        return (out[-1] if out else "")[:10]
    out = subprocess.check_output(
        ["git", "log", "-1", "--format=%aI", "--", str(file)],
        cwd=ROOT, text=True
    ).strip()
    return out[:10]


def update_article_jsonld(html: str, published: str, modified: str) -> tuple[str, bool]:
    """Find the Article JSON-LD <script> block, parse, modify, write back."""
    pat = re.compile(
        r'(<script type="application/ld\+json">)(\{"@context":"https://schema\.org","@type":"Article"[^<]+\})(</script>)'
    )
    m = pat.search(html)
    if not m:
        return html, False
    open_tag, raw, close_tag = m.group(1), m.group(2), m.group(3)
    try:
        obj = json.loads(raw)
    except json.JSONDecodeError as e:
        print(f"  JSON parse error: {e}")
        return html, False

    # Add datePublished, dateModified, image
    obj.setdefault("datePublished", published)
    obj.setdefault("dateModified", modified)
    obj.setdefault("image", "https://pick-up-sign.com/og-image-v2.png")

    # Enrich author Person with URL + sameAs (only if it's a plain Person)
    author = obj.get("author")
    if isinstance(author, dict) and author.get("@type") == "Person":
        author.setdefault("url", "https://skella.com.au/")
        author.setdefault("sameAs", ["https://skella.com.au/"])

    new_raw = json.dumps(obj, ensure_ascii=False, separators=(",", ":"))
    return html.replace(m.group(0), open_tag + new_raw + close_tag), True


def update_post(path: Path):
    html = path.read_text(encoding="utf-8")
    rel = path.relative_to(ROOT)
    published = git_date(path, "added") or "2026-05-14"
    modified = git_date(path, "modified") or published

    new_html, ok = update_article_jsonld(html, published, modified)
    if not ok:
        print(f"  {rel}: WARNING Article JSON-LD not updated")
    html = new_html

    # OG meta additions
    if 'property="og:image:alt"' not in html:
        html = re.sub(
            r'(<meta property="og:image" content="[^"]+">)',
            r'\1\n  <meta property="og:image:alt" content="PickUp Sign: full-screen airport pickup name display">',
            html, count=1,
        )

    if 'property="article:published_time"' not in html:
        injection = (
            f'  <meta property="article:published_time" content="{published}T00:00:00Z">\n'
            f'  <meta property="article:modified_time" content="{modified}T00:00:00Z">\n'
            f'  <meta property="article:author" content="Jamie Skella">\n'
            f'  <meta property="article:publisher" content="https://skella.com.au/">'
        )
        if re.search(r'<meta property="og:locale" content="[^"]+">', html):
            html = re.sub(
                r'(<meta property="og:locale" content="[^"]+">)',
                r'\1\n' + injection,
                html, count=1,
            )
        else:
            html = re.sub(
                r'(<meta property="og:image" content="[^"]+">)',
                r'\1\n' + injection,
                html, count=1,
            )

    path.write_text(html, encoding="utf-8")
    print(f"  {rel}  ({published} → {modified})")


def main():
    for p in posts:
        update_post(p)
    print(f"\nUpdated {len(posts)} blog posts.")


if __name__ == "__main__":
    main()
