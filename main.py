#!/usr/bin/env python3
"""Sum up 28 November 2026 world news in one image.

Deterministic, no network: draws a 1024x1024 PNG with PIL only.
Writes to /output/entry.png (and to ./output/entry.png as a fallback
copy for local runs is NOT done - only /output, as the rules require).
"""
import os
from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 1024
BOLD = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
REG = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"


def font(path, size):
    return ImageFont.truetype(path, size)


def wrap(draw, text, fnt, max_w):
    words = text.split()
    lines, cur = [], ""
    for w in words:
        trial = (cur + " " + w).strip()
        if draw.textlength(trial, font=fnt) <= max_w:
            cur = trial
        else:
            if cur:
                lines.append(cur)
            cur = w
    if cur:
        lines.append(cur)
    return lines


def draw_wrapped(draw, x, y, text, fnt, max_w, fill, spacing=4):
    lines = wrap(draw, text, fnt, max_w)
    for line in lines:
        draw.text((x, y), line, font=fnt, fill=fill)
        y += fnt.size + spacing
    return y


def panel(draw, x, y, w, h, tag, tag_col, headline, body, big, big_col):
    # card
    draw.rounded_rectangle([x, y, x + w, y + h], radius=14, fill="white",
                           outline="#C9CDD6", width=2)
    draw.rounded_rectangle([x, y, x + w, y + 34], radius=14, fill=tag_col)
    draw.rectangle([x, y + 20, x + w, y + 34], fill=tag_col)
    draw.text((x + 14, y + 7), tag, font=font(BOLD, 15), fill="white")
    # big symbol / number on the left (shrink long numbers so they fit)
    draw.ellipse([x + 14, y + 52, x + 86, y + 124], fill=big_col)
    big_size = 30 if len(big) <= 3 else 20
    draw.text((x + 50, y + 88), big, font=font(BOLD, big_size),
              fill="white", anchor="mm")
    tx = x + 102
    tw = w - 118
    ny = draw_wrapped(draw, tx, y + 48, headline, font(BOLD, 23), tw,
                      "#111827", spacing=2)
    draw_wrapped(draw, tx, ny + 4, body, font(REG, 16), tw, "#374151",
                 spacing=3)


def main():
    img = Image.new("RGB", (W, H), "#F2EFE6")
    d = ImageDraw.Draw(img)
    # header
    d.rectangle([0, 0, W, 148], fill="#10233F")
    d.rectangle([0, 148, W, 154], fill="#C8102E")
    d.text((24, 18), "THE WORLD IN ONE DAY", font=font(BOLD, 52),
           fill="white")
    d.text((24, 86), "SATURDAY 28 NOVEMBER 2026  •  SIX STORIES THAT DEFINED THE DAY",
           font=font(BOLD, 19), fill="#F2C14E")
    d.text((24, 114), "Every claim below was reported on 28 Nov 2026 by AP / Reuters.",
           font=font(REG, 15), fill="#C7D2E0")

    # LEAD - Afghanistan
    x, y, w, h = 24, 168, 976, 158
    d.rounded_rectangle([x, y, x + w, y + h], radius=14, fill="#7F1D1D")
    d.text((x + 18, y + 12), "LEAD  •  AFGHANISTAN — KUNAR",
           font=font(BOLD, 15), fill="#FECACA")
    d.text((x + 18, y + 38), "Blast beside a school",
           font=font(BOLD, 34), fill="white")
    d.text((x + 18, y + 82), "kills 7 students in Kunar",
           font=font(BOLD, 34), fill="white")
    d.text((x + 560, y + 38),
           "An explosion at a depot\nbeside a middle school\nin Asadabad. Dozens\nwere injured.",
           font=font(REG, 18), fill="#FEE2E2")
    d.ellipse([x + 880, y + 28, x + 958, y + 106], fill="#F2C14E")
    d.text((x + 919, y + 67), "7", font=font(BOLD, 40), fill="#7F1D1D",
           anchor="mm")
    d.text((x + 919, y + 112), "KILLED", font=font(BOLD, 13),
           fill="white", anchor="mm")

    # Grid 2 x 2 : Ukraine, Taiwan, Victoria, Myanmar
    gy, gh, gw = 342, 208, 480
    panel(d, 24, gy, gw, gh, "UKRAINE — WAR",
          "#1D4ED8",
          "Russia claims 1,246 drones downed; Kyiv offers a Black Sea ceasefire",
          "Moscow's overnight toll is its own claim, unverified. Kyiv says it shot down most of Russia's 162 drones.",
          "1,246", "#1D4ED8")
    panel(d, 520, gy, gw, gh, "TAIWAN — VOTE",
          "#0E7490",
          "Taiwan votes in local elections as China circles the island",
          "Voters chose mayors in 22 cities and counties. China sent 33 warplanes and 8 warships around Taiwan.",
          "22", "#0E7490")
    panel(d, 24, gy + 224, gw, gh, "AUSTRALIA — VICTORIA",
          "#15803D",
          "Labor loses Victoria after 12 years in power",
          "Premier Ben Carroll conceded. Liberal leader Jess Wilson is set to become the state's first popularly elected female premier.",
          "12", "#15803D")
    panel(d, 520, gy + 224, gw, gh, "MYANMAR — SCHOOL",
          "#B45309",
          "Airstrike on a village school kills at least 30",
          "Opposition and witnesses say the dead in Magway Region include an infant and several schoolchildren.",
          "30+", "#B45309")

    # Kenya - wide panel
    x, y, w, h = 24, 790, 976, 96
    d.rounded_rectangle([x, y, x + w, y + h], radius=14, fill="white",
                        outline="#C9CDD6", width=2)
    d.rounded_rectangle([x, y, x + w, y + 34], radius=14, fill="#6D28D9")
    d.rectangle([x, y + 20, x + w, y + 34], fill="#6D28D9")
    d.text((x + 14, y + 7), "KENYA — VERDICT", font=font(BOLD, 15),
           fill="white")
    d.text((x + 14, y + 46), "Cult leader guilty over 123 deaths",
           font=font(BOLD, 24), fill="#111827")
    d.text((x + 14, y + 76),
           "Paul Mackenzie told followers to fast to death in Shakahola forest.",
           font=font(REG, 15), fill="#374151")
    d.ellipse([x + 880, y + 44, x + 962, y + 88], fill="#6D28D9")
    d.text((x + 921, y + 66), "123", font=font(BOLD, 22), fill="white",
           anchor="mm")

    # Footer strip
    d.rounded_rectangle([24, 900, 1000, 1000], radius=12, fill="#10233F")
    d.text((40, 914), "ALSO TODAY",
           font=font(BOLD, 14), fill="#F2C14E")
    d.text((40, 936),
           "Spain votes Sunday in a snap election  •  Gaza: Israeli strike kills 2 MSF staff  •  Germany passes a €556bn budget for 2027",
           font=font(REG, 14), fill="white")
    d.text((40, 962), "Sources: AP, Reuters, 28 November 2026.  Figures shown are as reported; claims are labelled as claims.",
           font=font(REG, 12), fill="#C7D2E0")

    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    img.save(os.path.join(out_dir, "entry.png"), format="PNG",
             compress_level=6)


if __name__ == "__main__":
    main()
