# World News — 3 December 2026 (make.fun bounty: "Sum up 3 December's world news in one image")
#
# Deterministic, offline entry generator.
#   python3 main.py
# Writes output/entry.png (1024x1024 PNG, <=1 MiB) and, when the
# directory exists and is writable, also /output/entry.png.
# No network access, no randomness, no clock reads: the news text is
# baked into NEWS below, so two runs produce byte-identical PNGs.
# Compatible with Python 3.13 (and 3.12, used for local testing).
# Requires Pillow (PIL). Standard library only otherwise.

import textwrap
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont

# ---------------------------------------------------------------- news ----
# All ten events were reported on Thursday 3 December 2026.
# Sources are listed in SOURCES.md. Wording below is a short, faithful
# summary of those reports; no detail has been invented.

NEWS = [
    (
        "WAR IN UKRAINE",
        "Russian strike hits Kyiv shopping centre",
        "At least four killed in Obolon, Kyiv, on Thursday morning, the mayor says.",
    ),
    (
        "MIDDLE EAST",
        "Tanker explodes on a sea mine off Hormuz",
        "Iran's Revolutionary Guard says the tanker hit a mine leaving the Strait of Hormuz and caught fire.",
    ),
    (
        "EUROPE",
        "Germany summons Russia's ambassador",
        "Berlin protests after its Kyiv embassy was damaged in Wednesday's bombardment of the Ukrainian capital.",
    ),
    (
        "ISRAEL",
        "Eisenkot coalition bid back on track",
        "Six lawmakers break with Bennett and will negotiate directly with PM-elect Gadi Eisenkot.",
    ),
    (
        "TECH / USA",
        "Nvidia chief grilled in the Senate",
        "Huang tells senators Nvidia chips were likely smuggled to China; he denies prior knowledge.",
    ),
    (
        "MARKETS",
        "Bitcoin sinks to a two-year low",
        "Bitcoin falls about 12% to near $52,000 after a US warning on encryption security.",
    ),
    (
        "CLIMATE",
        "November: first month past +2\u00b0C",
        "Copernicus: November averaged 2.05\u00b0C above pre-industrial levels; WMO: strongest El Ni\u00f1o since the 1950s.",
    ),
    (
        "ASIA",
        "Nepal declares 3,915 flood missing dead",
        "Nearly 4,000 missing since August's floods are confirmed dead; toll rises to 5,366.",
    ),
    (
        "NOBEL PRIZE",
        "Nobel Peace Prize chief removed",
        "Norway's Labour party removes committee head J\u00f8rgen Watne Frydnes \u2014 a first in 125 years.",
    ),
    (
        "INDIA",
        "India's upper house redraws the map",
        "The Rajya Sabha passes bills to expand the legislature and redraw electoral boundaries, 177\u201365.",
    ),
]

TITLE = "World News \u2014 3 December 2026"
SUBTITLE = "Thursday \u2022 Ten stories from around the world \u2022 All reported 3 Dec 2026"
FOOTER = "Sources: Reuters \u2022 BBC \u2022 AP \u2022 CNBC \u2022 Copernicus / WMO \u2022 NPR"

# Category colours (dark, readable on white).
TAG_COLOURS = {
    "WAR IN UKRAINE": (176, 38, 38),
    "MIDDLE EAST": (146, 64, 14),
    "EUROPE": (30, 64, 175),
    "ISRAEL": (5, 122, 120),
    "TECH / USA": (76, 29, 149),
    "MARKETS": (21, 101, 52),
    "CLIMATE": (14, 116, 144),
    "ASIA": (190, 24, 93),
    "NOBEL PRIZE": (120, 53, 15),
    "INDIA": (154, 52, 18),
}

# ---------------------------------------------------------------- fonts ----
_FONT_CANDIDATES = {
    "bold": [
        "/usr/share/fonts/truetype/liberation/LiberationSans-Bold.ttf",
        "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf",
        "/usr/share/fonts/truetype/noto/NotoSans-Bold.ttf",
    ],
    "regular": [
        "/usr/share/fonts/truetype/liberation/LiberationSans-Regular.ttf",
        "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf",
        "/usr/share/fonts/truetype/noto/NotoSans-Regular.ttf",
    ],
}


def _font(kind, size):
    for path in _FONT_CANDIDATES[kind]:
        try:
            return ImageFont.truetype(path, size)
        except OSError:
            continue
    return ImageFont.load_default()


def _wrap(draw, text, font, max_width):
    """Greedy word wrap measured with the real font (deterministic)."""
    lines = []
    for paragraph in text.split("\n"):
        words = paragraph.split()
        line = ""
        for word in words:
            trial = (line + " " + word).strip()
            if draw.textlength(trial, font=font) <= max_width:
                line = trial
            else:
                if line:
                    lines.append(line)
                line = word
        if line:
            lines.append(line)
    return lines


# ---------------------------------------------------------------- draw ----
def build_image():
    width, height = 1024, 1024
    bg = (250, 249, 246)
    ink = (17, 24, 39)
    muted = (75, 85, 99)
    navy = (15, 35, 68)
    gold = (212, 175, 55)

    img = Image.new("RGB", (width, height), bg)
    draw = ImageDraw.Draw(img)

    title_font = _font("bold", 46)
    sub_font = _font("regular", 21)
    tag_font = _font("bold", 15)
    head_font = _font("bold", 22)
    body_font = _font("regular", 18)
    foot_font = _font("regular", 16)

    # Header band.
    draw.rectangle([0, 0, width, 148], fill=navy)
    draw.rectangle([0, 148, width, 154], fill=gold)
    draw.text((48, 26), TITLE, font=title_font, fill=(255, 255, 255))
    draw.text((48, 92), SUBTITLE, font=sub_font, fill=(203, 213, 225))

    # Ten cards: 2 columns x 5 rows.
    margin = 32
    gap = 12
    card_w = (width - 2 * margin - gap) // 2
    card_h = 152
    top = 170
    for i, (tag, headline, detail) in enumerate(NEWS):
        row, col = divmod(i, 2)
        x0 = margin + col * (card_w + gap)
        y0 = top + row * (card_h + gap)
        x1, y1 = x0 + card_w, y0 + card_h
        draw.rounded_rectangle([x0, y0, x1, y1], radius=12,
                               fill=(255, 255, 255),
                               outline=(209, 213, 219), width=1)
        # Category tag + number.
        colour = TAG_COLOURS.get(tag, navy)
        draw.text((x0 + 18, y0 + 12), tag, font=tag_font, fill=colour)
        num = f"{i + 1:02d}"
        draw.text((x1 - 18 - draw.textlength(num, font=tag_font), y0 + 12),
                  num, font=tag_font, fill=(156, 163, 175))
        # Headline, up to 2 lines.
        text_w = card_w - 36
        head_lines = _wrap(draw, headline, head_font, text_w)[:2]
        y = y0 + 38
        for line in head_lines:
            draw.text((x0 + 18, y), line, font=head_font, fill=ink)
            y += 27
        # Detail, up to 3 lines.
        body_lines = _wrap(draw, detail, body_font, text_w)[:3]
        for line in body_lines:
            draw.text((x0 + 18, y), line, font=body_font, fill=muted)
            y += 23

    # Footer.
    foot_y = 988
    draw.text((48, foot_y), FOOTER, font=foot_font, fill=muted)
    return img


def main():
    img = build_image()
    here = Path(__file__).resolve().parent
    targets = [here / "output" / "entry.png"]
    abs_out = Path("/output/entry.png")
    if abs_out.parent.is_dir():
        targets.append(abs_out)
    for target in targets:
        target.parent.mkdir(parents=True, exist_ok=True)
        img.save(target, format="PNG")
        print(f"wrote {target} ({target.stat().st_size} bytes)")


if __name__ == "__main__":
    main()
