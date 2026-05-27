#!/usr/bin/env python3
"""
Fix inLanguage drift in MobileApplication schemas and featureList drift
in the existing 13 full-marketing locale pages + root index.html.

Before: inLanguage = [12 langs]  (was 12 originally; root had bumped to 14)
After:  inLanguage = [21 langs]   (en, es, fr, pt, zh, ja, hi, ar, ko, de, it, ru, no, hr,
                                   tr, nl, pl, el, cs, da, sv)

Also fix the featureList line "12 language support" / "14 language support" -> "21 language support".

Idempotent.
"""
from pathlib import Path
import re

ROOT = Path(__file__).parent.parent
LANG_LIST_21 = ["en","es","fr","pt","zh","ja","hi","ar","ko","de","it","ru","no","hr",
                "tr","nl","pl","el","cs","da","sv"]

# Compact array (used in /de/, /es/, etc): "inLanguage": ["en", "es", ...]
# Spaced array (used in root /index.html): "inLanguage": [\n    "en",\n    "es",\n    ...\n  ]

LOCALE_DIRS = ["ar","de","es","fr","hi","hr","it","ja","ko","no","pt","ru","zh"]
# 7 new locales are already correct — skip
# root index.html

def patch_compact_array(text: str) -> tuple[str, bool]:
    """Pattern: "inLanguage": ["en", "es", ...]"""
    pattern = r'("inLanguage":\s*\[)([^\]]*)(\])'
    def replacer(m):
        # Skip if it's a single string (won't match this pattern anyway)
        new_array = ", ".join(f'"{l}"' for l in LANG_LIST_21)
        return f'{m.group(1)}{new_array}{m.group(3)}'
    new_text, n = re.subn(pattern, replacer, text)
    return new_text, n > 0


def patch_multiline_array(text: str) -> tuple[str, bool]:
    """Pattern: "inLanguage": [\n    "en",\n    "es",\n    ...\n  ],
    Used in root index.html.
    """
    pattern = r'("inLanguage":\s*\[)\s*\n((?:\s*"[a-z-]+",?\s*\n)+)(\s*\])'
    def replacer(m):
        # Detect indentation from second line
        first_item_line = m.group(2).split("\n")[0]
        indent_match = re.match(r'(\s*)', first_item_line)
        indent = indent_match.group(1) if indent_match else "    "
        items = ",\n".join(f'{indent}"{l}"' for l in LANG_LIST_21)
        # Recover closing indent
        close_indent_match = re.match(r'(\s*)', m.group(3))
        close_indent = close_indent_match.group(1) if close_indent_match else "  "
        return f'{m.group(1)}\n{items}\n{close_indent}]'
    new_text, n = re.subn(pattern, replacer, text)
    return new_text, n > 0


def patch_feature_list_language_count(text: str) -> tuple[str, bool]:
    """Replace '12 language support' / '14 language support' with '21 language support'."""
    changed = False
    for old in ['"12 language support"', '"14 language support"',
                '"12 Sprachunterstützungen"', '"14 Sprachunterstützungen"',
                '"Soporte para 12 idiomas"', '"Soporte para 14 idiomas"',
                '"Support de 12 langues"', '"Support de 14 langues"',
                '"Supporto per 12 lingue"', '"Supporto per 14 lingue"',
                '"12種類の言語サポート"', '"14種類の言語サポート"',
                '"12개 언어 지원"', '"14개 언어 지원"',
                '"دعم 12 لغة"', '"دعم 14 لغة"',
                '"12 भाषा समर्थन"', '"14 भाषा समर्थन"',
                '"Suporte para 12 idiomas"', '"Suporte para 14 idiomas"',
                '"12种语言支持"', '"14种语言支持"',
                '"Поддержка 12 языков"', '"Поддержка 14 языков"',
                '"Støtte for 12 språk"', '"Støtte for 14 språk"',
                '"Podrška za 12 jezika"', '"Podrška za 14 jezika"']:
        if old in text:
            # Use locale-appropriate replacement — but easier to just bump the number
            new = old.replace('12', '21').replace('14', '21')
            text = text.replace(old, new)
            changed = True
    return text, changed


def process(path: Path):
    text = path.read_text()
    original = text

    # Try compact first
    text, c1 = patch_compact_array(text)
    if not c1:
        text, c1 = patch_multiline_array(text)
    text, c2 = patch_feature_list_language_count(text)

    if text != original:
        path.write_text(text)
        print(f"  patched {path.relative_to(ROOT)}  inLanguage={c1}  featureList={c2}")
    else:
        print(f"  unchanged {path.relative_to(ROOT)}")


def main():
    print("=== Root index.html ===")
    process(ROOT / "index.html")
    print("\n=== Existing 13 full-marketing locale dirs ===")
    for d in LOCALE_DIRS:
        p = ROOT / d / "index.html"
        if p.exists():
            process(p)
        else:
            print(f"  MISSING {d}/index.html")


if __name__ == "__main__":
    main()
