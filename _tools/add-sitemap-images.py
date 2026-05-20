#!/usr/bin/env python3
"""
Add <image:image> entries to sitemap.xml for every blog post URL that has
a per-post OG image at /og/blog/<locale>-<slug>.png.

Per skill section 4: if per-page OG images exist, every URL with one MUST
have a matching <image:image> entry pointing at the OG PNG.

Adds the xmlns:image attribute to <urlset> if missing. Idempotent: skips
URLs that already have an <image:image>.
"""
from __future__ import annotations
import re
import sys
from pathlib import Path
from xml.etree import ElementTree as ET

ROOT = Path(__file__).resolve().parent.parent
SITE = "https://pick-up-sign.com"

def main() -> int:
    sm_path = ROOT / "sitemap.xml"
    raw = sm_path.read_text(encoding="utf-8")

    # Add xmlns:image to <urlset> if missing
    if 'xmlns:image=' not in raw:
        raw = raw.replace(
            'xmlns:xhtml="http://www.w3.org/1999/xhtml">',
            'xmlns:xhtml="http://www.w3.org/1999/xhtml"\n        xmlns:image="http://www.google.com/schemas/sitemap-image/0.9">',
            1,
        )

    # Find every blog URL with no <image:image>, and inject one based on
    # whether /og/blog/<locale>-<slug>.png exists on disk.
    # We do this with a regex sweep over <url>...</url> blocks because the
    # file already mixes xhtml namespace and we don't want to re-serialize.
    url_block_re = re.compile(r'(  <url>\s*<loc>(?P<loc>[^<]+)</loc>(?:.*?)</url>)', re.S)

    def locale_and_slug(url: str) -> tuple[str, str] | None:
        # Forms:
        #   https://pick-up-sign.com/blog/<slug>/
        #   https://pick-up-sign.com/<locale>/blog/<slug>/
        m = re.fullmatch(
            r'https://pick-up-sign\.com/(?:(?P<locale>[a-z]{2})/)?blog/(?P<slug>[^/]+)/?',
            url,
        )
        if not m:
            return None
        locale = m.group("locale") or "en"
        return locale, m.group("slug")

    added = 0
    skipped_already = 0
    skipped_no_image = 0

    def inject(m: re.Match) -> str:
        nonlocal added, skipped_already, skipped_no_image
        block = m.group(0)
        url = m.group("loc")
        info = locale_and_slug(url)
        if not info:
            return block
        if '<image:image>' in block:
            skipped_already += 1
            return block
        locale, slug = info
        og_rel = f"og/blog/{locale}-{slug}.png"
        og_abs = f"{SITE}/{og_rel}"
        if not (ROOT / og_rel).exists():
            skipped_no_image += 1
            return block
        # Insert the <image:image> block immediately before </url>
        injection = f"    <image:image>\n      <image:loc>{og_abs}</image:loc>\n    </image:image>\n  "
        new_block = block.replace("</url>", f"{injection}</url>")
        added += 1
        return new_block

    new_raw = url_block_re.sub(inject, raw)
    sm_path.write_text(new_raw, encoding="utf-8")
    print(f"Added image:image to {added} URLs")
    print(f"Skipped (already had one): {skipped_already}")
    print(f"Skipped (no OG file on disk): {skipped_no_image}")
    return 0

if __name__ == "__main__":
    sys.exit(main())
