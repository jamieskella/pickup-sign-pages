#!/usr/bin/env python3
"""Point each blog post's og:image / twitter:image / BlogPosting.image at its per-post PNG.

Also ensures og:image:width + og:image:height + og:image:type meta exist.
"""
import json, re
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
BASE = "https://pick-up-sign.com"


def patch(path: Path):
    parts = path.relative_to(ROOT).parts
    locale = parts[0] if parts[0] != "blog" else "en"
    slug = path.parent.name
    fname = f"{locale}-{slug}.png"
    og_url = f"{BASE}/og/blog/{fname}"

    if not (ROOT / "og" / "blog" / fname).exists():
        return False, "no png"

    html = path.read_text(encoding="utf-8")
    orig = html

    # --- 1. Replace og:image content (any existing) ---
    html = re.sub(
        r'(<meta\s+property="og:image"\s+content=")[^"]+(")',
        rf'\1{og_url}\2',
        html, count=1)

    # --- 2. Replace twitter:image content (any existing) ---
    html = re.sub(
        r'(<meta\s+name="twitter:image"\s+content=")[^"]+(")',
        rf'\1{og_url}\2',
        html, count=1)

    # --- 3. Ensure og:image:width, height, type exist directly after og:image ---
    # First remove any pre-existing width/height/type so we don't dupe.
    html = re.sub(r'\s*<meta\s+property="og:image:(width|height|type)"\s+content="[^"]*"\s*/?>', '', html)
    extra = (
        f'\n  <meta property="og:image:width" content="1200">'
        f'\n  <meta property="og:image:height" content="630">'
        f'\n  <meta property="og:image:type" content="image/png">'
    )
    html = re.sub(
        r'(<meta\s+property="og:image"\s+content="[^"]+"\s*/?>)',
        rf'\1{extra}',
        html, count=1)

    # --- 4. Update BlogPosting.image in JSON-LD blocks ---
    def patch_jsonld(m):
        body = m.group(2)
        try:
            data = json.loads(body)
        except Exception:
            return m.group(0)
        changed = False

        def update(node):
            nonlocal changed
            if isinstance(node, dict):
                t = node.get("@type")
                if t in ("BlogPosting", "Article", "NewsArticle"):
                    node["image"] = {
                        "@type": "ImageObject",
                        "url": og_url,
                        "contentUrl": og_url,
                        "width": 1200,
                        "height": 630,
                        "encodingFormat": "image/png",
                    }
                    changed = True
                for v in node.values():
                    update(v)
            elif isinstance(node, list):
                for v in node:
                    update(v)

        update(data)
        if not changed:
            return m.group(0)
        return m.group(1) + "\n" + json.dumps(data, indent=2, ensure_ascii=False) + "\n  " + m.group(3)

    html = re.sub(
        r'(<script type="application/ld\+json">)(.*?)(</script>)',
        patch_jsonld, html, flags=re.S)

    if html != orig:
        path.write_text(html, encoding="utf-8")
        return True, "patched"
    return False, "unchanged"


def main():
    count = 0
    for p in sorted(ROOT.rglob("blog/*/index.html")):
        if p.parent.name == "blog":
            continue
        ok, msg = patch(p)
        print(f"  {'✓' if ok else '·'} {p.relative_to(ROOT)}  ({msg})")
        if ok:
            count += 1
    print(f"Patched {count} blog posts.")


if __name__ == "__main__":
    main()
