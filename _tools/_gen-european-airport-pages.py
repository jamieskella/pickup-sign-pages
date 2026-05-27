#!/usr/bin/env python3
"""
Generate 10 new European airport pickup-sign pages.

Each page follows the same template as the existing airports (e.g. dublin/, madrid-barajas/),
with primary-sourced IATA + ICAO codes, GeoCoordinates, and real terminal layout details
verified from Wikipedia airport infoboxes and official airport sites.

Usage:
    python3 _tools/_gen-european-airport-pages.py
"""
from __future__ import annotations
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
AIRPORTS_DIR = ROOT / "airport-pickup-sign"

# Primary-sourced data. Coordinates from Wikipedia airport infoboxes.
# Terminal layouts verified against official airport sites (turkishairlines.com/istanbul-airport,
# sabihagokcen.aero, schiphol.nl, parisaeroport.fr, frankfurt-airport.com, munich-airport.com,
# lotnisko-chopina.pl, aia.gr, prg.aero, cph.dk) and Wikipedia route tables.
AIRPORTS = [
    {
        "slug": "istanbul",
        "name": "Istanbul Airport",
        "iata": "IST",
        "icao": "LTFM",
        "city": "Istanbul",
        "country_code": "TR",
        "lat": 41.26222,
        "lon": 28.72778,
        # Hero second-line accent — keep concise so the heading fits the existing layout.
        "hero_subtitle": "Free pickup sign app for chauffeurs and drivers meeting passengers at Istanbul Airport.",
        "where_para": (
            "Istanbul Airport (IST) is on the European side of Istanbul in the Arnavutköy district, "
            "about 35 km north-west of the city centre. The airport operates a single passenger "
            "terminal building, currently the second-busiest in Europe. Chauffeurs meet passengers "
            "in the arrivals hall on the ground floor after passport control and baggage reclaim. "
            "Meeting points sit by the international and domestic arrivals exits; the short-term "
            "car park P1 is the easiest place to wait, a short covered walk from the kerb."
        ),
        "tips": [
            ("Single terminal, two arrivals halls",
             "Domestic and international arrivals share the same building but exit through "
             "different doors. Confirm the flight type when arranging the meet."),
            ("Hub for long-haul transfers",
             "Many transfer passengers continue without clearing immigration. If the client is "
             "transferring rather than arriving in Istanbul, they will not appear in the arrivals hall."),
            ("Turkish names with diacritics",
             "Pre-load names with Turkish characters (ç, ğ, ı, İ, ö, ş, ü) correctly. A digital "
             "sign renders them cleanly where a hand-written one often does not."),
        ],
        "use_cases": [
            ("Long-haul transfer passengers",
             "Turkish Airlines connections from Asia or the Americas. Chauffeur in the arrivals "
             "hall with the name on a tablet after customs."),
            ("Business arrivals from Europe",
             "Short-haul European arrivals. Quick meet in the arrivals hall, straight to the "
             "short-term car park."),
            ("Group transfers from cruise season",
             "Multi-driver fleet meeting a tour group, names colour-coded across drivers via the "
             "optional Colour Themes upgrade."),
        ],
        "faq_extras": [
            ("How far is Istanbul Airport from the city?",
             "Around 35 km north-west of central Istanbul. Travel time is 45-60 minutes by car "
             "outside peak traffic and can stretch beyond 90 minutes during rush hour."),
        ],
        "cross_links": [("/tr/", "tr", "PickUp Sign for Turkish chauffeurs")],
    },
    {
        "slug": "istanbul-sabiha-gokcen",
        "name": "Sabiha Gökçen International Airport",
        "iata": "SAW",
        "icao": "LTFJ",
        "city": "Istanbul",
        "country_code": "TR",
        "lat": 40.89861,
        "lon": 29.30917,
        "hero_subtitle": "Free pickup sign app for chauffeurs and drivers meeting passengers at Istanbul Sabiha Gökçen.",
        "where_para": (
            "Sabiha Gökçen International Airport (SAW) is on the Asian side of Istanbul, about "
            "32 km south-east of the city centre. It is Istanbul's secondary airport and the "
            "operating base for Pegasus Airlines and AJet. Domestic and international flights "
            "operate from a single terminal under one roof. Chauffeurs meet arriving passengers "
            "in the arrivals hall on the ground floor after customs."
        ),
        "tips": [
            ("Asian-side location",
             "SAW is on the Asian side of the Bosporus. Travel to European-side hotels can take "
             "60-90 minutes via the second Bosporus bridge in normal traffic."),
            ("Low-cost terminal flow",
             "Pegasus dominates the airport, so peak loads cluster around their wave departures "
             "and arrivals. Build buffer time around early morning and late evening peaks."),
            ("Single arrivals exit",
             "Domestic and international arrivals merge before the meeting hall, which keeps "
             "wayfinding simple compared to multi-terminal hubs."),
        ],
        "use_cases": [
            ("Pegasus arrivals from Europe",
             "Short-haul European arrival on Pegasus or AJet. Chauffeur in the arrivals hall "
             "with the name on a tablet."),
            ("Domestic arrivals from Ankara or Izmir",
             "Same building, single exit. Quick meet straight to the car park."),
            ("Late-night holiday transfers",
             "Family group landing after midnight. Brightest possible name display in the "
             "arrivals hall avoids missed handshakes."),
        ],
        "faq_extras": [
            ("Which side of Istanbul is Sabiha Gökçen on?",
             "The Asian side, in Pendik district. Drivers heading to European-side destinations "
             "should plan for 60-90 minutes via the second Bosporus bridge."),
        ],
        "cross_links": [("/tr/", "tr", "PickUp Sign for Turkish chauffeurs")],
    },
    {
        "slug": "amsterdam-schiphol",
        "name": "Amsterdam Airport Schiphol",
        "iata": "AMS",
        "icao": "EHAM",
        "city": "Amsterdam",
        "country_code": "NL",
        "lat": 52.30806,
        "lon": 4.76417,
        "hero_subtitle": "Free pickup sign app for chauffeurs and drivers meeting passengers at Amsterdam Schiphol.",
        "where_para": (
            "Amsterdam Airport Schiphol (AMS) is 9 km south-west of central Amsterdam in the "
            "Haarlemmermeer municipality. The airport operates a single terminal building split "
            "into Arrivals Halls 1, 2, 3, and 4, with a sheltered Schiphol Plaza linking them. "
            "Chauffeurs meet passengers at the Meeting Point at the end of each arrivals hall, "
            "or in Schiphol Plaza for a more spacious wait."
        ),
        "tips": [
            ("Four arrivals halls under one roof",
             "Arrivals Halls 1, 2, 3, and 4 each serve different airlines. Confirm which hall "
             "the client is exiting before driving."),
            ("Schiphol Plaza for longer waits",
             "Schiphol Plaza connects all four halls and the train station. Cafés and benches "
             "make it the natural waiting area when flights are delayed."),
            ("P1 short-stay is closest",
             "P1 short-stay car park is a 2-3 minute covered walk to any arrivals hall. Avoid "
             "the kerbside set-down, which moves traffic quickly."),
        ],
        "use_cases": [
            ("KLM long-haul arrivals",
             "Long-haul SkyTeam arrival, typically Arrivals 3 or 4. Chauffeur waits with the "
             "name on a tablet after customs."),
            ("Short-haul European, Arrivals 1 or 2",
             "European short-haul, often easyJet or Transavia. Quick meet, straight to P1."),
            ("Business arrivals, dedicated driver",
             "Single executive arriving from London or Paris. Tablet held in the arrivals hall, "
             "phone ready for the driver."),
        ],
        "faq_extras": [
            ("Where is the Meeting Point at Schiphol?",
             "Each of the four arrivals halls has its own Meeting Point at the hall exit. "
             "Schiphol Plaza, which connects all halls and the train station, is the natural "
             "fallback when meeting clients with longer waits."),
        ],
        "cross_links": [("/nl/", "nl", "PickUp Sign for Dutch chauffeurs")],
    },
    {
        "slug": "paris-charles-de-gaulle",
        "name": "Paris Charles de Gaulle Airport",
        "iata": "CDG",
        "icao": "LFPG",
        "city": "Roissy-en-France",
        "country_code": "FR",
        "lat": 49.00972,
        "lon": 2.54778,
        "hero_subtitle": "Free pickup sign app for chauffeurs and drivers meeting passengers at Paris Charles de Gaulle.",
        "where_para": (
            "Paris Charles de Gaulle (CDG) is 25 km north-east of central Paris in Roissy-en-France. "
            "The airport has three terminal complexes: Terminal 1 (Star Alliance and other carriers), "
            "Terminal 2 (split into sub-terminals 2A through 2G, dominated by Air France and SkyTeam), "
            "and Terminal 3 (charter and low-cost). The complexes are not connected on foot; the "
            "free CDGVAL shuttle links them. Chauffeurs meet passengers in the arrivals hall of "
            "the specific sub-terminal the flight lands at."
        ),
        "tips": [
            ("Confirm the sub-terminal, not just the terminal",
             "A flight to 'Terminal 2' is meaningless. 2E and 2G are 800 metres apart and reached "
             "by separate shuttles. Always confirm the sub-terminal from the boarding pass."),
            ("Morning bank is the worst window",
             "Transatlantic flights cluster between 06:00 and 09:00. Passport control can stretch "
             "to 60-90 minutes, so build buffer around early-morning meets."),
            ("Short-stay parks are closest",
             "Each sub-terminal has a short-stay car park within a few minutes' walk. The TGV "
             "station between 2C/D and 2E/F is a useful landmark for the central sub-terminals."),
        ],
        "use_cases": [
            ("Air France long-haul, Terminal 2E or 2F",
             "Long-haul SkyTeam arrival. Chauffeur in the 2E or 2F arrivals hall with the name "
             "on a tablet after customs."),
            ("Star Alliance arrival, Terminal 1",
             "Lufthansa, United, or Turkish Airlines arrival into the circular Terminal 1. Meet "
             "in the arrivals hall on the ground floor."),
            ("Low-cost arrivals, Terminal 3",
             "Vueling or Norse Atlantic arrival into Terminal 3. Short walk to the kerb."),
        ],
        "faq_extras": [
            ("How many terminals does Charles de Gaulle have?",
             "Three: Terminal 1, Terminal 2 (with sub-terminals 2A through 2G), and Terminal 3. "
             "The CDGVAL free shuttle connects all three. Always confirm the specific sub-terminal "
             "in Terminal 2 from the boarding pass before driving."),
        ],
        "cross_links": [("/fr-fr/", "fr-FR", "PickUp Sign for French chauffeurs")],
    },
    {
        "slug": "frankfurt",
        "name": "Frankfurt Airport",
        "iata": "FRA",
        "icao": "EDDF",
        "city": "Frankfurt",
        "country_code": "DE",
        "lat": 50.03333,
        "lon": 8.57056,
        "hero_subtitle": "Free pickup sign app for chauffeurs and drivers meeting passengers at Frankfurt Airport.",
        "where_para": (
            "Frankfurt Airport (FRA) is 12 km south-west of central Frankfurt at the Frankfurter "
            "Kreuz autobahn interchange. The airport has two terminals: Terminal 1 (Lufthansa hub "
            "and Star Alliance partners) and Terminal 2 (Oneworld and most other airlines). The "
            "terminals are connected by the free Sky Line people-mover. Chauffeurs meet arriving "
            "passengers in the arrivals halls A, B, C (Terminal 1) or D, E (Terminal 2)."
        ),
        "tips": [
            ("Lufthansa hub means Terminal 1",
             "Most Lufthansa and Star Alliance flights arrive at Terminal 1. Sub-terminals A, B, "
             "and C each have their own arrivals hall."),
            ("Sky Line for inter-terminal transfers",
             "The free Sky Line people-mover runs between Terminal 1 and Terminal 2. Plan an "
             "extra 10-15 minutes if a client transfers from one to the other."),
            ("Short-stay P4 and P9",
             "P4 (Terminal 1) and P9 (Terminal 2) are the closest short-stay car parks. Both are "
             "free for the first 10 minutes."),
        ],
        "use_cases": [
            ("Lufthansa long-haul, Terminal 1",
             "Transatlantic or Asian long-haul on Lufthansa. Chauffeur in Hall A, B, or C with "
             "the name on a tablet."),
            ("Oneworld arrival, Terminal 2",
             "British Airways, American, or Iberia arrival. Meet in Hall D or E."),
            ("Business charter transfer",
             "Small-group transfer for a corporate visit. Names colour-coded across drivers "
             "via the optional Colour Themes upgrade."),
        ],
        "faq_extras": [
            ("How are Frankfurt's terminals connected?",
             "The free Sky Line people-mover runs between Terminal 1 and Terminal 2. The journey "
             "takes around 3 minutes; plan an extra 10-15 minutes for clients transferring between "
             "terminals."),
        ],
        "cross_links": [("/de-de/", "de-DE", "PickUp Sign for German chauffeurs")],
    },
    {
        "slug": "munich",
        "name": "Munich Airport",
        "iata": "MUC",
        "icao": "EDDM",
        "city": "Munich",
        "country_code": "DE",
        "lat": 48.35389,
        "lon": 11.78611,
        "hero_subtitle": "Free pickup sign app for chauffeurs and drivers meeting passengers at Munich Airport.",
        "where_para": (
            "Munich Airport (MUC) is 28.5 km north-east of central Munich near Freising. The "
            "airport has two terminals connected by the airside MAC (Munich Airport Center), "
            "with Terminal 1 used by Oneworld and most non-Star carriers, and Terminal 2 used by "
            "Lufthansa and Star Alliance partners. Chauffeurs meet arriving passengers in the "
            "arrivals areas on the ground floor of each terminal."
        ),
        "tips": [
            ("Terminal 2 for Lufthansa",
             "Lufthansa and Star Alliance partners cluster at Terminal 2. Confirm the terminal "
             "before driving rather than at the kerb."),
            ("MAC connects the two terminals",
             "The Munich Airport Center sits between the terminals with shops, cafés, and a "
             "covered waiting area. Useful for longer waits in poor weather."),
            ("Terminal 1, Module A driveway closure",
             "Renovation has closed the Terminal 1 Module A and B driveways at Level 4 from "
             "July 2025 into spring 2026. Follow signs to use P1, Level 3 instead."),
        ],
        "use_cases": [
            ("Lufthansa long-haul, Terminal 2",
             "Long-haul Star Alliance arrival on Lufthansa. Chauffeur in the Terminal 2 arrivals "
             "area with the name on a tablet."),
            ("British Airways short-haul, Terminal 1",
             "Short-haul European arrival on Oneworld or non-aligned carriers. Quick meet in "
             "Terminal 1 arrivals."),
            ("Business arrival from Frankfurt",
             "Short domestic transfer. Tablet held in the arrivals area; phone ready for the driver."),
        ],
        "faq_extras": [
            ("Are Munich's two terminals connected?",
             "Yes. The airside MAC (Munich Airport Center) connects Terminal 1 and Terminal 2 "
             "and houses shops, cafés, and a covered seating area. From landside, signs direct "
             "drivers between the two terminal driveways."),
        ],
        "cross_links": [("/de-de/", "de-DE", "PickUp Sign for German chauffeurs")],
    },
    {
        "slug": "warsaw-chopin",
        "name": "Warsaw Chopin Airport",
        "iata": "WAW",
        "icao": "EPWA",
        "city": "Warsaw",
        "country_code": "PL",
        "lat": 52.16583,
        "lon": 20.96722,
        "hero_subtitle": "Free pickup sign app for chauffeurs and drivers meeting passengers at Warsaw Chopin.",
        "where_para": (
            "Warsaw Chopin Airport (WAW) is in the Włochy district about 10 km south-west of "
            "central Warsaw. The airport has a single passenger building, Terminal A, with two "
            "arrivals exits: Exit 1 (next to baggage carousel 7) and Exit 2 (next to baggage "
            "carousel 3). Chauffeurs meet passengers at either exit or at the central Meeting "
            "Point on the ground floor."
        ),
        "tips": [
            ("Two arrivals exits, one terminal",
             "Exit 1 and Exit 2 are both inside Terminal A and easily walked between landside. "
             "Confirm which one the client is using when they reach baggage reclaim."),
            ("LOT hub for Central Europe",
             "WAW is LOT Polish Airlines' main hub. Long-haul transatlantic flights from Chicago, "
             "New York, and Los Angeles cluster in the early morning."),
            ("Polish-language names",
             "Pre-load names with Polish characters (ą, ć, ę, ł, ń, ó, ś, ź, ż) correctly. A "
             "digital sign renders them cleanly where a hand-written one often does not."),
        ],
        "use_cases": [
            ("LOT long-haul transatlantic",
             "Morning arrival from Chicago, New York, or Los Angeles. Chauffeur in the arrivals "
             "hall with the name on a tablet after customs."),
            ("European short-haul, Ryanair or Wizz",
             "Short-haul European arrival from London, Berlin, or Dublin. Quick meet at Exit 1 "
             "or Exit 2."),
            ("Business arrival from Frankfurt or Vienna",
             "Single executive arrival on Lufthansa or Austrian. Tablet held in arrivals."),
        ],
        "faq_extras": [
            ("Where is the Meeting Point at Warsaw Chopin?",
             "Terminal A has two arrivals exits, Exit 1 (near baggage carousel 7) and Exit 2 "
             "(near baggage carousel 3), and a central Meeting Point on the ground floor. All "
             "three are easily walked between landside."),
        ],
        "cross_links": [("/pl/", "pl", "PickUp Sign for Polish chauffeurs")],
    },
    {
        "slug": "athens",
        "name": "Athens International Airport",
        "iata": "ATH",
        "icao": "LGAV",
        "city": "Spata",
        "country_code": "GR",
        "lat": 37.93639,
        "lon": 23.94722,
        "hero_subtitle": "Free pickup sign app for chauffeurs and drivers meeting passengers at Athens International.",
        "where_para": (
            "Athens International Airport Eleftherios Venizelos (ATH) is 20 km east of central "
            "Athens in Spata. The airport has a main terminal and a satellite terminal connected "
            "by an underground link with moving walkways. The satellite handles some long-haul "
            "and additional short-haul gates. Chauffeurs meet passengers in the arrivals hall of "
            "the main terminal on the ground floor; all arriving passengers reclaim baggage and "
            "exit through the main terminal."
        ),
        "tips": [
            ("All arrivals exit through the main terminal",
             "Even flights using the satellite gates clear immigration and reclaim baggage in "
             "the main terminal. The arrivals hall is on the ground floor."),
            ("Schengen vs non-Schengen",
             "Schengen arrivals skip passport control entirely. Non-Schengen arrivals (UK, US, "
             "Turkey, others) clear immigration first. Both routes finish at the same arrivals exit."),
            ("Short-term car park near arrivals",
             "The short-term car park sits opposite the arrivals exit, a 2-3 minute covered walk. "
             "Drop-off and pickup kerb is set-down only."),
        ],
        "use_cases": [
            ("Long-haul intercontinental arrivals",
             "Emirates, Qatar, or American Airlines arrival. Chauffeur in the arrivals hall with "
             "the name on a tablet after customs."),
            ("Aegean short-haul Schengen",
             "Aegean from Rome, Madrid, or Paris. Quick meet at the arrivals exit, no immigration."),
            ("Cruise season group transfers",
             "Multi-driver fleet meeting a group continuing to Piraeus port. Names colour-coded "
             "across drivers via the optional Colour Themes upgrade."),
        ],
        "faq_extras": [
            ("Do all flights arrive in the same terminal?",
             "Yes. Athens has a main terminal and a satellite terminal connected by an underground "
             "link, but immigration, baggage reclaim, and the arrivals exit are all in the main "
             "terminal regardless of which gate the flight uses."),
        ],
        "cross_links": [("/el/", "el", "PickUp Sign for Greek chauffeurs")],
    },
    {
        "slug": "prague-vaclav-havel",
        "name": "Václav Havel Airport Prague",
        "iata": "PRG",
        "icao": "LKPR",
        "city": "Prague",
        "country_code": "CZ",
        "lat": 50.1018,
        "lon": 14.2632,
        "hero_subtitle": "Free pickup sign app for chauffeurs and drivers meeting passengers at Václav Havel Airport.",
        "where_para": (
            "Václav Havel Airport Prague (PRG) is 12 km west of central Prague in the Ruzyně "
            "area. The airport has two passenger terminals: Terminal 1 for non-Schengen flights "
            "(UK, US, long-haul) and Terminal 2 for Schengen flights. The terminals share a "
            "connected forecourt; chauffeurs meet passengers in the arrivals hall of the relevant "
            "terminal on the ground floor."
        ),
        "tips": [
            ("Schengen vs non-Schengen splits the terminals",
             "Terminal 1 handles non-Schengen arrivals (UK, US, Turkey, long-haul); Terminal 2 "
             "handles Schengen arrivals. Confirm the terminal from the boarding pass."),
            ("Single forecourt for both terminals",
             "Terminals 1 and 2 share one external road and adjacent car parks. Walking between "
             "the two arrivals halls takes about 3-5 minutes landside."),
            ("Czech-language names",
             "Pre-load names with Czech characters (á, č, ď, é, ě, í, ň, ó, ř, š, ť, ú, ů, ý, ž) "
             "correctly. A digital sign renders them cleanly where a hand-written one often does not."),
        ],
        "use_cases": [
            ("Long-haul arrival, Terminal 1",
             "Korean Air, Delta, or Emirates arrival. Chauffeur in the Terminal 1 arrivals hall "
             "with the name on a tablet after customs."),
            ("European Schengen, Terminal 2",
             "Lufthansa, Austrian, or KLM from a Schengen origin. Quick meet at Terminal 2 arrivals."),
            ("Business arrival from Vienna or Frankfurt",
             "Short Schengen hop. Tablet held in Terminal 2 arrivals; phone ready for the driver."),
        ],
        "faq_extras": [
            ("Which terminal do non-Schengen flights arrive at?",
             "Terminal 1. Non-Schengen flights (UK, US, Turkey, and long-haul intercontinental) "
             "clear immigration at Terminal 1. Schengen flights (most European routes) arrive at "
             "Terminal 2 with no immigration check."),
        ],
        "cross_links": [("/cs/", "cs", "PickUp Sign for Czech chauffeurs")],
    },
    {
        "slug": "copenhagen-kastrup",
        "name": "Copenhagen Airport",
        "iata": "CPH",
        "icao": "EKCH",
        "city": "Kastrup",
        "country_code": "DK",
        "lat": 55.61806,
        "lon": 12.65611,
        "hero_subtitle": "Free pickup sign app for chauffeurs and drivers meeting passengers at Copenhagen Airport.",
        "where_para": (
            "Copenhagen Airport (CPH), also known as Kastrup, is 8 km south-east of central "
            "Copenhagen on the island of Amager. The airport operates three terminals: Terminal 1 "
            "for domestic flights, Terminal 2 for Schengen arrivals, and Terminal 3 for non-Schengen "
            "and long-haul arrivals. Chauffeurs meet passengers in the arrivals area on the ground "
            "floor of the relevant terminal."
        ),
        "tips": [
            ("Terminal 3 for non-Schengen",
             "All long-haul, UK, US, and other non-Schengen arrivals exit through Terminal 3. "
             "This is the most common terminal for chauffeur work."),
            ("Terminal 2 for Schengen",
             "Schengen flights bypass immigration entirely and exit through Terminal 2. The two "
             "arrivals areas are a 2-3 minute walk apart."),
            ("Short-term P4 closest to arrivals",
             "The P4 short-term car park sits directly opposite Terminal 3 arrivals. Free for "
             "the first 8 minutes."),
        ],
        "use_cases": [
            ("SAS long-haul, Terminal 3",
             "Transatlantic or Asian arrival on SAS. Chauffeur in the Terminal 3 arrivals area "
             "with the name on a tablet after customs."),
            ("Schengen short-haul, Terminal 2",
             "Lufthansa, KLM, or Norwegian from a Schengen origin. Quick meet at Terminal 2."),
            ("Cross-bridge transfer to Malmö",
             "Single executive heading to Malmö via the Øresund Bridge. Tablet held in arrivals."),
        ],
        "faq_extras": [
            ("Which terminal handles long-haul flights?",
             "Terminal 3. All non-Schengen arrivals (UK, US, long-haul Asia, Middle East) clear "
             "immigration and exit through Terminal 3. Schengen arrivals exit through Terminal 2, "
             "a 2-3 minute walk away."),
        ],
        "cross_links": [("/da/", "da", "PickUp Sign for Danish chauffeurs"),
                         ("/no/", "no", "PickUp Sign for Norwegian chauffeurs")],
    },
]


def render_jsonld_place(a):
    """Build the Place schema. Uses schema:Airport subclass per discovery skill."""
    return {
        "@context": "https://schema.org",
        "@type": "WebPage",
        "name": f"PickUp Sign at {a['name']}",
        "url": f"https://pick-up-sign.com/airport-pickup-sign/{a['slug']}/",
        "inLanguage": "en",
        "isPartOf": {"@type": "WebSite", "url": "https://pick-up-sign.com/", "name": "PickUp Sign"},
        "about": {
            "@context": "https://schema.org",
            "@type": "Airport",
            "name": a["name"],
            "iataCode": a["iata"],
            "icaoCode": a["icao"],
            "address": {
                "@type": "PostalAddress",
                "addressLocality": a["city"],
                "addressCountry": a["country_code"],
            },
            "geo": {
                "@type": "GeoCoordinates",
                "latitude": a["lat"],
                "longitude": a["lon"],
            },
        },
        "description": a["hero_subtitle"],
    }


def render_breadcrumb(a):
    return {
        "@context": "https://schema.org",
        "@type": "BreadcrumbList",
        "itemListElement": [
            {"@type": "ListItem", "position": 1, "name": "PickUp Sign", "item": "https://pick-up-sign.com/"},
            {"@type": "ListItem", "position": 2, "name": "Airport pickup sign", "item": "https://pick-up-sign.com/airport-pickup-sign/"},
            {"@type": "ListItem", "position": 3, "name": a["name"], "item": f"https://pick-up-sign.com/airport-pickup-sign/{a['slug']}/"},
        ],
    }


def render_faq(a):
    main_q = f"Where do chauffeurs meet passengers at {a['name']}?"
    main_a = a["where_para"]
    questions = [
        {"q": main_q, "a": main_a},
        {"q": "Is PickUp Sign free to use?",
         "a": "Yes. The app is free forever on iPhone, iPad, and Android. No ads, no trials. Optional Colour Themes upgrade is US$0.99/year for premium background colours."},
        {"q": "Does it work without internet at the airport?",
         "a": "Yes. The app runs entirely offline. No mobile data, no Wi-Fi required."},
        {"q": "Will the screen stay awake while I hold it up?",
         "a": "Yes. PickUp Sign keeps the screen on at maximum brightness automatically while a name is displayed."},
    ]
    for q, ans in a.get("faq_extras", []):
        questions.append({"q": q, "a": ans})
    return {
        "@context": "https://schema.org",
        "@type": "FAQPage",
        "mainEntity": [
            {"@type": "Question", "name": x["q"],
             "acceptedAnswer": {"@type": "Answer", "text": x["a"]}}
            for x in questions
        ],
    }


def heading_with_break(name):
    """
    Format the heading so the airport name wraps naturally onto the accent line.
    Pattern (matching existing pages like dublin/, madrid-barajas/):
    'PickUp Sign at<br><span class="hero__heading--accent">{name}<br>({iata}).</span>'
    The {name} is allowed to wrap as needed by viewport, but for very long names we keep one line.
    """
    return name


TITLE_TMPL = "Pickup Sign at {name} ({iata}) | Free Chauffeur App | PickUp Sign"
DESC_TMPL = "Free pickup sign app for chauffeurs and drivers meeting passengers at {name}."


def page_html(a):
    title = TITLE_TMPL.format(name=a["name"], iata=a["iata"])
    desc = DESC_TMPL.format(name=a["name"])
    canonical = f"https://pick-up-sign.com/airport-pickup-sign/{a['slug']}/"
    place_jsonld = json.dumps(render_jsonld_place(a), ensure_ascii=False, separators=(",", ":"))
    breadcrumb_jsonld = json.dumps(render_breadcrumb(a), ensure_ascii=False, separators=(",", ":"))
    faq_jsonld = json.dumps(render_faq(a), ensure_ascii=False, separators=(",", ":"))

    tips_html = "\n          ".join(
        f'<div class="feature-card">\n            <h3 class="feature-card__title">{t[0]}</h3>\n            <p class="feature-card__desc">{t[1]}</p>\n          </div>'
        for t in a["tips"]
    )
    use_cases_html = "\n          ".join(
        f'<div class="use-case">\n            <h3 class="use-case__title">{u[0]}</h3>\n            <p class="use-case__desc">{u[1]}</p>\n          </div>'
        for u in a["use_cases"]
    )

    # FAQ HTML — mirror JSON-LD so on-page content matches schema
    faq_items_html = []
    faq_items_html.append(
        f'<details class="faq__item">\n            <summary class="faq__question">Where do chauffeurs meet passengers at {a["name"]}?</summary>\n            <div class="faq__answer"><p>{a["where_para"]}</p></div>\n          </details>'
    )
    faq_items_html.append(
        '<details class="faq__item">\n            <summary class="faq__question">Is PickUp Sign free to use?</summary>\n            <div class="faq__answer"><p>Yes. The app is free forever on iPhone, iPad, and Android. No ads, no trials. Optional Colour Themes upgrade is US$0.99/year for premium background colours.</p></div>\n          </details>'
    )
    faq_items_html.append(
        '<details class="faq__item">\n            <summary class="faq__question">Does it work without internet at the airport?</summary>\n            <div class="faq__answer"><p>Yes. The app runs entirely offline. No mobile data, no Wi-Fi required.</p></div>\n          </details>'
    )
    faq_items_html.append(
        '<details class="faq__item">\n            <summary class="faq__question">Will the screen stay awake while I hold it up?</summary>\n            <div class="faq__answer"><p>Yes. PickUp Sign keeps the screen on at maximum brightness automatically while a name is displayed.</p></div>\n          </details>'
    )
    for q, ans in a.get("faq_extras", []):
        faq_items_html.append(
            f'<details class="faq__item">\n            <summary class="faq__question">{q}</summary>\n            <div class="faq__answer"><p>{ans}</p></div>\n          </details>'
        )
    faq_html = "\n          ".join(faq_items_html)

    cross_links_html = "<br>".join(
        f'<a href="{path}" hreflang="{lang}" class="text-accent">{label}</a>'
        for path, lang, label in a.get("cross_links", [])
    )
    cross_links_section = (
        f'    <section class="features cross-links">\n      <div class="container container--narrow">\n        <p class="hero__sub hero__sub--center">{cross_links_html}</p>\n      </div>\n    </section>\n'
        if cross_links_html else ""
    )

    return f"""<!DOCTYPE html>
<html lang="en" data-theme="dark">
<head>
  <title>{title}</title>
  <meta name="description" content="{desc}">
  <link rel="canonical" href="{canonical}">
  <link rel="alternate" href="{canonical}" hreflang="en">
  <link rel="alternate" href="https://pick-up-sign.com/" hreflang="x-default">

  <meta property="og:type" content="website">
  <meta property="og:title" content="{title}">
  <meta property="og:description" content="{desc}">
  <meta property="og:url" content="{canonical}">
  <meta property="og:image" content="https://pick-up-sign.com/og-image-v2.png">
  <meta property="og:image:alt" content="PickUp Sign: full-screen airport pickup name display">
  <meta property="og:locale" content="en_GB">

  <meta name="twitter:card" content="summary_large_image">
  <meta name="twitter:title" content="{title}">
  <meta name="twitter:description" content="{desc}">
  <meta name="twitter:image" content="https://pick-up-sign.com/og-image-v2.png">

  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0, viewport-fit=cover">
  <meta name="theme-color" content="#0A0A0A">
  <meta name="color-scheme" content="dark">
  <link rel="icon" type="image/svg+xml" href="/favicon.svg">
  <link rel="apple-touch-icon" href="/apple-touch-icon.png">
  <link rel="manifest" href="/site.webmanifest">
  <link rel="preconnect" href="https://fonts.googleapis.com">
  <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
  <link href="https://api.fontshare.com/v2/css?f[]=general-sans@400,500,600,700&display=swap" rel="stylesheet">
  <link rel="stylesheet" href="/base.css">
  <link rel="stylesheet" href="/style.css">

  <script type="application/ld+json">{place_jsonld}</script>
  <script type="application/ld+json">{breadcrumb_jsonld}</script>
  <script type="application/ld+json">{faq_jsonld}</script>
</head>
<body>
  <header class="header" id="header">
    <div class="header__inner container">
      <a href="/" class="header__logo" aria-label="PickUp Sign home">
        <img src="/app-icon.png" alt="PickUp Sign" width="32" height="32" style="border-radius:7px;">
        <span class="header__wordmark">PickUp Sign</span>
      </a>
      <nav class="header__nav" aria-label="Main navigation">
        <a href="/#features" class="header__link">Features</a>
        <a href="/#colours" class="header__link">Colours</a>
        <a href="/#faq" class="header__link">FAQ</a>
      </nav>
      
      <button class="header__menu-btn" aria-label="Open menu" aria-expanded="false">
        <svg width="24" height="24" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2">
          <line x1="3" y1="6" x2="21" y2="6"/>
          <line x1="3" y1="12" x2="21" y2="12"/>
          <line x1="3" y1="18" x2="21" y2="18"/>
        </svg>
      </button>
    </div>
    <div class="header__mobile-nav" id="mobileNav" hidden>
      <a href="/#features" class="header__mobile-link">Features</a>
      <a href="/#colours" class="header__mobile-link">Colours</a>
      <a href="/#faq" class="header__mobile-link">FAQ</a>
      <a href="https://apps.apple.com/app/pickup-sign/id6762237559" target="_blank" rel="noopener noreferrer" class="header__mobile-link header__mobile-link--cta">Download on App Store</a>
    </div>
  </header>

  <main id="main">
    <section class="hero" aria-labelledby="hero-heading">
      <div class="hero__inner container">
        <div class="hero__content">
          <h1 id="hero-heading" class="hero__heading">
            PickUp Sign at<br><span class="hero__heading--accent">{a['name']}<br>({a['iata']}).</span>
          </h1>
          <p class="hero__sub">{a['hero_subtitle']}</p>
          <div class="hero__actions">
            <a href="https://apps.apple.com/app/pickup-sign/id6762237559" target="_blank" rel="noopener noreferrer" class="app-badge app-badge--ios" aria-label="Download on the App Store">
              <img src="/app-store-badge.svg" alt="Download on the App Store" height="50">
            </a>
            <a href="https://play.google.com/store/apps/details?id=com.pickupsign.app" target="_blank" rel="noopener noreferrer" class="app-badge app-badge--android" aria-label="Get it on Google Play">
              <img src="/google-play-badge-trimmed.png" alt="Get it on Google Play" height="50">
            </a>
          </div>
        </div>
        <div class="hero__mockups">
          <div class="phone-mockup phone-mockup--landscape">
            <div class="phone-mockup__frame-landscape">
              <div class="phone-mockup__notch-landscape"></div>
              <div class="phone-mockup__screen-landscape" style="background:#000;">
                <span class="phone-mockup__name-landscape" style="color:#fff;">Mr Ryan</span>
              </div>
            </div>
          </div>
        </div>
      </div>
    </section>

    <section class="features">
      <div class="container">
        <h2 class="section-heading">Where chauffeurs meet passengers<br><span class="text-accent">at {a['name']}.</span></h2>
        <p class="hero__sub">{a['where_para']}</p>
      </div>
    </section>

    <section class="features">
      <div class="container">
        <h2 class="section-heading">Practical tips for {a['iata']}.</h2>
        <div class="features__grid">
          {tips_html}
        </div>
      </div>
    </section>

    <section class="use-cases">
      <div class="container">
        <h2 class="section-heading">Common pickup types.</h2>
        <div class="use-cases__grid">
          {use_cases_html}
        </div>
      </div>
    </section>

    <section class="faq" id="faq">
      <div class="container">
        <h2 class="section-heading">Frequently asked.</h2>
        <div class="faq__list reveal">
          {faq_html}
        </div>
      </div>
    </section>

{cross_links_section}    <section class="final-cta">
      <div class="container">
        <div class="final-cta__inner">
          <h2 class="final-cta__heading">Free on the App Store and Google Play.<br>Ready before you reach the kerb.</h2>
          <div class="hero__actions">
            <a href="https://apps.apple.com/app/pickup-sign/id6762237559" target="_blank" rel="noopener noreferrer" class="app-badge app-badge--ios app-badge--large" aria-label="Download on the App Store">
              <img src="/app-store-badge.svg" alt="Download on the App Store" height="50">
            </a>
            <a href="https://play.google.com/store/apps/details?id=com.pickupsign.app" target="_blank" rel="noopener noreferrer" class="app-badge app-badge--android" aria-label="Get it on Google Play">
              <img src="/google-play-badge-trimmed.png" alt="Get it on Google Play" height="50">
            </a>
          </div>
        </div>
      </div>
    </section>
  </main>

  <footer class="footer" role="contentinfo">
    <div class="container">
      <div class="footer__inner">
        <div class="footer__brand">
          <span class="footer__company"><a href="https://skella.com.au/" target="_blank" rel="noopener noreferrer">A Skella &amp; Co Project</a></span>
        </div>
        <nav class="footer__links" aria-label="Footer navigation">
          <a href="/airport-pickup-sign/">Airport guides</a>
          <a href="/blog/">Blog</a>
          <a href="/privacy/" target="_blank" rel="noopener noreferrer">Privacy Policy</a>
          <a href="https://apps.apple.com/app/pickup-sign/id6762237559" target="_blank" rel="noopener noreferrer">App Store</a>
        </nav>
      </div>
      <p class="footer__copy">&copy; <script>document.write(new Date().getFullYear())</script> Skella &amp; Co Pty Ltd</p>
    </div>
  </footer>

  <script src="/app.js" defer></script>
</body>
</html>
"""


def main():
    for a in AIRPORTS:
        out_dir = AIRPORTS_DIR / a["slug"]
        out_dir.mkdir(parents=True, exist_ok=True)
        out_path = out_dir / "index.html"
        out_path.write_text(page_html(a), encoding="utf-8")
        print(f"wrote {out_path.relative_to(ROOT)}")


if __name__ == "__main__":
    main()
