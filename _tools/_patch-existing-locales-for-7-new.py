#!/usr/bin/env python3
"""
Patch existing locale pages + root index.html to include 7 new locales
(tr, nl, pl, el, cs, da, sv) in:
  (a) <link rel="alternate" hreflang> block
  (b) language switcher dropdown (only on root + full-marketing locale dirs)

Country-variant dirs (en-au, de-de, etc) have no switcher — only hreflang gets
patched there.

Idempotent: re-running detects existing entries and skips them.
"""
from pathlib import Path
import re

ROOT = Path(__file__).parent.parent

# 7 new locales to inject — order matches /de/ master template (after hr, before x-default)
NEW_LOCALES = [
    ("tr", "Türkçe"),
    ("nl", "Nederlands"),
    ("pl", "Polski"),
    ("el", "Ελληνικά"),
    ("cs", "Čeština"),
    ("da", "Dansk"),
    ("sv", "Svenska"),
]

# Full-marketing locale dirs (~745 lines each, have language switcher)
FULL_LOCALE_DIRS = ["ar", "de", "es", "fr", "hi", "hr", "it", "ja", "ko", "no", "pt", "ru", "zh"]

# Country-variant locale dirs (~219 lines each, NO switcher, different hreflang pattern)
COUNTRY_VARIANT_DIRS = ["de-de", "en-au", "en-gb", "en-ie", "en-nz", "en-sg", "en-us",
                       "es-es", "fr-fr", "it-it", "ja-jp"]


def patch_full_locale_hreflang(text: str) -> tuple[str, bool]:
    """Add 7 new hreflang lines after the 'hr' line, before 'x-default'.
    Format matches existing /de/ template: <link rel="alternate" hreflang="X" href="...">"""
    changed = False
    for slug, _name in NEW_LOCALES:
        needle = f'hreflang="{slug}" href="https://pick-up-sign.com/{slug}/"'
        if needle in text:
            continue  # already patched
        # Insert before the FIRST x-default line (some files have duplicates)
        x_default_line = '<link rel="alternate" hreflang="x-default" href="https://pick-up-sign.com/">'
        if x_default_line not in text:
            continue
        new_line = f'  <link rel="alternate" hreflang="{slug}" href="https://pick-up-sign.com/{slug}/">\n'
        # Insert before x-default
        text = text.replace(x_default_line, new_line.strip() + "\n  " + x_default_line, 1)
        changed = True
    return text, changed


def patch_country_variant_hreflang(text: str) -> tuple[str, bool]:
    """Country variants use a different hreflang format:
       <link rel="alternate" href="https://pick-up-sign.com/X/" hreflang="X-Y">
       But for the language-only new locales we add the same shape as full-locale
       (just language code, no region)."""
    changed = False
    for slug, _name in NEW_LOCALES:
        needle = f'href="https://pick-up-sign.com/{slug}/"'
        if needle in text:
            continue
        x_default = '<link rel="alternate" href="https://pick-up-sign.com/" hreflang="x-default">'
        if x_default not in text:
            continue
        new_line = f'  <link rel="alternate" href="https://pick-up-sign.com/{slug}/" hreflang="{slug}">\n'
        text = text.replace(x_default, new_line.strip() + "\n  " + x_default, 1)
        changed = True
    return text, changed


def patch_switcher(text: str, link_prefix: str) -> tuple[str, bool]:
    """Add 7 new <a href="../X/">Name</a> lines inside lang-switch__dropdown,
    after the 'Hrvatski' entry, before the closing </div>.
    link_prefix is "./" for root index.html, "../" for locale subdirs."""
    changed = False
    for slug, name in NEW_LOCALES:
        # Idempotency check: look for the exact link
        needle = f'href="{link_prefix}{slug}/">{name}</a>'
        if needle in text:
            continue
        # Find the Hrvatski entry as our anchor (the LAST entry in the current list)
        # Match either './hr/' or '../hr/' depending on prefix
        hr_pattern = rf'<a href="{re.escape(link_prefix)}hr/"[^>]*>Hrvatski</a>'
        m = re.search(hr_pattern, text)
        if not m:
            continue
        # Insert new lines AFTER the Hrvatski <a> element (preserve indentation)
        # We need to detect the indentation of the existing line
        # Find the line containing the match
        line_start = text.rfind('\n', 0, m.start()) + 1
        line_end = text.find('\n', m.end())
        indent_match = re.match(r'(\s*)', text[line_start:m.start()])
        indent = indent_match.group(1) if indent_match else "          "
        new_lines = "".join(f'\n{indent}<a href="{link_prefix}{slug}/">{name}</a>' for slug, name in NEW_LOCALES
                            if f'href="{link_prefix}{slug}/">{name}</a>' not in text)
        text = text[:line_end] + new_lines + text[line_end:]
        changed = True
        break  # one insertion does all 7
    return text, changed


def process_file(path: Path, is_country_variant: bool, is_root: bool):
    text = path.read_text()
    original_len = len(text)

    if is_country_variant:
        text, changed_h = patch_country_variant_hreflang(text)
        changed_s = False
    else:
        text, changed_h = patch_full_locale_hreflang(text)
        link_prefix = "./" if is_root else "../"
        text, changed_s = patch_switcher(text, link_prefix)

    if changed_h or changed_s:
        path.write_text(text)
        delta = len(text) - original_len
        print(f"  patched {path.relative_to(ROOT)}  hreflang={changed_h}  switcher={changed_s}  (+{delta} chars)")
    else:
        print(f"  unchanged {path.relative_to(ROOT)}")


def main():
    print("=== Root index.html ===")
    process_file(ROOT / "index.html", is_country_variant=False, is_root=True)

    print("\n=== Full-marketing locale dirs ===")
    for d in FULL_LOCALE_DIRS:
        p = ROOT / d / "index.html"
        if p.exists():
            process_file(p, is_country_variant=False, is_root=False)
        else:
            print(f"  MISSING {p.relative_to(ROOT)}")

    print("\n=== Country-variant locale dirs ===")
    for d in COUNTRY_VARIANT_DIRS:
        p = ROOT / d / "index.html"
        if p.exists():
            process_file(p, is_country_variant=True, is_root=False)
        else:
            print(f"  MISSING {p.relative_to(ROOT)}")

    print("\nDone.")


if __name__ == "__main__":
    main()
