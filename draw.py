"""PIL renderer for the News Image 3 Dec 2026 front page. Fresh code, written
in this session. Newspaper front page, 1024x1024, deterministic (no random,
no time, no network). Readability first: fewer, larger panels than our
29 Nov entry (which lost on 'dense grid, tiny icons and small type')."""

import os

from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 1024
PAPER = (247, 243, 232)
INK = (28, 26, 23)
RED = (164, 31, 34)
PANEL_BG = (255, 253, 246)
GREY = (90, 86, 78)
LINE = (28, 26, 23)

BADGE_FILL = {
    "OFFICIAL": (27, 110, 60),
    "CONFIRMED": (31, 78, 121),
    "REPORTED": (138, 109, 27),
    "CLAIM": (158, 43, 37),
}

# Fonts are vendored in the repo (fonts/) — the grader's minimal image has
# no system font directory, so never load from an absolute system path.
FONT_DIR = os.path.join(os.path.dirname(os.path.abspath(__file__)), "fonts")


def font(name, size):
    return ImageFont.truetype(os.path.join(FONT_DIR, name), size)


def F_SERIF_B(s):
    return font("DejaVuSerif-Bold.ttf", s)


def F_SANS_B(s):
    return font("DejaVuSans-Bold.ttf", s)


def F_SANS(s):
    return font("DejaVuSans.ttf", s)


def wrap(text, fnt, width):
    """Greedy word wrap; returns list of lines that fit width."""
    words, lines, cur = text.split(), [], ""
    for w in words:
        trial = (cur + " " + w).strip()
        if fnt.getlength(trial) <= width:
            cur = trial
        else:
            if cur:
                lines.append(cur)
            cur = w
    if cur:
        lines.append(cur)
    return lines


def draw_badge(d, x, y, badge):
    f = F_SANS_B(8)
    w = int(f.getlength(badge)) + 8
    d.rounded_rectangle([x, y, x + w, y + 11], radius=2, fill=BADGE_FILL[badge])
    d.text((x + 4, y + 1), badge, font=f, fill=(255, 255, 255))
    return w


def text_fit(d, x, y, text, fnt, max_w, fill=INK):
    """Draw text, truncating with ellipsis if it exceeds max_w."""
    if fnt.getlength(text) <= max_w:
        d.text((x, y), text, font=fnt, fill=fill)
        return
    while text and fnt.getlength(text + "…") > max_w:
        text = text[:-1]
    d.text((x, y), text + "…", font=fnt, fill=fill)


# ---------------------------------------------------------------- scenes
def draw_scene(d, box, kind, big=None):
    import math
    x0, y0, x1, y1 = box
    w, h = x1 - x0, y1 - y0
    cx, cy = (x0 + x1) // 2, (y0 + y1) // 2
    if kind == "kyiv":
        d.rectangle(box, fill=(38, 54, 86))
        g = max(4, h // 4)
        d.rectangle([x0, y1 - g, x1, y1], fill=(24, 32, 54))
        for bx, bw, bh in [(0.05, 0.12, 0.55), (0.20, 0.10, 0.75), (0.33, 0.14, 0.45),
                           (0.50, 0.09, 0.65), (0.63, 0.13, 0.55), (0.80, 0.11, 0.8)]:
            bh_px = int((h - g) * bh)
            d.rectangle([x0 + w * bx, y1 - g - bh_px, x0 + w * (bx + bw), y1 - g],
                        fill=(70, 82, 118))
        bx, by = x0 + w * 0.74, y0 + h * 0.32
        for i in range(8):
            a = i * math.pi / 4
            d.line([bx, by, bx + 18 * math.cos(a), by + 18 * math.sin(a)],
                   fill=(255, 176, 32), width=3)
        d.ellipse([bx - 9, by - 9, bx + 9, by + 9], fill=(255, 196, 66))
        if big:
            d.text((x1 - 78, y0 + 4), big, font=F_SANS_B(40), fill=(255, 255, 255))
    elif kind == "capitol":
        d.rectangle(box, fill=(233, 226, 205))
        d.ellipse([cx - 30, y0 + 4, cx + 30, y0 + h * 0.55], fill=(250, 248, 240))
        d.rectangle([cx - 46, y0 + h * 0.45, cx + 46, y1 - 4], fill=(250, 248, 240))
        for i in range(5):
            px = cx - 38 + i * 19
            d.rectangle([px, y0 + h * 0.55, px + 6, y1 - 4], fill=(200, 192, 168))
        d.rectangle([cx - 2, y0, cx + 2, y0 + 8], fill=(164, 31, 34))
    elif kind == "nato":
        d.rectangle(box, fill=(24, 44, 84))
        r = max(8, h // 2 - 6)
        for i in range(12):
            a = i * math.pi / 6 - math.pi / 2
            px, py = cx + r * math.cos(a), cy + r * math.sin(a)
            d.ellipse([px - 3, py - 3, px + 3, py + 3], fill=(255, 214, 64))
    elif kind == "flags":
        d.rectangle(box, fill=(178, 34, 34))
        d.rectangle([x0 + 14, y0 + 10, x0 + 14 + 52, y0 + 34], fill=(222, 41, 16))
        for sx, sy in [(28, 16), (38, 20), (48, 16)]:
            d.text((x0 + sx, y0 + sy), "★", font=F_SANS(9), fill=(255, 222, 0))
        d.rectangle([x1 - 66, y0 + 10, x1 - 14, y0 + 34], fill=(255, 255, 255))
        d.ellipse([x1 - 52, y0 + 14, x1 - 28, y0 + 30], fill=(206, 17, 38))
    elif kind == "island":
        d.rectangle(box, fill=(46, 110, 74))
        d.polygon([(x0 + 18, y1 - 12), (x0 + 44, y0 + 12), (x0 + 84, y0 + 18),
                   (x0 + 110, y0 + 30), (x0 + 92, y1 - 10), (x0 + 48, y1 - 8)],
                  fill=(120, 178, 110))
        d.ellipse([x0 + 52, y0 + 16, x0 + 62, y0 + 26], fill=(255, 214, 64))
    elif kind == "storm":
        d.rectangle(box, fill=(70, 96, 122))
        d.ellipse([x0 + 16, y0 + 8, x0 + 56, y0 + 30], fill=(226, 232, 236))
        d.ellipse([x0 + 40, y0 + 4, x0 + 84, y0 + 28], fill=(240, 244, 248))
        for i in range(5):
            px = x0 + 24 + i * 14
            d.line([px, y0 + 32, px - 4, y0 + 44], fill=(180, 205, 225), width=2)
        d.arc([x0 + 10, y1 - 18, x0 + 110, y1 + 8], 180, 360, fill=(255, 255, 255), width=3)
    elif kind == "court":
        d.rectangle(box, fill=(214, 198, 160))
        d.polygon([(cx - 48, y0 + 12), (cx + 48, y0 + 12), (cx, y0 - 2)], fill=(122, 96, 62))
        for i in range(4):
            px = cx - 40 + i * 24
            d.rectangle([px, y0 + 16, px + 8, y1 - 6], fill=(250, 246, 234))
        d.rectangle([x0 + 8, y1 - 8, x1 - 8, y1 - 4], fill=(122, 96, 62))
    elif kind == "vial":
        d.rectangle(box, fill=(24, 110, 102))
        d.rectangle([cx - 12, y0 + 8, cx + 12, y1 - 8], fill=(230, 244, 242))
        d.rectangle([cx - 12, y0 + 8, cx + 12, y0 + 16], fill=(180, 60, 50))
        d.rectangle([cx - 4, y0 + 22, cx + 4, y0 + 34], fill=(180, 60, 50))
        d.rectangle([cx + 18, y0 + 20, cx + 30, y0 + 32], fill=(255, 255, 255))
        d.rectangle([cx + 22, y0 + 16, cx + 26, y0 + 36], fill=(255, 255, 255))
    elif kind == "church":
        d.rectangle(box, fill=(96, 78, 128))
        d.rectangle([cx - 40, y0 + 22, cx + 40, y1 - 6], fill=(240, 234, 220))
        d.polygon([(cx - 44, y0 + 22), (cx + 44, y0 + 22), (cx, y0 + 4)], fill=(200, 60, 50))
        d.rectangle([cx - 3, y0 - 2, cx + 3, y0 + 8], fill=(255, 214, 64))
        d.rectangle([cx - 6, y0 + 30, cx + 6, y1 - 6], fill=(120, 90, 60))
    elif kind == "missile":
        d.rectangle(box, fill=(196, 164, 110))
        d.line([x0 + 12, y1 - 12, x1 - 30, y0 + 12], fill=(90, 70, 40), width=4)
        d.polygon([(x1 - 30, y0 + 12), (x1 - 8, y0 + 6), (x1 - 14, y0 + 22)], fill=(60, 50, 40))
        for i in range(4):
            px, py = x0 + 22 + i * 12, y1 - 20 - i * 7
            d.ellipse([px - 3, py - 3, px + 3, py + 3], fill=(255, 255, 255))
    elif kind == "chip":
        d.rectangle(box, fill=(18, 64, 44))
        d.rectangle([cx - 20, cy - 20, cx + 20, cy + 20], fill=(40, 110, 78),
                    outline=(160, 220, 190), width=2)
        d.rectangle([cx - 8, cy - 8, cx + 8, cy + 8], fill=(160, 220, 190))
        for i in range(4):
            d.line([cx - 20 + i * 13, cy - 28, cx - 20 + i * 13, cy - 20],
                   fill=(160, 220, 190), width=2)
            d.line([cx - 20 + i * 13, cy + 20, cx - 20 + i * 13, cy + 28],
                   fill=(160, 220, 190), width=2)
    elif kind == "ball":
        d.rectangle(box, fill=(204, 102, 26))
        d.ellipse([cx - 22, cy - 22, cx + 22, cy + 22], fill=(232, 122, 36),
                  outline=(120, 50, 10), width=2)
        d.line([cx - 22, cy, cx + 22, cy], fill=(120, 50, 10), width=2)
        d.line([cx, cy - 22, cx, cy + 22], fill=(120, 50, 10), width=2)
        d.arc([cx - 22, cy - 22, cx + 22, cy + 22], 300, 60, fill=(120, 50, 10), width=2)
    else:
        d.rectangle(box, fill=(200, 196, 184))


# ---------------------------------------------------------------- map
CONTINENTS = {
    "n_america": [(-168, 66), (-140, 70), (-125, 72), (-110, 73), (-95, 80), (-85, 70),
                  (-75, 62), (-60, 55), (-55, 47), (-65, 44), (-75, 39), (-80, 32),
                  (-90, 21), (-97, 16), (-105, 20), (-115, 28), (-125, 40),
                  (-125, 49), (-140, 60), (-158, 58)],
    "greenland": [(-55, 60), (-45, 60), (-40, 64), (-30, 68), (-20, 70),
                  (-25, 76), (-40, 76), (-55, 72), (-58, 64)],
    "s_america": [(-80, 10), (-75, 5), (-65, 0), (-55, -5), (-40, -10), (-35, -20),
                  (-45, -28), (-55, -35), (-65, -45), (-70, -52), (-73, -40),
                  (-75, -30), (-80, -18), (-80, -5)],
    "europe": [(-10, 36), (-5, 43), (0, 46), (5, 50), (8, 55), (10, 58), (18, 56),
               (21, 55), (24, 60), (28, 62), (30, 70), (35, 68), (40, 65), (45, 60),
               (40, 55), (35, 50), (30, 45), (28, 41), (23, 40), (19, 42), (12, 44),
               (8, 44), (3, 42), (0, 39), (-5, 36)],
    "africa": [(-17, 15), (-10, 30), (0, 35), (10, 37), (20, 32), (30, 31), (35, 28),
               (40, 15), (48, 11), (51, 10), (45, 0), (40, -10), (35, -20), (30, -28),
               (20, -35), (15, -30), (12, -18), (9, -5), (9, 4), (-8, 5), (-13, 8)],
    "asia": [(40, 68), (50, 70), (60, 72), (70, 72), (80, 73), (90, 75), (100, 76),
             (110, 76), (120, 73), (130, 72), (140, 72), (150, 70), (158, 66),
             (162, 60), (158, 55), (150, 60), (142, 55), (140, 45), (135, 42),
             (130, 38), (127, 35), (122, 32), (120, 28), (110, 20), (108, 12),
             (105, 8), (100, 8), (98, 12), (95, 16), (92, 20), (88, 22), (85, 19),
             (80, 15), (77, 8), (75, 12), (72, 20), (68, 23), (65, 25), (60, 25),
             (57, 26), (55, 28), (52, 28), (50, 30), (48, 30), (45, 32), (42, 35),
             (40, 38), (40, 42), (38, 45), (35, 48), (32, 50), (30, 55), (28, 60),
             (30, 65), (35, 68)],
    "se_asia": [(95, 5), (100, 8), (103, 2), (105, -2), (110, -6), (115, -8),
                (120, -10), (125, -9), (130, -5), (135, -3), (140, -4), (138, -8),
                (132, -10), (125, -10), (118, -8), (112, -7), (105, -6), (100, -2)],
    "australia": [(113, -22), (114, -30), (115, -35), (120, -34), (125, -32),
                  (130, -32), (135, -35), (140, -38), (145, -38), (150, -37),
                  (153, -32), (153, -27), (150, -22), (146, -19), (142, -15),
                  (142, -11), (137, -12), (135, -15), (132, -12), (130, -13),
                  (126, -14), (122, -17), (118, -20)],
}


def draw_map(d, box, pins):
    x0, y0, x1, y1 = box
    d.rectangle(box, fill=(214, 228, 236))
    mx0, my0, mx1, my1 = x0 + 4, y0 + 4, x1 - 4, y1 - 4
    mw, mh = mx1 - mx0, my1 - my0

    def proj(lon, lat):
        return (mx0 + (lon + 180) / 360 * mw, my0 + (60 - lat) / 120 * mh)

    for pts in CONTINENTS.values():
        d.polygon([proj(lon, lat) for lon, lat in pts], fill=(196, 178, 138),
                  outline=(120, 104, 74))
    for n, (lon, lat) in sorted(pins.items()):
        px, py = proj(lon, lat)
        d.ellipse([px - 8, py - 8, px + 8, py + 8], fill=RED, outline=(255, 255, 255), width=1)
        f = F_SANS_B(8)
        t = str(n)
        d.text((px - f.getlength(t) / 2, py - 5), t, font=f, fill=(255, 255, 255))


# ---------------------------------------------------------------- panels
def hero_panel(d, box, story, lead=False):
    """Draw one hero panel. Content is capped so nothing ever overlaps the
    source line pinned at the panel bottom (the 29 Nov loss cause)."""
    from news_spec import WHY_IT_MATTERS
    n, head, sub, region, field, badge, source, scene, big = story
    x0, y0, x1, y1 = box
    w = x1 - x0
    src_y = y1 - 12  # source line baseline row
    d.rectangle(box, fill=PANEL_BG, outline=LINE, width=1)
    scene_h = 52 if lead else 46
    draw_scene(d, (x0 + 1, y0 + 1, x1 - 1, y0 + 1 + scene_h), scene, big)
    y = y0 + scene_h + 4
    d.text((x0 + 6, y), f"{region} · {field}", font=F_SANS_B(10), fill=RED)
    y += 12
    hf = F_SANS_B(21 if lead else (15 if w >= 300 else 14))
    hl = wrap(head, hf, w - 12)[:2]
    step = 23 if lead else 16
    for ln in hl:
        d.text((x0 + 6, y), ln, font=hf, fill=INK)
        y += step
    sf = F_SANS(12 if lead else 11)
    sub_lines = wrap(sub, sf, w - 12)[:2]
    step = 14 if lead else 12
    glyph = 12 if lead else 11
    reserve = 12 if n in WHY_IT_MATTERS else 0
    for ln in sub_lines:
        if y + glyph > src_y - reserve:
            break  # never let body text touch the source line
        d.text((x0 + 6, y), ln, font=sf, fill=INK)
        y += step
    if n in WHY_IT_MATTERS and y + 11 <= src_y - 1:
        d.text((x0 + 6, y), WHY_IT_MATTERS[n], font=F_SANS(10), fill=GREY)
    d.text((x0 + 6, src_y), "Source: " + source, font=F_SANS(10), fill=GREY)
    draw_badge(d, x1 - 62, src_y - 1, badge)


def render():
    from news_spec import (MASTHEAD_TITLE, MASTHEAD_DATE, MASTHEAD_BREADTH,
                           MASTHEAD_SUB, HERO, DAY_NUMBERS, LISTED,
                           REGION_STRIP, DATE_CHECK_LEFT_OUT, DATE_CHECK_NEXT,
                           HOW_SURE, FOOTER_NOTE, PINS)
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)
    M = 8  # margin

    # ---- masthead (y 8..~112)
    d.text((W // 2, M), MASTHEAD_TITLE, font=F_SERIF_B(40), fill=INK, anchor="ma")
    d.text((W // 2, M + 44), MASTHEAD_DATE, font=F_SANS_B(18), fill=INK, anchor="ma")
    d.line([M, M + 66, W - M, M + 66], fill=RED, width=3)
    d.text((W // 2, M + 72), MASTHEAD_BREADTH, font=F_SANS_B(13), fill=RED, anchor="ma")
    d.text((W // 2, M + 89), MASTHEAD_SUB, font=F_SANS(11), fill=GREY, anchor="ma")

    # ---- lead row (2 big panels), y 118..288
    y_lead, lead_h = 118, 170
    hero_panel(d, (M, y_lead, 600, y_lead + lead_h), HERO[0], lead=True)
    hero_panel(d, (608, y_lead, W - M, y_lead + lead_h), HERO[1], lead=True)

    # ---- Day in Numbers band, y 292..352
    y0 = y_lead + lead_h + 4
    d.rectangle([M, y0, W - M, y0 + 60], fill=(28, 26, 23))
    d.text((M + 8, y0 + 4), "DAY IN NUMBERS", font=F_SANS_B(10), fill=(255, 214, 64))
    cw = (W - 2 * M) // 6
    for i, (num, lab) in enumerate(DAY_NUMBERS):
        cx = M + i * cw + cw // 2
        d.text((cx, y0 + 16), num, font=F_SANS_B(22), fill=(255, 255, 255), anchor="ma")
        for j, ln in enumerate(wrap(lab, F_SANS(9), cw - 10)):
            d.text((cx, y0 + 40 + j * 10), ln, font=F_SANS(9),
                   fill=(200, 196, 184), anchor="ma")

    # ---- hero rows 2, 3, 4 (130px each)
    def hero_row(y_top, stories, widths):
        x = M
        for st, wd in zip(stories, widths):
            hero_panel(d, (x, y_top, x + wd, y_top + 130), st)
            x += wd + 8

    y_r2 = y0 + 64
    hero_row(y_r2, HERO[2:5], [328, 328, 328])
    y_r3 = y_r2 + 134
    hero_row(y_r3, HERO[5:8], [328, 328, 328])
    y_r4 = y_r3 + 134
    hero_row(y_r4, HERO[8:12], [244, 244, 244, 244])

    # ---- region strip
    y_rs = y_r4 + 134
    d.rectangle([M, y_rs, W - M, y_rs + 26], fill=(164, 31, 34))
    d.text((W // 2, y_rs + 7), REGION_STRIP, font=F_SANS_B(11),
           fill=(255, 255, 255), anchor="ma")

    # ---- bottom block, y 788..1016
    y_b = y_rs + 30
    d.text((M, y_b), "ALSO ON THURSDAY 3 DECEMBER — 30 MORE STORIES, EACH WITH ITS SOURCE",
           font=F_SANS_B(11), fill=INK)
    d.line([M, y_b + 16, 700, y_b + 16], fill=LINE, width=1)
    col_w = 342
    for i, (n, text, source, badge) in enumerate(LISTED):
        col = i // 15
        row = i % 15
        x = M + col * (col_w + 8)
        y = y_b + 20 + row * 12.5
        d.line([x, y + 1, x + 2, y + 11], fill=BADGE_FILL[badge], width=2)
        bw = 46
        text_fit(d, x + 5, y, f"{n}. {text} — {source}", F_SANS(9),
                 col_w - 5 - bw - 4, fill=INK)
        d.text((x + col_w - bw, y + 1), badge, font=F_SANS_B(8), fill=BADGE_FILL[badge])
    ly = y_b + 20 + 15 * 12.5 + 3
    d.text((M, ly), HOW_SURE, font=F_SANS(9), fill=GREY)
    d.text((M, ly + 11), FOOTER_NOTE, font=F_SANS(9), fill=GREY)

    # right column: map + date check
    rx0, rx1 = 708, W - M
    d.text((rx0, y_b), "WHERE IT HAPPENED — schematic, not to scale",
           font=F_SANS_B(10), fill=INK)
    draw_map(d, (rx0, y_b + 15, rx1, y_b + 97), PINS)
    y_dc = y_b + 100
    d.rectangle([rx0, y_dc, rx1, 1016], fill=(255, 253, 246), outline=LINE, width=1)
    yy = y_dc + 4
    d.text((rx0 + 6, yy), "DATE CHECK", font=F_SANS_B(11), fill=RED)
    yy += 13
    d.text((rx0 + 6, yy), "LEFT OUT as other days' news:", font=F_SANS_B(9), fill=INK)
    yy += 11
    for item in DATE_CHECK_LEFT_OUT:
        d.text((rx0 + 6, yy), "×  " + item, font=F_SANS(8.5), fill=INK)
        yy += 9
    yy += 1
    d.text((rx0 + 6, yy), "STILL TO COME:", font=F_SANS_B(9), fill=INK)
    yy += 11
    for item in DATE_CHECK_NEXT:
        d.text((rx0 + 6, yy), "→  " + item, font=F_SANS(8.5), fill=INK)
        yy += 9

    return img
