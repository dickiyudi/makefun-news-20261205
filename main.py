#!/usr/bin/env python3
"""Draw the front page of THE DAILY GLOBE for Saturday 5 December 2026.

One image, 1024x1024, summarising the day's world news: six stories plus
a numbers panel. Deterministic: no network, no clock, no randomness.
Writes entry.png next to this script, or to $MAKEFUN_OUTPUT_DIR when set.
"""

import os

from PIL import Image, ImageDraw, ImageFont

W = 1024
H = 1024
MARGIN = 36
PAPER = (248, 244, 236)
NAVY = (16, 31, 66)
GOLD = (198, 158, 66)
RED = (163, 18, 26)
INK = (24, 24, 24)
GREY = (74, 74, 74)
WHITE = (255, 255, 255)

SERIF_B = "/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf"
SERIF = "/usr/share/fonts/truetype/dejavu/DejaVuSerif.ttf"
SANS = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"
SANS_B = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"


def font(path, size):
    try:
        return ImageFont.truetype(path, size)
    except OSError:
        return ImageFont.load_default()


def wrap(draw, text, fnt, max_w):
    lines = []
    for para in text.split("\n"):
        words = para.split()
        line = ""
        for word in words:
            trial = (line + " " + word).strip()
            if draw.textlength(trial, font=fnt) <= max_w:
                line = trial
            else:
                if line:
                    lines.append(line)
                line = word
        if line:
            lines.append(line)
    return lines


def text(draw, xy, s, fnt, fill):
    draw.text(xy, s, font=fnt, fill=fill)


def centered(draw, y, s, fnt, fill, cx=W // 2):
    w = draw.textlength(s, font=fnt)
    draw.text((cx - w / 2, y), s, font=fnt, fill=fill)
    return y + fnt.size


def block(draw, x, y, width, kicker, headline, deck, hsize=29, dsize=18):
    """One story: red kicker, serif headline, sans deck. Returns bottom y."""
    kf = font(SANS_B, 17)
    hf = font(SERIF_B, hsize)
    df = font(SANS, dsize)
    text(draw, (x, y), kicker, kf, RED)
    y += 26
    for ln in wrap(draw, headline, hf, width):
        text(draw, (x, y), ln, hf, INK)
        y += hsize + 6
    y += 2
    for ln in wrap(draw, deck, df, width):
        text(draw, (x, y), ln, df, GREY)
        y += dsize + 6
    return y


def main():
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)

    # Masthead band.
    d.rectangle([0, 0, W, 158], fill=NAVY)
    tag = " ".join("THE WORLD IN ONE PICTURE")
    centered(d, 16, tag, font(SANS_B, 17), GOLD)
    centered(d, 44, "THE DAILY GLOBE", font(SERIF_B, 62), WHITE)
    centered(d, 118, "SATURDAY, 5 DECEMBER 2026", font(SANS_B, 25), GOLD)
    d.rectangle([0, 158, W, 161], fill=GOLD)

    # Lead story, full width.
    y = 180
    text(d, (MARGIN, y), "PAKISTAN", font(SANS_B, 19), RED)
    y += 28
    for ln in wrap(d, "Gunmen seize 30 hostages at copper-gold mine",
                   font(SERIF_B, 46), W - 2 * MARGIN):
        text(d, (MARGIN, y), ln, font(SERIF_B, 46), INK)
        y += 52
    y += 4
    for ln in wrap(d, "Five killed in an attack on the Reko Diq mine in "
                   "Balochistan; two Australians are among those held, "
                   "officials say.", font(SANS, 21), W - 2 * MARGIN):
        text(d, (MARGIN, y), ln, font(SANS, 21), GREY)
        y += 27
    d.line([(MARGIN, 372), (W - MARGIN, 372)], fill=NAVY, width=2)

    # Row one: two stories.
    col_w = (W - 2 * MARGIN - 40) // 2
    x2 = MARGIN + col_w + 40
    block(d, MARGIN, 390, col_w, "GULF OF OMAN",
          "Tankers ablaze off UAE after attacks near Hormuz",
          "Two tankers catch fire off the UAE coast after attacks near "
          "the Strait of Hormuz, maritime agencies say.")
    block(d, x2, 390, col_w, "CHINA",
          "Tunnel fire kills 26 in Fujian",
          "A lorry fire in an expressway tunnel in south-east China "
          "kills 26 people, state media report.")
    d.line([(W // 2, 392), (W // 2, 576)], fill=(200, 192, 172), width=1)
    d.line([(MARGIN, 592), (W - MARGIN, 592)], fill=NAVY, width=2)

    # Row two: two stories.
    block(d, MARGIN, 610, col_w, "RUSSIA",
          "Blast kills five at Russian nuclear centre",
          "An explosion at the Sarov nuclear weapons research centre "
          "kills five people, officials say.")
    block(d, x2, 610, col_w, "STRAIT OF HORMUZ",
          "US F-16 crashes near Hormuz; pilot rescued",
          "A US fighter jet crashes near the strait and its pilot is "
          "rescued by a US drone boat off Oman, officials say.")
    d.line([(W // 2, 612), (W // 2, 796)], fill=(200, 192, 172), width=1)
    d.line([(MARGIN, 812), (W - MARGIN, 812)], fill=NAVY, width=2)

    # Sixth story, one band.
    y = 830
    text(d, (MARGIN, y), "THE GAMBIA", font(SANS_B, 17), RED)
    text(d, (MARGIN, y + 26), "Gambia votes as Barrow seeks a third term",
         font(SERIF_B, 27), INK)
    text(d, (MARGIN, y + 58),
         "Voters go to the polls in the presidential election amid economic strain.",
         font(SANS, 18), GREY)
    d.line([(MARGIN, 914), (W - MARGIN, 914)], fill=NAVY, width=2)

    # The Day in Numbers panel.
    d.rectangle([0, 920, W, 1000], fill=NAVY)
    centered(d, 928, "THE DAY IN NUMBERS", font(SANS_B, 15), GOLD)
    nums = [("30", "HOSTAGES SEIZED IN PAKISTAN"),
            ("26", "KILLED IN FUJIAN TUNNEL FIRE"),
            ("5", "KILLED IN SAROV BLAST")]
    third = W // 3
    for i, (num, label) in enumerate(nums):
        cx = third * i + third // 2
        centered(d, 948, num, font(SERIF_B, 30), GOLD, cx=cx)
        centered(d, 982, label, font(SANS, 13), WHITE, cx=cx)
        if i:
            d.line([(third * i, 950), (third * i, 994)],
                   fill=(90, 105, 140), width=1)

    # Footer.
    centered(d, 1006, "THE DAILY GLOBE  ·  SATURDAY, 5 DECEMBER 2026",
             font(SANS, 13), GREY)

    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or os.path.dirname(
        os.path.abspath(__file__))
    os.makedirs(out_dir, exist_ok=True)
    img.save(os.path.join(out_dir, "entry.png"))


if __name__ == "__main__":
    main()
