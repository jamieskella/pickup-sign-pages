<!-- LIVING DOCUMENT — keep current, no dated entries, no append-only changelog -->

# PickUp Sign — GitHub Pages Site (`pickup-sign-pages`)

Static HTML/CSS/JS site at **https://pick-up-sign.com**. GitHub Pages hosting, HTTPS auto-provisioned.

**Company:** Skella & Co Pty Ltd, ACN 624 414 179. Owner contact, DNS account, and other operational details intentionally omitted from this file — see private project notes.

---

## Critical Files (never delete)

| File | Why |
|---|---|
| `CNAME` | Custom domain. Deleting it breaks the domain instantly. |
| `.nojekyll` | Without it, Jekyll hides `.well-known/` directories. |
| `_config.yml` | `include: [".well-known", ".nojekyll"]` — backup to ensure both are served. |

---

## Product Facts

Every page, language and machine file (`llms-full.txt`, JSON-LD) must agree with these. When one changes, change it in all 21 languages.

| Fact | Correct wording |
|---|---|
| Colours | 22 background colours. **Black is the only free one.** The optional Colour Themes subscription adds the other 21. White is not free. |
| Languages | 21. Chinese is Simplified only. |
| Requirements | iOS 16.0 or later, Android 7.0 or later |
| Price | Never stated on the site. The stores show the local price. |
| App version, file size | Never stated on the site or in JSON-LD. They go stale with every release. |
| How it works | Tap the screen, type a name, confirm on the keyboard. There is no "Show" button. |
| Other apps | No claims about what competitors do or don't do. |

---

## Store Links

Every clickable store link carries a label for the page and position it sits in, such as `home-hero` or `airport-lhr-end`. After adding or regenerating a page, run `python3 _tools/label-store-links.py`. It is safe to re-run, and `--check` reports pages that still need labels.

- Google Play reports the labels as UTM campaigns (Play Console, Acquisition reports).
- App Store Connect reports them as campaigns (Analytics, Acquisition, Campaigns), using Apple's number for this account, `pt=128761784`. It shows a campaign after five first-time downloads.
- The script isn't in this repo, because `_tools/` is ignored. The master copy is in the project's shared files, `website-tools/label-store-links.py`. Copy it into `_tools/` to run it.
- Store URLs in JSON-LD, `sameAs`, `rel="me"` and `llms.txt` stay unlabelled.

---

## Airport Guides and Generated Pages

The 22 airport guides, `/airport-pickup-sign/`, `/airport-sign-on-phone/` and `/blog/funny-airport-signs/` are generated. **Don't edit their HTML.** The scripts are in the project's shared files, `website-tools/airport-guides/`. Copy that folder to `_tools/airport-guides/`, then from the repo root:

1. `python3 _tools/airport-guides/build.py` builds the guides. The writing is in `guide_text.py`, the checked facts and sources are in `guides_data.py`, and the build stops if the writing uses a number the facts don't have. `pages.py` builds the other two. `local_posts.py` holds the funny airport signs posts in Spanish, French, Italian, Russian and German (`/es/blog/funny-airport-signs/` and so on) and the Japanese `/ja/blog/airport-welcome-board/`. They aren't translations, so don't copy changes between them. `blog_posts.py` holds the three chauffeur posts in all six languages, and `country_pages.py` the 11 country pages (`/en-gb/`, `/de-de/` and so on). Don't use `--pictures`: it draws the old look. Use `draw-signs.js` (see Design).
2. `python3 _tools/dress-pages.py` puts the current design on them (build.py still writes the pre-December 2026 markup)
3. `python3 _tools/label-store-links.py`
4. `python3 _tools/build-sitemap.py` (also in `website-tools/`). It sets `lastmod` only for pages whose content changed.

- **It must not read as AI-written.** Jamie said the first December 2026 version did. Each guide has its own shape, so don't make them match or add a section to all 22. Write like one person talking to another. Dry jokes are welcome, made-up experiences aren't. Avoid lists of three, closing one-liners, tidy paired sentences and FAQs that repeat the page. Write each language fresh.
- Every airport fact needs a source linked on the page. Airport pages first, car companies only when named as the source in the text. Move `CHECKED` forward only after re-reading the sources. Recheck about every three months: in December 2026 half the old guides were wrong.
- Styles for these pages are in `assets/pages.css`, copy buttons in `guides.js`.
- `after-publish.yml` runs after each push to `main`. It waits for the site to publish, checks every page and picture, then sends changed pages to IndexNow. A red run means something live is broken.
- `robots.txt` welcomes every crawler, AI training included. Don't add `ai-train=no` or `tdmrep.json` back without asking Jamie.
- Removed in December 2026 because nothing reads them or they described things that don't exist: `openapi.json`, `ai-plugin.json`, `agent-skills`, `api-catalog`, `mcp/`, `dnt-policy.txt`, `humans.txt`, `apple-app-site-association` (the app has no universal links).

---

## Localisation

21 languages: English `/` (root), Spanish `/es/`, French `/fr/`, Portuguese `/pt/`, Chinese `/zh/`, Japanese `/ja/`, Hindi `/hi/`, Arabic `/ar/`, Korean `/ko/`, German `/de/`, Italian `/it/`, Russian `/ru/`, Norwegian `/no/`, Croatian `/hr/`, Turkish `/tr/`, Dutch `/nl/`, Polish `/pl/`, Greek `/el/`, Czech `/cs/`, Danish `/da/`, Swedish `/sv/`.

**Homepages:** `_tools/build-home.py` (see Design). The older `i18n-bundle/generate-i18n-pages.py` and the one-off `_tools/_gen-*` and `_tools/_patch-*` scripts bring back the old design and wrong colour claims. Don't run them.

Arabic page (`/ar/`) requires `dir="rtl"` on `<html>`. The styles handle the rest.

All pages include `hreflang` tags; `x-default` → English. Each locale is self-canonical.

**Brand phrases are NOT translated:** "A Skella & Co Project" and "Skella & Co Pty Ltd" stay in English everywhere. Translation JSON files have no `footer_company` key on purpose.

---

## Design

**The idea: the page is the sign.** The homepages sit over a live 3D arrivals hall where the phone's screen is the only light. Every other page is held up in one of the app's own colours.

- **Files:** `assets/site.css` (shared), `home.css`, `pages.css`, `site.js` (menus, colour picker), `hall.js` (the hall, plain WebGL2, no library). `base.css`, `style.css`, `guides.css`, `rtl.css` and `app.js` are the old design and no page uses them.
- **The people** are in `assets/crowd.bin`: twelve clothed figures from MakeHuman (CC0) moved by real walks from the CMU motion capture database (free to use, credited in `hall.js`). Jamie turned down hand-animated figures ("really terrible"), so don't go back to them. To change who walks there, copy `website-tools/crowd/` to `_tools/crowd/` and follow its README. `walk()` in `hall.js` decides how they move: they only go where they face, and their step length follows their speed so feet don't slide.
- **The building** is a vaulted terminal Jamie chose from three rendered examples (24 Dec 2026): one arch drawn many times, a light along each, an end window with an airliner outside. `arch()` in `hall.js` holds its shape. The floor's reflection is the same hall drawn upside down at half size, and slower machines and small screens leave the people out of it. Cameras stay under the roof (about 18 high). Above 13.5 the arches start to be cut away.
- **The phone** has real proportions, a metal frame, side buttons and a front camera cutout. `paint()` keeps names clear of the cutout. The dark fade behind the page's words never covers its screen. `CORNER` and `EDGE` set the screen's corner and the border around it, and every other edge is worked out from them so the border is even all the way round (Jamie asked for this, as with the header). Keep the frame's front edge level with the screen, or the border looks uneven from the side.
- **The homepage leads with a black sign**, because black is what the app starts with and the only free colour (Jamie, 26 Dec 2026). It used to be yellow. On black, only the letters give light: `pool()` in `hall.js` spreads them as one soft, blurred glow on the floor. The first version threw a beam per letter and Jamie found the straight lines unnatural, so keep it soft. The sign stays white on black until the page talks about colours: "22 background colours" runs through them, and yellow floods the hall at the colour picker (Jamie, 26 Dec 2026). The last scene is black too, or the colour the visitor picked.
- **Nothing on the phone's screen snaps.** `show()` in `hall.js` melts one screen into the next. When the phone turns, its words fade out first and the new ones arrive once it's nearly level, and the page's own words clear out of the way. Jamie called the old mid-turn swap "quite jarring" (24 Dec 2026).
- **Words never cross the sign.** On the homepages each `.words` block holds its place on the screen and fades (`place()` in `site.js`), and the section after the colours slides over them (`.hold`). They used to scroll with the page, straight over the phone on small screens (a visitor's report, 24 Dec 2026).
- **Section links** on the homepages fade the words, jump, and fade in, with the section filling the window. Smooth scrolling ran through every scene on the way. `#colours` is on `.hold` because a link to a stuck section goes nowhere.
- **Sharpness:** `judge()` in `hall.js` lowers detail only below 25 frames a second, and raises it again. It used to count 30 a second as slow and never recover, so any machine held at 30 (as browsers do to save battery) could go blocky for good. A retina screen stays at 1.25 or more unless the machine can't manage 14 a second.
- **Safari runs deferred scripts before the styles arrive.** The canvas is then 300 by 150, and reading its size once left the hall blocky and stretched on Jamie's MacBook and Mac mini (24 Dec 2026). `fit()` in `hall.js` follows the canvas's size instead. Chrome waits for the styles, so it never shows this. Test with `website-tools/layout-checks/safari/`, which runs Safari's engine with slow styles.
- **iPhone Safari's bars.** Safari 26 cuts fixed and sticky things off at the clock and the address bar, and only the page itself runs behind them. So on Safari 26.4 and later the hall is part of the page: `ride()` in `hall.js` puts its canvas in a pane a little taller than the window, and Safari itself moves the pane along with the scroll (`@keyframes ride`). A script can't do that, because it's a frame behind a finger. The pane stops at the end of the page and the canvas inside carries on (`stay`), so the page never gets longer and the hall never shifts. An earlier version copied the hall's two ends onto strips on every frame, and that copying was most of the page's own drawing time (26 Dec 2026). Older Safari gets the plain hall between tinted bars. Safari tints both ends with the page's background (`--brim`, or the section's own colour). If anything pinned and about as wide as the screen touches the top or bottom edge, Safari paints that whole bar one plain colour, so the held words stop 14 pixels short and the quotes are 86% wide. `.stage` can't clip its overflow either. The same happens for good once something sticky and nearly full width has gone past (the colours, the quotes): both bars stay solid until the page is reloaded. So on iPhone those are held still by `pin()` in `site.js`, the same way as the pane. Don't add `position: sticky` to anything wide. At the very top of a page nothing can show behind the clock, so iPhones rest `--lead` further down (`rest()` in `site.js`). Only a real or simulated iPhone shows any of this, and still pictures miss the sliding: `website-tools/layout-checks/iphone/` films a real swipe on GitHub, on iOS 26 and 27.
- **Nothing on a phone follows the finger through a script.** iPhones scroll at 120 frames a second, but Safari lets a script draw 60, so anything a script moves along with the scroll looks choppy next to the page. Jamie's iPhone 18 Pro did even with the hall switched off (26 Dec 2026). So the browser fades and moves the words itself (`@keyframes words` in `home.css`, placed by `layout()` in `site.js`), and on phones the hall glides to the next scene at its own pace (`chase()`). Older browsers still get the script. The address bar changes the window's height dozens of times in one scroll: `tallness()` and `resized()` ignore it, so don't read `innerHeight` directly. Don't animate `font-stretch` on touch screens, or change variables on `<html>` while scrolling. `?speed` on the homepage address times the page on a real phone, next to a plain version.
- **The end on phones** is one still picture: the sign, the closing words and the footer hold their place while the section above lifts off them like a blind (`uncover()` in `site.js`, `.uncover` in `home.css`). When the hall stopped following the finger, the closing words slid up over a hall that stood still, past an empty dark stretch, and Jamie found it weird (26 Dec 2026). Computers, older browsers and phones on their side still scroll the closing words into place.
- **Weak phones.** Jamie wants the site flawless on low-end phones (26 Dec 2026). `tryOut()` in `hall.js` draws the hall a few times behind the first picture, times it, and opens at a detail that phone can keep up with. One that can't gets the scenes as still pictures that melt into each other (`rest()`, class `hall-still`), about 17 drawings for the whole page. `judge()` does the same later if a phone gets hot. A slower phone that isn't being scrolled draws every second frame, to stay cool. Data saver, 2G and under 2 GB of memory get only the picture in the HTML. The test container has no graphics chip, so with touch on it always shows the still version.
- **Font:** Roboto Flex, self-hosted as `Sign`, because Android signs are set in Roboto. Nothing loads from another host.
- **Homepages** are built by `_tools/build-home.py` from the words in `_tools/home-words.json`. Edit the words there, not in the HTML. It leaves each `<head>` alone apart from styles, and puts a version on the style and script addresses, so run it after changing `site.css`, `home.css`, `hall.js` or `site.js` too. Then run the link labels and the sitemap.
- **Sign pictures and link preview cards** are drawn in the hall: serve the site on port 8080, then `node _tools/draw-signs.js _tools/signs.json`. Japanese signs need Noto Sans JP Black installed.
- The four scripts and word files are in the shared `website-tools/` folder, like the others.
- **`.flat,.footer{opacity:.999}` in `home.css` is deliberate.** Fully opaque layers over the hall made Chromium clip it upside down. iPhones get 1, because Safari would blend whole sections again on every frame.
- **Corners are shared values** at the top of `site.css`, taken from the app icon. Controls use `--r`. Whatever holds them uses `--r-out`, which is `--r` plus the `--gap` around them, so the space is even all the way round. Don't type a radius by hand, and don't use fully round ends. Only the phone shapes and store badges keep their own.
- **The sign finds its own space.** `measure()` in `hall.js` works out the free area beside or above the words, and the camera steps back until the sign fits. After changing any homepage wording or type size, run `website-tools/layout-checks/` (window sizes from 320 to 3440 pixels wide, all 21 languages). Jamie found a headline overlap that checking only a few window widths had missed.
- **Icons:** `app-icon.png`, `apple-touch-icon.png` and `favicon.svg` are the app's real icon, copied from the app repo.
- No WebGL (or no `crowd.bin`) shows a still picture of the hall. `node _tools/draw-posters.js` draws the two stills. Reduced motion stops the crowd and jumps between scenes.
- **No em dashes anywhere.** Use periods, commas, pipes, or parentheses. (See Slop Cop below.)
- **Copy perspective:** drivers displaying passenger names. Tagline "Their name. Your screen." Write from the driver's POV. Do not flip.
- **No "Download" button in the header.** Removed deliberately — hero has store badges. Do not re-add.
- **Testimonials are intentionally rough** — missing apostrophes, lowercase, no punctuation. Do not correct them.
- **Footer:** `footer__company` ("A Skella & Co Project") links to `https://skella.com.au/` in a new tab, colour inherited (not blue). `footer__copy` copyright line is NOT linked. These survive i18n regeneration — do not strip them.

### Phone mockup name formats

| Context | Name |
|---|---|
| Hero (landscape) | `Mr Smith` |
| Colour section | `J. Smith` |
| Bottom CTA (keyboard mockup) | `Smith, J` |

---

## Store Badges

- **App Store:** `app-store-badge.svg`, `height="50"` in HTML.
- **Google Play:** `google-play-badge-trimmed.png` (PNG, not SVG — SVG had rendering issues on GitHub Pages). Height set to `40px` via CSS (not the HTML attribute) because the GP badge has a grey outline adding visual padding. If badges look mismatched, adjust GP CSS height only.

---

## SEO

- **Google Search Console:** meta tag `content="ejWFzr8iY0uzBv1Js8k1pKQPFldJk3htjXQhQB-CeZg"` — do not remove.
- **Bing Webmaster Tools:** meta tag `content="299649B124E5D9AF5DEA553996F388E9"` — do not remove.
- **GSC "Alternative page with proper canonical tag"** for `/<locale>/index.html` URLs is expected and benign. GitHub Pages returns 200 for both `/<locale>/` and `/<locale>/index.html`; canonical points to the clean path; Google honours it. No action needed.
- OG image: `og-image-v4.jpg` (1200×630). If replacing, bump the filename suffix (`v5`, etc.) — do not overwrite in place. Social platforms cache by URL.

---

## Screenshots

Generated from English source screenshots. Only the top caption text is translated — device mockup and displayed name are untouched.

**Source sizes:** iPhone 2778×1284 | iPad 2732×2048 | Play featured 1024×500

**Font stack:** Latin → Inter ExtraBold Italic | CJK → Noto Sans CJK Bold | Arabic → Noto Sans Arabic Bold | Hindi → Noto Sans Devanagari Bold

Arabic captions use Arabic-Eastern numerals (١٠٠٪ not 100%) to avoid Noto Arabic glyph gaps.

Paint-over region must be precise — painting too wide clips the device mockup.

**Screenshot locations (in app repo, not here):** iOS → `ios/fastlane/screenshots/` | Android → `android/fastlane/metadata/android/`

---

## Outreach Campaign

Campaign against chauffeur operators: 169 rows, 113 delivered, 55 bounced, 1 spam complaint. **COMPLETE.**

An earlier LLM-agent sender corrupted 23 emails (wrong URLs, hallucinated features, em dashes, personalisation leaks). Apologies sent. Cron deleted. **Any future automated sender must pass literal text from a data file to Resend with no LLM in the path.**

---

## Cross-References

| Item | Value |
|---|---|
| App repo | `jamieskella/pickup-sign` |
| App Store listing | `https://apps.apple.com/app/pickup-sign/id6762237559` |
| Google Play listing | `https://play.google.com/store/apps/details?id=com.pickupsign.app` |
| Privacy policy (used in app) | `https://pick-up-sign.com/privacy/` |
| Terms of Use (used in app) | `https://www.apple.com/legal/internet-services/itunes/dev/stdeula/` |

---

## Slop Cop

Apply to all copy and outreach. Reference: https://awnist.com/slop-cop

- **No em dashes (`—`) or en dashes (`–`).** Periods, commas, pipes, or parentheses only.
- **No concession pairs** ("worth it, or should I leave you alone").
- **No triple constructions** except "iPhone, iPad, and Android" (canonical product list).
- **No filler openers/words:** "Let's dive in", "delve", "navigate", "seamless", "leverage", "unlock", "cutting-edge", "tapestry", "realm", "robust", "ever-evolving", "testament to", "game-changer", "nestled".
- **Signing:** "Jamie Skella" for B2B/operator emails; "Jamie" for peer-to-peer. No "Best", "Cheers", or warmth-tells.
- **Flattery only if verifiably accurate** about the specific recipient. If you can't verify it, don't.
