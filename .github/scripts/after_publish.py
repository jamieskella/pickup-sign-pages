"""Check the published site, then send changed pages to IndexNow."""
import json
import os
import pathlib
import re
import subprocess
import sys
import time
import urllib.error
import urllib.request

SITE = "https://pick-up-sign.com"
KEY = "d02ded79384fb0d8e860b1338d00563d"  # public by design: IndexNow reads it from the site
AGENTS = ["Mozilla/5.0 (compatible; Googlebot/2.1; +http://www.google.com/bot.html)", "GPTBot/1.2", "OAI-SearchBot/1.0",
          "ClaudeBot/1.0", "PerplexityBot/1.0", "bingbot/2.0"]
GONE = ["/openapi.json", "/.well-known/ai-plugin.json", "/this-page-does-not-exist"]


def fetch(url, agent="pickup-sign-check", data=None):
    headers = {"User-Agent": agent, "Cache-Control": "no-cache"}
    if data:
        headers["Content-Type"] = "application/json; charset=utf-8"
    try:
        with urllib.request.urlopen(urllib.request.Request(url, data, headers), timeout=30) as r:
            return r.status, r.headers.get("Content-Type", ""), r.read()
    except urllib.error.HTTPError as e:
        return e.code, "", e.read()
    except OSError as e:
        return 0, str(e), b""


def wait_for_publish():
    """Wait until every page on the live site matches this commit's sitemap and a changed page."""
    want = pathlib.Path("sitemap.xml").read_bytes()
    pages = changed_pages() or ["index.html"]
    sample = pathlib.Path(pages[0])
    for _ in range(40):
        live_map = fetch(f"{SITE}/sitemap.xml?t={time.time()}")[2]
        live_page = fetch(f"{address(pages[0])}?t={time.time()}")[2]
        if live_map == want and live_page == sample.read_bytes():
            return True
        time.sleep(15)
    return False


def changed_pages():
    before = os.environ.get("BEFORE", "")
    if not before or set(before) == {"0"}:
        before = "HEAD~1"
    out = subprocess.run(["git", "diff", "--name-only", "--diff-filter=d", before, "HEAD", "--", "*index.html"],
                         capture_output=True, text=True).stdout
    return [p for p in out.splitlines() if not p.startswith(("_", "."))]


def address(path):
    return f"{SITE}/{path.removesuffix('index.html')}"


def main():
    problems = []
    if not wait_for_publish():
        sys.exit("The live site didn't match this commit after 10 minutes.")
    sitemap = pathlib.Path("sitemap.xml").read_text(encoding="utf-8")
    urls = re.findall(r"<loc>([^<]+)</loc>", sitemap)
    images = re.findall(r"<image:loc>([^<]+)</image:loc>", sitemap)
    pages = [u for u in urls if u not in images]
    cards = set()
    for url in pages:
        code, kind, body = fetch(url)
        text = body.decode("utf-8", "replace")
        if code != 200 or "text/html" not in kind:
            problems.append(f"{url} answered {code} {kind}")
        if f'rel="canonical" href="{url}"' not in text:
            problems.append(f"{url} has the wrong canonical address")
        cards.update(re.findall(r'property="og:image" content="([^"]+)"', text))
    for url in sorted(cards | set(images)):
        code, kind, _ = fetch(url)
        if code != 200 or not kind.startswith("image/"):
            problems.append(f"{url} answered {code} {kind}")
    for path in ("/robots.txt", "/llms.txt", "/llms-full.txt", "/feed.xml", "/.well-known/security.txt", f"/{KEY}.txt"):
        code, _, _ = fetch(SITE + path)
        if code != 200:
            problems.append(f"{path} answered {code}")
    for path in GONE:
        code, _, _ = fetch(SITE + path)
        if code != 404:
            problems.append(f"{path} answered {code}, expected 404")
    guide = pathlib.Path("airport-pickup-sign/madrid-barajas/index.html").read_bytes()
    for agent in AGENTS:
        code, _, body = fetch(f"{SITE}/airport-pickup-sign/madrid-barajas/", agent)
        if code != 200 or body != guide:
            problems.append(f"{agent} can't read the Madrid guide ({code})")
    print(f"Checked {len(pages)} pages and {len(cards | set(images))} pictures")

    send = pages if os.environ.get("ALL_PAGES") == "true" else [u for u in map(address, changed_pages()) if u in pages]
    if send and not problems:
        body = json.dumps({"host": "pick-up-sign.com", "key": KEY, "keyLocation": f"{SITE}/{KEY}.txt", "urlList": send})
        code, _, reply = fetch("https://api.indexnow.org/indexnow", data=body.encode())
        print(f"IndexNow: sent {len(send)} pages, answer {code}")
        if code not in (200, 202):
            problems.append(f"IndexNow answered {code}: {reply[:200]!r}")
    if problems:
        sys.exit("\n".join(problems))


if __name__ == "__main__":
    main()
