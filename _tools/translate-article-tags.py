#!/usr/bin/env python3
"""Replace English article:section / article:tag values with native-language
equivalents in non-English blog post HTML.

Terminology is drawn from the existing translated <title>, og:description, and
body copy of each locale's blog post — not invented.

Idempotent: if the existing tag values already match the target locale set,
the file is skipped.
"""
from __future__ import annotations

from pathlib import Path
import re
import sys

REPO = Path(__file__).resolve().parents[1]

# English baseline (what's currently in the files, inserted by add-article-section-tags.py)
EN = {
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

# Per-locale translations. Terminology pulled from each locale's existing
# <title> / og:description / h1 in the live blog posts.
I18N = {
    "de": {
        "best-apps-for-airport-chauffeurs-2026": (
            "Chauffeur-Werkzeuge",
            ["Chauffeur-Apps", "Flughafenabholung", "Mietwagen mit Fahrer", "Flugverfolgung", "Navigation"],
        ),
        "chauffeur-professionalism": (
            "Chauffeur-Handwerk",
            ["Professionalität als Chauffeur", "Kundenerlebnis", "Mietwagen mit Fahrer", "Flughafenabholung"],
        ),
        "pickup-sign-etiquette": (
            "Chauffeur-Handwerk",
            ["Etikette für das Namensschild", "Flughafenabholung", "Begrüßung der Fahrgäste", "Erster Eindruck"],
        ),
    },
    "es": {
        "best-apps-for-airport-chauffeurs-2026": (
            "Herramientas para chóferes",
            ["apps para chóferes", "recogida en aeropuerto", "alquiler con conductor", "seguimiento de vuelos", "navegación"],
        ),
        "chauffeur-professionalism": (
            "Oficio del chófer",
            ["profesionalidad del chófer", "experiencia del cliente", "alquiler con conductor", "recogida en aeropuerto"],
        ),
        "pickup-sign-etiquette": (
            "Oficio del chófer",
            ["etiqueta del cartel de recogida", "recogida en aeropuerto", "saludo al pasajero", "primeras impresiones"],
        ),
    },
    "fr": {
        "best-apps-for-airport-chauffeurs-2026": (
            "Outils du chauffeur",
            ["applications pour chauffeurs", "accueil aéroport", "VTC", "suivi des vols", "navigation"],
        ),
        "chauffeur-professionalism": (
            "Métier de chauffeur",
            ["professionnalisme du chauffeur", "expérience client", "VTC", "accueil aéroport"],
        ),
        "pickup-sign-etiquette": (
            "Métier de chauffeur",
            ["étiquette de la pancarte d'accueil", "accueil aéroport", "accueil des passagers", "première impression"],
        ),
    },
    "it": {
        "best-apps-for-airport-chauffeurs-2026": (
            "Strumenti per chauffeur",
            ["app per chauffeur", "accoglienza in aeroporto", "noleggio con conducente", "tracciamento voli", "navigazione"],
        ),
        "chauffeur-professionalism": (
            "Mestiere dello chauffeur",
            ["professionalità dello chauffeur", "esperienza del cliente", "noleggio con conducente", "accoglienza in aeroporto"],
        ),
        "pickup-sign-etiquette": (
            "Mestiere dello chauffeur",
            ["galateo del cartello di accoglienza", "accoglienza in aeroporto", "accoglienza del passeggero", "prima impressione"],
        ),
    },
    "ru": {
        "best-apps-for-airport-chauffeurs-2026": (
            "Инструменты шофёра",
            ["приложения для шофёров", "встреча в аэропорту", "услуги с водителем", "отслеживание рейсов", "навигация"],
        ),
        "chauffeur-professionalism": (
            "Мастерство шофёра",
            ["профессионализм шофёра", "клиентский опыт", "услуги с водителем", "встреча в аэропорту"],
        ),
        "pickup-sign-etiquette": (
            "Мастерство шофёра",
            ["этикет таблички встречи", "встреча в аэропорту", "приветствие пассажира", "первое впечатление"],
        ),
    },
}

SECTION_RE = re.compile(
    r'<meta property="article:section" content="([^"]*)">'
)
TAG_RE = re.compile(
    r'<meta property="article:tag" content="([^"]*)">'
)
TAG_BLOCK_RE = re.compile(
    r'(?:[ \t]*<meta property="article:tag" content="[^"]*">\s*\n)+',
)


def render_block(section: str, tags: list[str], indent: str) -> str:
    lines = [f'{indent}<meta property="article:section" content="{section}">']
    for t in tags:
        lines.append(f'{indent}<meta property="article:tag" content="{t}">')
    return "\n".join(lines) + "\n"


def process_file(path: Path, locale: str, slug: str) -> str:
    text = path.read_text(encoding="utf-8")
    target_section, target_tags = I18N[locale][slug]
    en_section, en_tags = EN[slug]

    section_m = SECTION_RE.search(text)
    if not section_m:
        return "no-section"

    current_section = section_m.group(1)
    current_tags = TAG_RE.findall(text)

    # Idempotency: if section already matches target, skip
    if current_section == target_section and current_tags == target_tags:
        return "already-translated"

    # Safety: only translate if the current state is the known English baseline.
    # If it's something else, refuse (avoid clobbering manual edits).
    if current_section != en_section or current_tags != en_tags:
        return f"unexpected-state(section={current_section!r}, tags={current_tags!r})"

    # Detect indent from the section line
    line_start = text.rfind("\n", 0, section_m.start()) + 1
    indent = text[line_start:section_m.start()]

    # Replace section line
    new_section_line = f'{indent}<meta property="article:section" content="{target_section}">'
    text = text[:line_start] + new_section_line + text[section_m.end():]

    # Replace contiguous block of tag lines (the tags are emitted directly after section)
    new_tag_block = "".join(
        f'{indent}<meta property="article:tag" content="{t}">\n' for t in target_tags
    )

    # Find the tag block immediately after the new section line
    after_section_pos = text.find("\n", line_start + len(new_section_line)) + 1
    # Find end of contiguous tag lines
    m = re.match(
        r'(?:' + re.escape(indent) + r'<meta property="article:tag" content="[^"]*">\n)+',
        text[after_section_pos:],
    )
    if not m:
        return "no-tag-block"

    text = text[:after_section_pos] + new_tag_block + text[after_section_pos + m.end():]

    path.write_text(text, encoding="utf-8")
    return "translated"


def main() -> int:
    total = ok = skipped = failed = 0
    for locale, slugs in I18N.items():
        for slug in slugs:
            path = REPO / locale / "blog" / slug / "index.html"
            total += 1
            if not path.is_file():
                print(f"  MISS  {path}")
                failed += 1
                continue
            status = process_file(path, locale, slug)
            tag = "OK   " if status == "translated" else ("SKIP " if status == "already-translated" else "WARN ")
            print(f"  {tag} {locale}/{slug}: {status}")
            if status == "translated":
                ok += 1
            elif status == "already-translated":
                skipped += 1
            else:
                failed += 1
    print(f"\nDone. translated={ok} already={skipped} failed={failed} total={total}")
    return 0 if failed == 0 else 1


if __name__ == "__main__":
    sys.exit(main())
