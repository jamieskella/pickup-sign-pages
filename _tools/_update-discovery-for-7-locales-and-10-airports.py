#!/usr/bin/env python3
"""
Update sitemap.xml, robots.txt, llms.txt, llms-full.txt, discovery-manifest.json
to include the 7 new locales (tr, nl, pl, el, cs, da, sv) and 10 new airport pages.

Idempotent: re-running detects existing entries and skips them.
"""
from pathlib import Path
import re
from datetime import date

ROOT = Path(__file__).parent.parent
TODAY = date.today().isoformat()

NEW_LOCALES = [
    ("tr", "Turkish",     "Türkçe"),
    ("nl", "Dutch",       "Nederlands"),
    ("pl", "Polish",      "Polski"),
    ("el", "Greek",       "Ελληνικά"),
    ("cs", "Czech",       "Čeština"),
    ("da", "Danish",      "Dansk"),
    ("sv", "Swedish",     "Svenska"),
]

NEW_AIRPORTS = [
    ("istanbul",                "Istanbul (IST)"),
    ("istanbul-sabiha-gokcen",  "Istanbul Sabiha Gokcen (SAW)"),
    ("amsterdam-schiphol",      "Amsterdam Schiphol (AMS)"),
    ("paris-charles-de-gaulle", "Paris Charles de Gaulle (CDG)"),
    ("frankfurt",               "Frankfurt (FRA)"),
    ("munich",                  "Munich (MUC)"),
    ("warsaw-chopin",           "Warsaw Chopin (WAW)"),
    ("athens",                  "Athens (ATH)"),
    ("prague-vaclav-havel",     "Prague Vaclav Havel (PRG)"),
    ("copenhagen-kastrup",      "Copenhagen Kastrup (CPH)"),
]


def update_sitemap():
    """Update sitemap.xml:
       1. Add 7 new hreflang lines to EVERY existing <url> block
       2. Add 7 new locale homepage <url> blocks
       3. Add 10 new airport <url> blocks
    """
    p = ROOT / "sitemap.xml"
    text = p.read_text()
    original_len = len(text)
    changes = []

    # Step 1: Add new hreflang lines to every existing <url> block.
    # The anchor: the x-default line. Insert 7 new lines BEFORE it.
    # Pattern: each url block has one x-default at the end of its hreflang list.
    x_default_pattern = r'(\s+)<xhtml:link rel="alternate" hreflang="x-default" href="https://pick-up-sign\.com/([^"]*)"/>'

    def inject_locales(match):
        indent = match.group(1)
        path = match.group(2)  # may be empty (root) or like "es/" or "blog/foo/"
        # Skip blog posts that don't have all locales translated
        # (the existing pattern shows some blog posts have only 6 hreflang langs).
        # But the new locales aren't part of those blog translations — so don't add new ones to blog post blocks.
        # Heuristic: if the path starts with "blog/" or contains "/blog/", and the block doesn't have any new locale, skip.
        # Conservative: only add to non-blog blocks AND blocks that have all 14 language hreflangs already.
        # Simplest: detect "blog/" or "airport-pickup-sign/" in path. We add for those too IF they were authored for all locales (they aren't for blog) — let's restrict.
        # Approach: blog posts skip. Everything else (homepages, airport pages, country variants) gets all 7 added.
        if "blog/" in path:
            return match.group(0)  # unchanged
        new_lines = "".join(
            f'{indent}<xhtml:link rel="alternate" hreflang="{slug}" href="https://pick-up-sign.com/{slug}/"/>\n'
            for slug, _, _ in NEW_LOCALES
        )
        return new_lines.rstrip("\n") + "\n" + match.group(0)

    # First check if any of the new lines is already in the file (idempotency).
    if 'hreflang="tr" href="https://pick-up-sign.com/tr/"' not in text:
        new_text = re.sub(x_default_pattern, inject_locales, text)
        if new_text != text:
            changes.append(f"injected 7 new hreflang lines into url blocks")
            text = new_text

    # Step 2: Add 7 new locale homepage URLs.
    # Insert before the first non-homepage URL (e.g. country variant or airport).
    # Use the hr block as anchor — insert after it.
    def make_locale_url_block(slug):
        hreflangs = "\n".join(
            f'    <xhtml:link rel="alternate" hreflang="{h}" href="https://pick-up-sign.com/{p}"/>'
            for h, p in [
                ("en", ""), ("es", "es/"), ("fr", "fr/"), ("pt", "pt/"),
                ("zh", "zh/"), ("ja", "ja/"), ("hi", "hi/"), ("ar", "ar/"),
                ("ko", "ko/"), ("de", "de/"), ("it", "it/"), ("ru", "ru/"),
                ("no", "no/"), ("hr", "hr/"),
                ("tr", "tr/"), ("nl", "nl/"), ("pl", "pl/"), ("el", "el/"),
                ("cs", "cs/"), ("da", "da/"), ("sv", "sv/"),
                ("x-default", ""),
            ]
        )
        return f"""  <url>
    <loc>https://pick-up-sign.com/{slug}/</loc>
    <lastmod>{TODAY}</lastmod>
    <changefreq>weekly</changefreq>
    <priority>0.8</priority>
{hreflangs}
  </url>"""

    # Anchor: find the </url> right after <loc>https://pick-up-sign.com/hr/</loc>
    hr_block_pattern = r'(<url>\s*<loc>https://pick-up-sign\.com/hr/</loc>.*?</url>)'
    m = re.search(hr_block_pattern, text, re.S)
    if m and "<loc>https://pick-up-sign.com/tr/</loc>" not in text:
        new_blocks = "\n".join(make_locale_url_block(slug) for slug, _, _ in NEW_LOCALES)
        text = text.replace(m.group(0), m.group(0) + "\n" + new_blocks, 1)
        changes.append("added 7 new locale homepage URL blocks")

    # Step 3: Add 10 new airport URL blocks.
    # Anchor: find the existing airport hub block or last airport entry.
    # Use the dublin block as anchor (Dublin is in the existing 12).
    # First, locate any existing airport url block to model from. Let's grep the structure.
    airport_url_block_pattern = r'<url>\s*<loc>https://pick-up-sign\.com/airport-pickup-sign/dublin/</loc>.*?</url>'
    m = re.search(airport_url_block_pattern, text, re.S)
    if m and "<loc>https://pick-up-sign.com/airport-pickup-sign/istanbul/</loc>" not in text:
        # Build new airport blocks. Hreflang for airport pages in existing sitemap is just 'en' + x-default
        # since the airport pages aren't translated. Let's verify.
        # From inspection, airport blocks have only en + x-default. Keep that pattern.
        def make_airport_block(slug):
            return f"""  <url>
    <loc>https://pick-up-sign.com/airport-pickup-sign/{slug}/</loc>
    <lastmod>{TODAY}</lastmod>
    <changefreq>monthly</changefreq>
    <priority>0.7</priority>
    <xhtml:link rel="alternate" hreflang="en" href="https://pick-up-sign.com/airport-pickup-sign/{slug}/"/>
    <xhtml:link rel="alternate" hreflang="x-default" href="https://pick-up-sign.com/airport-pickup-sign/{slug}/"/>
  </url>"""
        new_blocks = "\n".join(make_airport_block(slug) for slug, _ in NEW_AIRPORTS)
        text = text.replace(m.group(0), m.group(0) + "\n" + new_blocks, 1)
        changes.append("added 10 new airport URL blocks")

    if changes:
        p.write_text(text)
        delta = len(text) - original_len
        print(f"sitemap.xml: {', '.join(changes)} (+{delta} chars)")
    else:
        print(f"sitemap.xml: unchanged (already up to date)")


def update_robots():
    p = ROOT / "robots.txt"
    text = p.read_text()
    original = text
    # Update the language directories comment.
    new_locale_list = "# /ar/ /cs/ /da/ /de/ /el/ /es/ /fr/ /hi/ /hr/ /it/ /ja/ /ko/ /nl/ /no/ /pl/ /pt/ /ru/ /sv/ /tr/ /zh/"
    text = re.sub(
        r'# /ar/.*?/zh/',
        new_locale_list[2:].strip(),  # without the leading '# '
        text
    )
    # The above might double-substitute. Safer: explicit replacement.
    text = original
    if "/tr/" not in text:
        old_comment = "# /ar/ /de/ /es/ /fr/ /hi/ /hr/ /it/ /ja/ /ko/ /no/ /pt/ /ru/ /zh/"
        if old_comment in text:
            text = text.replace(old_comment, new_locale_list)
    if text != original:
        p.write_text(text)
        print(f"robots.txt: updated language directory comment")
    else:
        print(f"robots.txt: unchanged (already up to date)")


def update_llms():
    p = ROOT / "llms.txt"
    text = p.read_text()
    original = text

    # Update the "14 languages" count
    text = text.replace("all 14 locales", "all 21 locales")
    text = text.replace("in 14 languages", "in 21 languages")

    # Add 7 new locale homepage links + 10 new airport links if not present
    if "[Turkish](https://pick-up-sign.com/tr/)" not in text:
        # Anchor: after the Croatian line
        anchor = "- [Croatian](https://pick-up-sign.com/hr/)"
        if anchor in text:
            new_lines = "\n".join(
                f"- [{name}](https://pick-up-sign.com/{slug}/)"
                for slug, name, _ in NEW_LOCALES
            )
            text = text.replace(anchor, anchor + "\n" + new_lines)

    # New airports — add after the Dublin line in the airport guide list
    if "[Istanbul (IST)](https://pick-up-sign.com/airport-pickup-sign/istanbul/)" not in text:
        anchor = "- [Dublin (DUB)](https://pick-up-sign.com/airport-pickup-sign/dublin/)"
        if anchor in text:
            new_lines = "\n".join(
                f"- [{name}](https://pick-up-sign.com/airport-pickup-sign/{slug}/)"
                for slug, name in NEW_AIRPORTS
            )
            text = text.replace(anchor, anchor + "\n" + new_lines)

    if text != original:
        p.write_text(text)
        print(f"llms.txt: updated (added 7 locales + 10 airports + count)")
    else:
        print(f"llms.txt: unchanged (already up to date)")


def update_llms_full():
    p = ROOT / "llms-full.txt"
    text = p.read_text()
    original = text

    # Bump language count
    text = text.replace(
        "Available in 14 languages: English, Spanish, French, Portuguese, Chinese, Japanese, Hindi, Arabic, Korean, German, Italian, Russian, Norwegian, Croatian.",
        "Available in 21 languages: English, Spanish, French, Portuguese, Chinese, Japanese, Hindi, Arabic, Korean, German, Italian, Russian, Norwegian, Croatian, Turkish, Dutch, Polish, Greek, Czech, Danish, Swedish.",
    )
    text = text.replace(
        "14 languages: English, Spanish, French, Portuguese, Chinese, Japanese, Hindi, Arabic, Korean, German, Italian, Russian, Norwegian, Croatian.",
        "21 languages: English, Spanish, French, Portuguese, Chinese, Japanese, Hindi, Arabic, Korean, German, Italian, Russian, Norwegian, Croatian, Turkish, Dutch, Polish, Greek, Czech, Danish, Swedish.",
    )
    text = text.replace(
        "The website is available in 14 languages (locale homepages):",
        "The website is available in 21 languages (locale homepages):",
    )

    # Add 7 new locale lines after Croatian in the "Available Languages" list
    if "- Turkish: https://pick-up-sign.com/tr/" not in text:
        anchor = "- Croatian: https://pick-up-sign.com/hr/"
        if anchor in text:
            new_lines = "\n".join(
                f"- {name}: https://pick-up-sign.com/{slug}/"
                for slug, name, _ in NEW_LOCALES
            )
            text = text.replace(anchor, anchor + "\n" + new_lines)

    # Add 10 new airports after Dublin
    if "- Istanbul (IST): https://pick-up-sign.com/airport-pickup-sign/istanbul/" not in text:
        anchor = "- Dublin (DUB): https://pick-up-sign.com/airport-pickup-sign/dublin/"
        if anchor in text:
            new_lines = "\n".join(
                f"- {name}: https://pick-up-sign.com/airport-pickup-sign/{slug}/"
                for slug, name in NEW_AIRPORTS
            )
            text = text.replace(anchor, anchor + "\n" + new_lines)

    if text != original:
        p.write_text(text)
        print(f"llms-full.txt: updated")
    else:
        print(f"llms-full.txt: unchanged (already up to date)")


def update_manifest():
    p = ROOT / "discovery-manifest.json"
    import json
    data = json.loads(p.read_text())
    data["generated_at"] = TODAY
    p.write_text(json.dumps(data, indent=2) + "\n")
    print(f"discovery-manifest.json: bumped generated_at to {TODAY}")


def main():
    update_sitemap()
    update_robots()
    update_llms()
    update_llms_full()
    update_manifest()


if __name__ == "__main__":
    main()
