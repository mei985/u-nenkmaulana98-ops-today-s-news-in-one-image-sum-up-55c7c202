#!/usr/bin/env python3
"""Render 'The World in One Page — Monday 7 December 2026'.

A one-page world-news front page drawn entirely with Pillow shapes and
text. No external images, no network access, no randomness: the output is
fully deterministic.
"""
import os
from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 1024
MARGIN = 36
CW = W - 2 * MARGIN  # 952

SERIF = "/usr/share/fonts/truetype/noto/NotoSerif-Regular.ttf"
SERIF_B = "/usr/share/fonts/truetype/noto/NotoSerif-Bold.ttf"
SERIF_I = "/usr/share/fonts/truetype/noto/NotoSerif-Italic.ttf"
SANS = "/usr/share/fonts/truetype/noto/NotoSans-Regular.ttf"
SANS_B = "/usr/share/fonts/truetype/noto/NotoSans-Bold.ttf"

INK = (18, 18, 18)
PAPER = (250, 248, 241)
RED = (158, 28, 28)
GREY = (96, 92, 86)
RULE = (60, 58, 54)
NAVY = (24, 38, 66)
AMBER = (214, 148, 52)


def font(path, size):
    return ImageFont.truetype(path, size)


def wrap(draw, text, fnt, max_w):
    """Greedy word wrap; returns list of lines that fit max_w."""
    lines, cur = [], ""
    for word in text.split():
        trial = (cur + " " + word).strip()
        if draw.textlength(trial, font=fnt) <= max_w:
            cur = trial
        else:
            if cur:
                lines.append(cur)
            cur = word
    if cur:
        lines.append(cur)
    return lines


def draw_wrapped(draw, text, fnt, x, y, max_w, fill=INK, leading=None):
    lines = wrap(draw, text, fnt, max_w)
    lh = leading or int(fnt.size * 1.32)
    for ln in lines:
        draw.text((x, y), ln, font=fnt, fill=fill)
        y += lh
    return y, lines


def centre(draw, text, fnt, cx, y, fill=INK):
    w = draw.textlength(text, font=fnt)
    draw.text((cx - w / 2, y), text, font=fnt, fill=fill)
    return y + int(fnt.size * 1.3)


def rule(draw, y, x0, x1, width=2, fill=RULE):
    draw.line([(x0, y), (x1, y)], fill=fill, width=width)
    return y


def draw_illustration(draw, x, y, w, h):
    """Stylised dusk skyline over Jerusalem: gradient sky, moon, dome,
    Knesset-like block, clock tower showing midnight. All Pillow shapes."""
    # sky gradient: deep navy top -> amber horizon
    top = (22, 34, 62)
    bot = (214, 148, 66)
    for i in range(h):
        t = i / max(h - 1, 1)
        c = tuple(int(top[k] + (bot[k] - top[k]) * t) for k in range(3))
        draw.line([(x, y + i), (x + w, y + i)], fill=c)
    # stars
    stars = [(18, 22), (70, 12), (120, 30), (170, 14), (230, 26), (300, 10),
             (330, 34), (52, 48), (255, 48), (140, 52), (200, 60)]
    for sx, sy in stars:
        draw.ellipse([x + sx - 2, y + sy - 2, x + sx + 2, y + sy + 2],
                     fill=(245, 240, 220))
    # full moon (upper left, clear of the clock tower)
    mx, my, mr = x + 58, y + 46, 24
    draw.ellipse([mx - mr, my - mr, mx + mr, my + mr], fill=(246, 238, 214))
    draw.ellipse([mx - mr + 8, my - mr + 10, mx - mr + 18, my - mr + 20],
                 fill=(228, 216, 188))
    # distant skyline silhouette
    base = y + h
    draw.rectangle([x, base - 46, x + w, base], fill=(38, 44, 66))
    # dome (Dome of the Rock style)
    dx = x + 96
    draw.rectangle([dx - 34, base - 84, dx + 34, base - 46], fill=(30, 36, 56))
    draw.pieslice([dx - 30, base - 122, dx + 30, base - 62], 180, 360,
                  fill=(52, 62, 92))
    draw.line([(dx, base - 126), (dx, base - 110)], fill=(214, 148, 52),
              width=3)
    # minaret
    draw.rectangle([x + 170, base - 108, x + 180, base - 46], fill=(30, 36, 56))
    draw.polygon([(x + 168, base - 108), (x + 182, base - 108),
                  (x + 175, base - 124)], fill=(52, 62, 92))
    # Knesset-like block with columns
    kx = x + 210
    draw.rectangle([kx, base - 96, kx + 128, base - 46], fill=(44, 50, 74))
    draw.polygon([(kx - 8, base - 96), (kx + 136, base - 96),
                  (kx + 64, base - 118)], fill=(52, 62, 92))
    for i in range(5):
        cx0 = kx + 14 + i * 24
        draw.rectangle([cx0, base - 88, cx0 + 8, base - 46], fill=(214, 148, 52))
    # clock tower showing midnight
    tx = x + w - 44
    draw.rectangle([tx - 16, base - 132, tx + 16, base - 46], fill=(30, 36, 56))
    draw.ellipse([tx - 20, base - 168, tx + 20, base - 128],
                 fill=(246, 238, 214), outline=(30, 36, 56), width=2)
    draw.line([(tx, base - 148), (tx, base - 162)], fill=(158, 28, 28),
              width=3)
    # ground line
    draw.rectangle([x, base - 4, x + w, base], fill=(20, 24, 40))
    draw.rectangle([x, y, x + w, y + h], outline=(18, 18, 18), width=2)


def main():
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)
    x0, x1 = MARGIN, W - MARGIN

    # ---------- masthead ----------
    y = 24
    f_title = font(SERIF_B, 60)
    centre(d, "THE WORLD IN ONE PAGE", f_title, W // 2, y)
    y = 24 + 72
    rule(d, y, x0, x1, 3)
    y += 8
    f_date = font(SANS_B, 21)
    centre(d, "MONDAY  7  DECEMBER  2026", f_date, W // 2, y, fill=RED)
    y += 30
    f_sub = font(SERIF_I, 18)
    centre(d, "The day's news in a single page  ·  No. 341  ·  One world, one page",
           f_sub, W // 2, y, fill=GREY)
    y += 28
    rule(d, y, x0, x1, 3)
    y += 4
    rule(d, y, x0, x1, 1)
    y += 12

    # ---------- lead story ----------
    lead_x, lead_w = x0, 556
    ill_x, ill_w = x0 + 580, CW - 580  # 372
    f_kick = font(SANS_B, 14)
    d.text((lead_x, y), "ISRAEL  ·  AT A CROSSROADS", font=f_kick, fill=RED)
    y += 22
    f_head = font(SERIF_B, 36)
    hy = y
    for ln in ["Eisenkot's midnight deadline",
               "to end the Netanyahu era"]:
        d.text((lead_x, hy), ln, font=f_head, fill=INK)
        hy += 46
    deck = ("Gadi Eisenkot, the former army chief, has until midnight tonight "
            "to tell President Isaac Herzog he has formed a government — or "
            "ask for two more weeks.")
    hy, _ = draw_wrapped(d, deck, font(SERIF, 21), lead_x, hy + 6, lead_w,
                          leading=28)
    body = ("After the 27 October election gave no bloc a majority, his Yashar "
            "party gained six lawmakers — but he was still short of the 61 "
            "seats needed in the 120-seat Knesset. If he fails, Netanyahu "
            "could get the next chance, or Israel could face new elections "
            "as early as January.")
    hy, _ = draw_wrapped(d, body, font(SANS, 16), lead_x, hy + 8, lead_w,
                          leading=22)
    lead_bottom = hy

    # illustration panel, aligned with the lead block top
    ill_y = y - 22  # aligns with kicker line
    ill_h = 216
    draw_illustration(d, ill_x, ill_y, ill_w, ill_h)
    cap_y = ill_y + ill_h + 8
    f_cap = font(SERIF_I, 14)
    cap_y, _ = draw_wrapped(
        d, "Illustration: the Knesset at the midnight hour — the deadline "
           "for a new government.", f_cap, ill_x, cap_y, ill_w, fill=GREY,
        leading=18)
    ill_bottom = cap_y

    y = max(lead_bottom, ill_bottom) + 12
    rule(d, y, x0, x1, 2)
    y += 12

    # ---------- section header ----------
    f_sec = font(SANS_B, 16)
    d.text((x0, y), "THE WORLD IN BRIEF", font=f_sec, fill=INK)
    d.text((x1 - d.textlength("6 STORIES  ·  5–7 DECEMBER", font=f_sec), y),
           "6 STORIES  ·  5–7 DECEMBER", font=f_sec, fill=GREY)
    y += 26
    rule(d, y, x0, x1, 1)
    y += 10

    # ---------- story grid: 2 cols x 3 rows ----------
    stories = [
        ("GAZA", "Israel says it targeted Hamas military chief in Gaza strike",
         "An overnight strike aimed at Nafez Sabih, head of Hamas's "
         "Al-Qassam Brigades; reports differed on whether he was killed."),
        ("UNITED STATES", "F-16 down near Hormuz; pilot rescued",
         "A U.S. F-16 went down over the Strait of Hormuz; the pilot was "
         "rescued. Friendly fire is under investigation, officials told "
         "NBC News."),
        ("BUSINESS", "Buffett laid to rest in Omaha",
         "Warren Buffett, who died on 1 December at 96, was buried on 3 "
         "December in a small family ceremony, his son Howard told the AP."),
        ("HEALTH", "Congo Ebola deaths pass 6,000",
         "6,025 have died and 12,254 have been infected since mid-May, "
         "Congo's Health Ministry said — the deadliest in its history."),
        ("WASHINGTON", "Shutdown clock ticks toward 11 December",
         "Federal funding runs out Friday. Senators grew more optimistic "
         "about a deal, Reuters reported, despite a row over Iran-war "
         "limits."),
        ("MARKETS", "Fed set to raise rates this week",
         "Employers cut 6,000 U.S. jobs in November. Traders still expect a "
         "quarter-point Fed rise at the 8–9 December meeting."),
    ]
    col_w = (CW - 24) // 2
    row_h = 102
    grid_top = y
    for i, (kick, head, body_txt) in enumerate(stories):
        r, c = divmod(i, 2)
        sx = x0 + c * (col_w + 24)
        sy = grid_top + r * row_h
        d.text((sx, sy), kick, font=f_kick, fill=RED)
        hy2 = sy + 20
        f_h2 = font(SERIF_B, 18)
        hl = wrap(d, head, f_h2, col_w)
        assert len(hl) <= 2, f"headline too long: {head}"
        for ln in hl:
            d.text((sx, hy2), ln, font=f_h2, fill=INK)
            hy2 += 23
        f_b2 = font(SANS, 13)
        bl = wrap(d, body_txt, f_b2, col_w)
        assert len(bl) <= 2, f"body too long: {body_txt}"
        for ln in bl:
            d.text((sx, hy2), ln, font=f_b2, fill=(52, 50, 46))
            hy2 += 17
        # vertical divider between columns
        if c == 0:
            d.line([(x0 + col_w + 12, sy + 2),
                    (x0 + col_w + 12, sy + row_h - 12)], fill=(200, 196, 188),
                   width=1)
    y = grid_top + 3 * row_h + 4
    rule(d, y, x0, x1, 2)
    y += 10

    # ---------- Also Today strip (2 columns x 3 rows) ----------
    f_also_h = font(SANS_B, 15)
    d.text((x0, y), "ALSO TODAY", font=f_also_h, fill=RED)
    y += 22
    also = [
        "Gambia votes; Barrow seeks a third term.",
        "Saudi coalition hits back at the Houthis.",
        "Schumer will not seek re-election in 2028.",
        "Bank of Japan set to lift rates to 1.5%.",
        "Le Pen meets Meloni in Rome.",
        "Bondi arrest before Hanukkah vigil.",
    ]
    f_also = font(SANS, 14)
    ay = y
    for j, item in enumerate(also):
        ax = x0 + (j % 2) * (col_w + 24)
        ayy = y + (j // 2) * 19
        assert d.textlength("•  " + item, font=f_also) <= col_w, item
        d.text((ax, ayy), "•  " + item, font=f_also, fill=(52, 50, 46))
    y = y + 3 * 19 + 8
    rule(d, y, x0, x1, 1)
    y += 8

    # ---------- sources footer ----------
    f_src = font(SANS, 12)
    src = ("Sources: Associated Press · Reuters · NBC News · Bureau of Labor "
           "Statistics · Congo Health Ministry · The Guardian. Headlines "
           "summarised from reporting published 5–7 December 2026. "
           "Compiled Monday 7 December 2026.")
    y, _ = draw_wrapped(d, src, f_src, x0, y, CW, fill=GREY, leading=15)
    print("final y =", y, "bottom margin =", H - y)

    out = os.path.join(os.path.dirname(os.path.abspath(__file__)),
                       "entry.png")
    img.save(out, optimize=True)
    print("saved", out, img.size)


if __name__ == "__main__":
    main()
