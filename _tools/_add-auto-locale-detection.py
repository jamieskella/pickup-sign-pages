#!/usr/bin/env python3
"""
Add client-side auto-locale detection to the root index.html.

Mirrors what Vercel's i18n middleware does, adapted for GitHub Pages static hosting:
- Inspects navigator.languages on first visit to /
- Redirects to the best-matching locale subdir
- Respects ?nodetect=1 and ?lang=xx URL params (escape hatch + manual override)
- Skips known crawler/bot UAs (Google/Bing index the English root)
- Stores a "redirected" flag in localStorage so it never loops or re-redirects
- Stores a "preferred" flag in localStorage when user manually picks via switcher

Strategy:
1. Runs synchronously in <head> BEFORE first paint, to avoid English flash
2. If hit /, check navigator.languages → best match → window.location.replace(/xx/)
3. If user clicks the language switcher, set ps_locale_pref=manual so future visits
   don't override their choice

Idempotent: re-running detects existing block and skips.
"""
from pathlib import Path

ROOT = Path(__file__).parent.parent
INDEX = ROOT / "index.html"

# Sentinel comment so the script can detect already-patched pages
SENTINEL = "<!-- ps-locale-auto-detect -->"

# Locale match priority — country-variant first (more specific), then language code.
# Order within each tier doesn't matter (we match by token).
# The keys are what we look for in navigator.languages.
# The values are the URL slug.
SUPPORTED = {
    # Country variants (matched first, more specific)
    "en-AU": "en-au", "en-GB": "en-gb", "en-IE": "en-ie", "en-NZ": "en-nz",
    "en-SG": "en-sg", "en-US": "en-us",
    "de-DE": "de-de", "es-ES": "es-es", "fr-FR": "fr-fr", "it-IT": "it-it",
    "ja-JP": "ja-jp",
    # Language-only
    "ar": "ar", "cs": "cs", "da": "da", "de": "de", "el": "el", "es": "es",
    "fr": "fr", "hi": "hi", "hr": "hr", "it": "it", "ja": "ja", "ko": "ko",
    "nl": "nl", "no": "no", "pl": "pl", "pt": "pt", "ru": "ru", "sv": "sv",
    "tr": "tr", "zh": "zh",
    # English aliases — keep root (no redirect needed)
    "en": "",
}

# The script.
# - Synchronous so it runs before paint (no FOUC).
# - Try/catch wrapped — never break the page if localStorage is denied.
# - Use replace() not assign() so we don't pollute back-button history.

SCRIPT = f"""  {SENTINEL}
  <script>
  (function() {{
    try {{
      // Escape hatches
      var qs = window.location.search || '';
      if (qs.indexOf('nodetect=1') !== -1) return;

      // Only run on the root path "/" or "/index.html" — locale pages are explicit intent
      var path = window.location.pathname || '/';
      if (path !== '/' && path !== '/index.html' && path !== '/index') return;

      // Manual override via ?lang=xx
      var langParam = (qs.match(/[?&]lang=([a-zA-Z-]+)/) || [])[1];

      // Skip crawlers (let Google/Bing index the English root cleanly)
      var ua = navigator.userAgent || '';
      if (/bot|crawler|spider|crawling|googlebot|bingbot|yandex|duckduck|baidu|sogou|exabot|facebot|ia_archiver|claudebot|gptbot|perplexitybot|applebot/i.test(ua)) return;

      // If user has manually picked a locale (via switcher), respect it forever
      var pref = null;
      try {{ pref = localStorage.getItem('ps_locale_pref'); }} catch (e) {{}}

      // If we already redirected once this session, don't loop
      var alreadyRedirected = null;
      try {{ alreadyRedirected = sessionStorage.getItem('ps_locale_redirected'); }} catch (e) {{}}
      if (alreadyRedirected === '1' && !langParam) return;

      // Build language preference list
      var prefs = [];
      if (langParam) prefs.push(langParam);
      if (pref && pref !== 'manual-en') prefs.push(pref);
      if (navigator.languages && navigator.languages.length) {{
        for (var i = 0; i < navigator.languages.length; i++) prefs.push(navigator.languages[i]);
      }} else if (navigator.language) {{
        prefs.push(navigator.language);
      }}

      var supported = {{
        // Country variants — order matters here for fallback
        'en-au': 'en-au', 'en-gb': 'en-gb', 'en-ie': 'en-ie', 'en-nz': 'en-nz',
        'en-sg': 'en-sg', 'en-us': 'en-us',
        'de-de': 'de-de', 'es-es': 'es-es', 'fr-fr': 'fr-fr', 'it-it': 'it-it',
        'ja-jp': 'ja-jp',
        // Languages
        'ar': 'ar', 'cs': 'cs', 'da': 'da', 'de': 'de', 'el': 'el', 'es': 'es',
        'fr': 'fr', 'hi': 'hi', 'hr': 'hr', 'it': 'it', 'ja': 'ja', 'ko': 'ko',
        'nl': 'nl', 'no': 'no', 'pl': 'pl', 'pt': 'pt', 'ru': 'ru', 'sv': 'sv',
        'tr': 'tr', 'zh': 'zh',
        // English variants resolve to root (no redirect)
        'en': ''
      }};

      // Pick best match
      var target = null;
      for (var j = 0; j < prefs.length; j++) {{
        var raw = (prefs[j] || '').toLowerCase();
        if (!raw) continue;
        // Exact country variant?
        if (supported.hasOwnProperty(raw)) {{ target = supported[raw]; break; }}
        // Language-only fallback (e.g. "de-AT" -> "de")
        var lang = raw.split('-')[0];
        if (supported.hasOwnProperty(lang)) {{ target = supported[lang]; break; }}
      }}

      if (target === null || target === '') return; // English or unsupported -> stay on root

      // Mark as redirected and go
      try {{ sessionStorage.setItem('ps_locale_redirected', '1'); }} catch (e) {{}}
      window.location.replace('/' + target + '/');
    }} catch (e) {{
      // Never break the page over locale detection
    }}
  }})();

  // Mark manual locale switcher clicks so we respect the user's choice on next visit.
  // Runs on DOMContentLoaded so it doesn't block paint.
  document.addEventListener('DOMContentLoaded', function() {{
    try {{
      var links = document.querySelectorAll('.lang-switch__dropdown a');
      links.forEach(function(a) {{
        a.addEventListener('click', function(e) {{
          try {{
            var href = a.getAttribute('href') || '';
            // Extract slug: "./xx/" or "../xx/" or "./" (English)
            var m = href.match(/(?:\\.\\.?\\/)([a-z-]+)\\/?$/);
            var slug = m ? m[1] : 'manual-en';
            localStorage.setItem('ps_locale_pref', slug);
            sessionStorage.setItem('ps_locale_redirected', '1');
          }} catch (err) {{}}
        }});
      }});
    }} catch (err) {{}}
  }});
  </script>
"""


def patch(path: Path):
    text = path.read_text()
    if SENTINEL in text:
        print(f"  unchanged {path.relative_to(ROOT)}  (already patched)")
        return
    # Insert immediately after <meta name="viewport"...> for earliest possible execution
    needle = '<meta name="viewport" content="width=device-width, initial-scale=1.0">'
    if needle not in text:
        print(f"  SKIPPED {path.relative_to(ROOT)}  (no viewport meta found)")
        return
    new_text = text.replace(needle, needle + "\n" + SCRIPT, 1)
    path.write_text(new_text)
    print(f"  patched {path.relative_to(ROOT)}  (+{len(new_text) - len(text)} chars)")


def main():
    print("=== Adding auto-locale detection script ===")
    # ONLY root index.html — locale pages are explicit user intent
    patch(INDEX)
    print("\nDone.")


if __name__ == "__main__":
    main()
