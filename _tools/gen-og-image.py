#!/usr/bin/env python3
"""Generate per-post OG images for PickUp Sign blog posts.

Renders 1200x630 PNG with:
- Dark #0A0A0A background, subtle dot grid
- Yellow #FFCB00 accent strip
- General Sans (Latin) with Noto Sans fallback for non-Latin glyphs
- Post title (wrapped) + "PickUp Sign" wordmark + URL
"""
from PIL import Image, ImageDraw, ImageFont
from pathlib import Path
import re, sys

ROOT = Path(__file__).resolve().parent.parent
FONTS = ROOT / "_tools" / "fonts"
OUT_DIR = ROOT / "og" / "blog"

W, H = 1200, 630
BG = (10, 10, 10)
ACCENT = (255, 203, 0)
TEXT = (245, 245, 245)
MUTED = (170, 170, 170)
GRID = (24, 24, 24)
PAD = 80


def f(face, weight, size):
    files = {
        ("gs", "bold"): "GeneralSans-Bold.ttf",
        ("gs", "semi"): "GeneralSans-Semibold.ttf",
        ("gs", "med"): "GeneralSans-Medium.ttf",
        ("noto", "bold"): "NotoSans-Bold.ttf",
        ("noto", "med"): "NotoSans-Medium.ttf",
    }
    return ImageFont.truetype(str(FONTS / files[(face, weight)]), size)


# Cache glyph coverage of General Sans Bold once
def _gs_chars():
    from fontTools.ttLib import TTFont
    ttf = TTFont(str(FONTS / "GeneralSans-Bold.ttf"))
    return set(ttf['cmap'].getBestCmap().keys())
GS_CHARS = _gs_chars()


def pick_face(ch):
    """Return 'gs' if General Sans covers the char, else 'noto'."""
    return "gs" if ord(ch) in GS_CHARS else "noto"


def split_runs(text):
    """Group consecutive chars into runs by font face."""
    runs = []
    for ch in text:
        face = pick_face(ch)
        if runs and runs[-1][0] == face:
            runs[-1] = (face, runs[-1][1] + ch)
        else:
            runs.append((face, ch))
    return runs


def text_width(draw, text, weight, size):
    total = 0
    for face, run in split_runs(text):
        total += draw.textlength(run, font=f(face, weight, size))
    return total


def draw_text(draw, xy, text, weight, size, fill):
    """Draw text with per-glyph font fallback."""
    x, y = xy
    for face, run in split_runs(text):
        fnt = f(face, weight, size)
        draw.text((x, y), run, font=fnt, fill=fill)
        x += draw.textlength(run, font=fnt)


def wrap_to_width(draw, text, weight, size, max_w):
    """Greedy word-wrap to fit max_w pixels."""
    words = text.split()
    lines, cur = [], []
    for w in words:
        trial = " ".join(cur + [w])
        if text_width(draw, trial, weight, size) <= max_w:
            cur.append(w)
        else:
            if cur:
                lines.append(" ".join(cur))
            cur = [w]
    if cur:
        lines.append(" ".join(cur))
    return lines


def render(title: str, out_path: Path):
    im = Image.new("RGB", (W, H), BG)
    d = ImageDraw.Draw(im)

    # Dot grid
    for x in range(0, W, 40):
        for y in range(0, H, 40):
            d.point((x, y), fill=GRID)

    # Yellow accent strip on the left
    d.rectangle([0, 0, 12, H], fill=ACCENT)

    # Top label
    label = "BLOG  ·  PICK-UP-SIGN.COM"
    draw_text(d, (PAD, PAD - 10), label, "med", 22, ACCENT)

    # Title: auto-shrink so it fits 3 lines max within content area
    max_text_w = W - PAD * 2
    title_size = 72
    while title_size >= 40:
        lines = wrap_to_width(d, title, "bold", title_size, max_text_w)
        if len(lines) <= 3:
            break
        title_size -= 4

    line_h = int(title_size * 1.12)
    block_h = line_h * len(lines)
    title_top = (H - block_h) // 2 - 10
    for i, line in enumerate(lines):
        draw_text(d, (PAD, title_top + i * line_h), line, "bold", title_size, TEXT)

    # Wordmark + dot bottom-left
    wm_text = "PickUp Sign"
    wm_size = 36
    bottom_y = H - PAD + 6
    draw_text(d, (PAD, bottom_y), wm_text, "bold", wm_size, TEXT)
    wm_w = text_width(d, wm_text, "bold", wm_size)
    dot_x = PAD + wm_w + 14
    dot_y = bottom_y + 22
    d.ellipse([dot_x, dot_y, dot_x + 10, dot_y + 10], fill=ACCENT)

    # URL bottom-right
    url = "pick-up-sign.com"
    url_w = text_width(d, url, "med", 24)
    draw_text(d, (W - PAD - url_w, bottom_y + 8), url, "med", 24, MUTED)

    out_path.parent.mkdir(parents=True, exist_ok=True)
    im.save(out_path, "PNG", optimize=True)
    return out_path


def discover_posts():
    """Return list of (html_path, title, og_filename) for every blog post across locales."""
    out = []
    for p in sorted(ROOT.rglob("blog/*/index.html")):
        # Skip the blog hub itself
        if p.parent.name == "blog":
            continue
        rel = p.relative_to(ROOT)
        parts = rel.parts
        # locale is parts[0] if it sits above blog/, else 'en'
        locale = parts[0] if parts[0] != "blog" else "en"
        slug = p.parent.name
        html = p.read_text(encoding="utf-8")
        m = re.search(r'<meta property="og:title" content="([^"]+)"', html)
        if not m:
            continue
        title = re.sub(r'\s*[|·-]\s*PickUp Sign.*$', '', m.group(1))
        fname = f"{locale}-{slug}.png"
        out.append((p, title, fname))
    return out


def main():
    posts = discover_posts()
    print(f"Discovered {len(posts)} blog post pages.")
    for path, title, fname in posts:
        outp = OUT_DIR / fname
        render(title, outp)
        print(f"  {fname}  ({outp.stat().st_size//1024} KB)  ← {title[:60]}")


if __name__ == "__main__":
    main()
