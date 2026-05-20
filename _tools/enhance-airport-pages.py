#!/usr/bin/env python3
"""Enhance airport sub-pages:
- Add og:image:alt
- Add icaoCode + GeoCoordinates to Airport JSON-LD

Idempotent.
"""
import json
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent

# IATA -> (ICAO, lat, lon)  – published airport reference data (Wikipedia primary source for ICAO + airport coords)
# IATA -> (ICAO, lat, lon) sourced from Wikipedia infoboxes (decimal degrees).
AIRPORTS = {
    "LHR": ("EGLL", 51.47750, -0.46139),
    "SIN": ("WSSS", 1.35917, 103.98944),
    "JFK": ("KJFK", 40.63972, -73.77889),
    "LAX": ("KLAX", 33.94250, -118.40806),
    "FCO": ("LIRF", 41.80028, 12.23889),
    "MXP": ("LIMC", 45.63000, 8.72306),
    "MAD": ("LEMD", 40.47222, -3.56083),
    "BCN": ("LEBL", 41.29694, 2.07833),
    "SYD": ("YSSY", -33.94611, 151.17722),
    "MEL": ("YMML", -37.67333, 144.84333),
    "AKL": ("NZAA", -37.00806, 174.79167),
    "DUB": ("EIDW", 53.42139, -6.27000),
}


def enhance_airport(path: Path):
    html = path.read_text(encoding="utf-8")
    rel = path.relative_to(ROOT)

    # 1. og:image:alt
    if 'property="og:image:alt"' not in html:
        html = re.sub(
            r'(<meta property="og:image" content="[^"]+">)',
            r'\1\n  <meta property="og:image:alt" content="PickUp Sign: full-screen airport pickup name display">',
            html, count=1,
        )

    # 2. Airport JSON-LD enrichment
    # Locate WebPage block (which holds the Airport "about" inline)
    pat = re.compile(r'(<script type="application/ld\+json">)(\{"@context":"https://schema\.org","@type":"WebPage"[^<]+\})(</script>)')
    m = pat.search(html)
    if not m:
        print(f"  {rel}: no WebPage JSON-LD")
    else:
        raw = m.group(2)
        try:
            obj = json.loads(raw)
            about = obj.get("about")
            if isinstance(about, dict) and about.get("@type") == "Airport":
                iata = about.get("iataCode")
                if iata in AIRPORTS:
                    icao, lat, lon = AIRPORTS[iata]
                    about.setdefault("icaoCode", icao)
                    if "geo" not in about:
                        about["geo"] = {
                            "@type": "GeoCoordinates",
                            "latitude": lat,
                            "longitude": lon,
                        }
            new_raw = json.dumps(obj, ensure_ascii=False, separators=(",", ":"))
            html = html.replace(m.group(0), m.group(1) + new_raw + m.group(3))
        except json.JSONDecodeError as e:
            print(f"  {rel}: JSON parse error: {e}")

    path.write_text(html, encoding="utf-8")
    print(f"  {rel}")


def main():
    pages = sorted(ROOT.glob("airport-pickup-sign/*/index.html"))
    pages = [p for p in pages if p.parent.name != "airport-pickup-sign"]
    for p in pages:
        enhance_airport(p)
    print(f"\nUpdated {len(pages)} airport pages.")


if __name__ == "__main__":
    main()
