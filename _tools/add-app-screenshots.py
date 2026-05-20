#!/usr/bin/env python3
"""Add ImageObject screenshot array to the MobileApplication JSON-LD on the homepage.

Uses the verified Apple App Store CDN URLs at their highest available crop (1286x594).
"""
import json
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent

SCREENSHOTS = [
    {
        "url": "https://is1-ssl.mzstatic.com/image/thumb/PurpleSource221/v4/15/ca/c9/15cac982-d74d-3507-457a-ef88dd9bfdaa/01_iPhone_1.jpg/1286x594bb-60.jpg",
        "caption": "PickUp Sign on iPhone: full-screen passenger name held up at arrivals. Screen stays awake. No dimming. No locking. Ever.",
    },
    {
        "url": "https://is1-ssl.mzstatic.com/image/thumb/PurpleSource221/v4/bf/41/02/bf4102fe-8ca7-ffdf-307e-33baa5b7d66d/02_iPhone_2.jpg/1286x594bb-60.jpg",
        "caption": "PickUp Sign on iPhone: brightness maxed automatically to 100% so the name is easy to read in busy airport arrivals halls.",
    },
    {
        "url": "https://is1-ssl.mzstatic.com/image/thumb/PurpleSource211/v4/d0/5f/5a/d05f5a1c-d5cd-dc58-2d91-9a752d378251/03_iPhone_3.jpg/1286x594bb-60.jpg",
        "caption": "PickUp Sign on iPhone: choose from premium background colours with automatic WCAG text contrast.",
    },
]


def patch_index():
    path = ROOT / "index.html"
    html = path.read_text(encoding="utf-8")

    # Find the MobileApplication JSON-LD block (the first ld+json that contains MobileApplication)
    blocks = list(re.finditer(
        r'(<script type="application/ld\+json">)(.*?)(</script>)',
        html, re.S))

    changed = False
    for m in blocks:
        body = m.group(2)
        try:
            data = json.loads(body)
        except Exception:
            continue
        if isinstance(data, dict) and data.get("@type") == "MobileApplication":
            data["screenshot"] = [
                {
                    "@type": "ImageObject",
                    "url": s["url"],
                    "contentUrl": s["url"],
                    "caption": s["caption"],
                    "width": 1286,
                    "height": 594,
                    "encodingFormat": "image/jpeg",
                } for s in SCREENSHOTS
            ]
            new_body = "\n" + json.dumps(data, indent=2, ensure_ascii=False) + "\n  "
            html = html.replace(m.group(0), m.group(1) + new_body + m.group(3))
            changed = True
            print(f"Patched MobileApplication block with {len(SCREENSHOTS)} screenshots.")
            break

    if changed:
        path.write_text(html, encoding="utf-8")
    else:
        print("No MobileApplication block patched.")


if __name__ == "__main__":
    patch_index()
