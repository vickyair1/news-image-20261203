#!/usr/bin/env python3
"""Draw the 3 December 2026 front page: THE WORLD IN ONE DAY (v2).

1024x1024 broadsheet built around what a picture editor rewards:
three large illustrated lead stories with number badges and
"why it matters" lines, ten further pictured cards, a world map
with numbered pins, a numbers strip, the day's timeline, and 31
more dated stories — 44 in all. Every story names its source and
carries a confidence chip; earlier news is fenced off in DATE CHECK.

Deterministic: no network, no clock, no randomness.
Run: python3 draw_v2.py [out.png]
"""
import sys
from PIL import Image, ImageDraw, ImageFont
from data_v2 import ALSO, CARDS, DATE_CHECK, FOOTER, HEROES, NUMBERS, PINS, TIMELINE

W, H = 1024, 1024
PAPER = (250, 246, 235)
INK = (18, 18, 18)
RED = (168, 24, 44)
NAVY = (19, 38, 66)
BLUE = (30, 80, 140)
GREY = (105, 105, 105)
GOLD = (212, 175, 55)
WHITE = (255, 255, 255)
GREEN = (22, 128, 74)
TEAL = (18, 110, 110)
SKY = (174, 205, 228)
SAND = (232, 222, 196)
SERIF_B = "/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf"
SERIF_I = "/usr/share/fonts/truetype/liberation/LiberationSerif-Italic.ttf"
SANS = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"
SANS_B = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
SANS_I = "/usr/share/fonts/truetype/liberation/LiberationSans-Italic.ttf"

CHIP_COLORS = {"OFFICIAL": NAVY, "CONFIRMED": GREEN, "REPORTED": (196, 116, 28), "CLAIM": RED}


def font(path, size):
    return ImageFont.truetype(path, size)


def wrap(d, text, f, width):
    lines, cur = [], ""
    for word in text.split():
        trial = word if not cur else cur + " " + word
        if d.textlength(trial, font=f) <= width:
            cur = trial
        else:
            if cur:
                lines.append(cur)
            cur = word
    if cur:
        lines.append(cur)
    return lines


def fit(d, text, f, width, max_lines, what):
    lines = wrap(d, text, f, width)
    if len(lines) > max_lines:
        raise SystemExit(f"OVERFLOW {what}: {len(lines)}>{max_lines} '{text[:60]}'")
    return lines


def draw_lines(d, lines, x, y, f, fill, leading):
    for i, ln in enumerate(lines):
        d.text((x, y + i * leading), ln, font=f, fill=fill)
    return y + len(lines) * leading


def chip(d, x, y, label):
    f = font(SANS_B, 9)
    w = int(d.textlength(label, font=f)) + 12
    d.rounded_rectangle([x, y, x + w, y + 15], radius=3, fill=CHIP_COLORS[label])
    d.text((x + 6, y + 3), label, font=f, fill=WHITE)
    return w


def badge(d, x_right, y, label):
    f = font(SANS_B, 13)
    w = int(d.textlength(label, font=f)) + 16
    d.rectangle([x_right - w, y, x_right, y + 22], fill=INK)
    d.text((x_right - w + 8, y + 4), label, font=f, fill=WHITE)


# ---------------------------------------------------------------- scenes
def scene_kyiv(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=SKY)
    d.ellipse([x + 18, y + 12, x + 52, y + 46], fill=(246, 205, 92))  # sun: daylight
    base = y + h - 26
    # embassy building
    bx, bw, bh = x + 96, 150, 66
    d.rectangle([bx, base - bh, bx + bw, base], fill=(240, 234, 214))
    d.polygon([(bx - 8, base - bh), (bx + bw + 8, base - bh), (bx + bw // 2, base - bh - 22)], fill=(122, 84, 52))
    for i in range(5):
        d.rectangle([bx + 14 + i * 28, base - bh + 16, bx + 28 + i * 28, base - 14], fill=(120, 140, 160))
    d.rectangle([bx + bw // 2 - 10, base - 30, bx + bw // 2 + 10, base], fill=(90, 70, 50))
    # German flag
    fx = bx + bw + 6
    d.line([fx, base - bh - 20, fx, base - 30], fill=INK, width=2)
    d.rectangle([fx, base - bh - 20, fx + 30, base - bh - 13], fill=(20, 20, 20))
    d.rectangle([fx, base - bh - 13, fx + 30, base - bh - 6], fill=(210, 30, 40))
    d.rectangle([fx, base - bh - 6, fx + 30, base - bh + 1], fill=(240, 200, 40))
    # neighbouring blocks + smoke + fire
    d.rectangle([x + 24, base - 44, x + 78, base], fill=(200, 196, 182))
    d.rectangle([x + w - 62, base - 52, x + w - 14, base], fill=(196, 190, 174))
    for i in range(4):
        d.ellipse([bx + 30 + i * 13, base - bh - 16 - i * 5, bx + 52 + i * 13, base - bh - 2 - i * 5], fill=(96, 96, 102))
    d.polygon([(bx + 40, base - 6), (bx + 52, base - 26), (bx + 64, base - 6)], fill=(240, 130, 40))
    d.polygon([(bx + 46, base - 6), (bx + 52, base - 18), (bx + 58, base - 6)], fill=(250, 200, 80))
    # drone + trail
    dx, dy = x + w - 96, y + 26
    d.line([dx - 60, dy - 8, dx - 6, dy + 2], fill=(230, 90, 70), width=2)
    d.ellipse([dx - 8, dy - 3, dx + 8, dy + 5], fill=INK)
    d.line([dx - 14, dy - 6, dx + 14, dy + 6], fill=INK, width=2)
    d.line([dx - 14, dy + 6, dx + 14, dy - 6], fill=INK, width=2)
    d.rectangle([x, base, x + w, y + h], fill=(110, 112, 108))
    d.text((x + 10, y + h - 20), "KYIV · DAYLIGHT", font=font(SANS_B, 11), fill=WHITE)


def scene_boat(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(196, 222, 240))
    d.ellipse([x + w - 70, y + 14, x + w - 34, y + 50], fill=(246, 205, 92))
    sea = y + 62
    d.rectangle([x, sea, x + w, y + h], fill=(38, 92, 140))
    for r in range(3):
        for i in range(6):
            yy = sea + 10 + r * 22
            d.arc([x + 8 + i * 54, yy, x + 44 + i * 54, yy + 16], start=180, end=360, fill=(160, 205, 235), width=2)
    # capsizing pirogue
    px, py = x + 70, sea + 34
    d.polygon([(px, py), (px + 120, py - 14), (px + 104, py + 8), (px + 16, py + 10)], fill=(96, 62, 34))
    d.line([px + 58, py - 8, px + 48, py - 44], fill=WHITE, width=2)
    d.polygon([(px + 48, py - 44), (px + 50, py - 8), (px + 76, py - 10)], fill=(238, 232, 212))
    for i in range(5):
        d.ellipse([px + 20 + i * 20, py - 16, px + 28 + i * 20, py - 8], fill=(60, 44, 30))
    # rescue ship
    sx, sy = x + w - 128, sea + 6
    d.polygon([(sx, sy + 26), (sx + 104, sy + 26), (sx + 90, sy + 40), (sx + 14, sy + 40)], fill=(198, 44, 48))
    d.rectangle([sx + 34, sy + 8, sx + 72, sy + 26], fill=WHITE)
    d.rectangle([sx + 44, sy, sx + 62, sy + 8], fill=(240, 240, 240))
    # life ring
    d.ellipse([x + 26, sea + 52, x + 50, sea + 76], outline=(240, 120, 40), width=5)
    d.rectangle([x + 8, y + h - 22, x + 238, y + h - 4], fill=NAVY)
    d.text((x + 14, y + h - 19), "OFF MAURITANIA · SEARCH AT SEA", font=font(SANS_B, 11), fill=WHITE)


def scene_beijing(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(206, 226, 238))
    base = y + h - 34
    # hall with red roof
    hx, hw, hh = x + 120, 170, 62
    d.rectangle([hx, base - hh, hx + hw, base], fill=(196, 60, 48))
    d.polygon([(hx - 16, base - hh), (hx + hw + 16, base - hh), (hx + hw - 24, base - hh - 24), (hx + 24, base - hh - 24)], fill=(150, 40, 36))
    for i in range(6):
        d.rectangle([hx + 14 + i * 27, base - hh + 14, hx + 26 + i * 27, base - 8], fill=(246, 220, 150))
    d.rectangle([x + 16, base - 40, x + 92, base], fill=(120, 128, 138))
    d.rectangle([x + w - 84, base - 46, x + w - 18, base], fill=(110, 118, 128))
    # flags: China + North Korea
    fx = x + 44
    d.line([fx, y + 16, fx, base - 40], fill=INK, width=2)
    d.rectangle([fx, y + 16, fx + 34, y + 38], fill=(206, 32, 40))
    d.ellipse([fx + 4, y + 19, fx + 11, y + 26], fill=(250, 210, 60))
    fx2 = x + w - 52
    d.line([fx2, y + 16, fx2, base - 46], fill=INK, width=2)
    d.rectangle([fx2, y + 16, fx2 + 34, y + 38], fill=(36, 72, 150))
    d.rectangle([fx2, y + 23, fx2 + 34, y + 31], fill=(206, 32, 40))
    # armoured train
    ty = base + 8
    d.rectangle([x + 18, ty, x + w - 18, ty + 20], fill=(38, 92, 62))
    d.rectangle([x + 18, ty + 8, x + w - 18, ty + 12], fill=GOLD)
    for i in range(7):
        d.rectangle([x + 30 + i * 40, ty + 4, x + 52 + i * 40, ty + 16], fill=(220, 232, 240))
    d.rectangle([x + 8, y + 6, x + 196, y + 24], fill=NAVY)
    d.text((x + 14, y + 9), "BEIJING · THE TRAIN HOME", font=font(SANS_B, 11), fill=WHITE)


def mini_un(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(200, 216, 232))
    d.rectangle([x + 30, y + 18, x + w - 30, y + h - 14], fill=(232, 238, 244))
    d.polygon([(x + 22, y + 18), (x + w - 22, y + 18), (x + w // 2, y + 4)], fill=(150, 165, 185))
    for i in range(5):
        cx = x + 44 + i * 26
        d.rectangle([cx, y + 22, cx + 8, y + h - 18], fill=(120, 140, 168))
    d.text((x + w // 2 - 10, y + h - 16), "UN", font=font(SANS_B, 11), fill=NAVY)


def mini_hormuz(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(188, 216, 236))
    d.rectangle([x, y + h - 26, x + w, y + h], fill=(38, 92, 140))
    d.polygon([(x + 24, y + h - 34), (x + w - 40, y + h - 34), (x + w - 56, y + h - 22), (x + 38, y + h - 22)], fill=(52, 58, 66))
    for i in range(3):
        d.ellipse([x + 52 + i * 30, y + h - 46, x + 76 + i * 30, y + h - 32], fill=(226, 140, 60))
    d.rectangle([x + w - 52, y + h - 52, x + w - 40, y + h - 34], fill=(206, 32, 40))
    mx, my = x + w - 26, y + h - 16
    d.ellipse([mx - 7, my - 7, mx + 7, my + 7], fill=INK)
    for a in range(4):
        d.line([mx - 10, my, mx + 10, my], fill=INK, width=2)
        d.line([mx, my - 10, mx, my + 10], fill=INK, width=2)
    d.text((x + 8, y + 6), "$96", font=font(SERIF_B, 16), fill=RED)


def mini_hearing(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(226, 218, 200))
    d.rectangle([x + 12, y + 16, x + w - 12, y + 34], fill=(120, 92, 60))
    for i in range(6):
        cx = x + 26 + i * 26
        d.ellipse([cx, y + 20, cx + 12, y + 32], fill=(70, 56, 44))
    d.rectangle([x + 62, y + 40, x + w - 52, y + 48], fill=(150, 122, 84))
    d.rectangle([x + w - 44, y + 34, x + w - 16, y + 50], fill=(28, 60, 40))
    d.text((x + w - 40, y + 38), "GPU", font=font(SANS_B, 9), fill=(140, 230, 160))
    d.rectangle([x + 6, y + 30, x + 76, y + 46], fill=WHITE)
    d.text((x + 10, y + 33), "12 HOURS", font=font(SANS_B, 11), fill=RED)


def mini_village(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(222, 226, 196))
    d.rectangle([x, y + h - 14, x + w, y + h], fill=(150, 140, 96))
    for i, hx in enumerate([x + 18, x + 74, x + 128]):
        d.rectangle([hx, y + h - 30, hx + 38, y + h - 14], fill=(196, 170, 130))
        d.polygon([(hx - 4, y + h - 30), (hx + 42, y + h - 30), (hx + 19, y + h - 42)], fill=(120, 88, 52))
    d.polygon([(x + 84, y + h - 32), (x + 92, y + h - 46), (x + 100, y + h - 32)], fill=(240, 130, 40))
    d.rectangle([x + 6, y + 4, x + 92, y + 20], fill=WHITE)
    d.text((x + 10, y + 7), "40+ KILLED", font=font(SANS_B, 11), fill=RED)


def mini_kivu(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(196, 222, 206))
    d.polygon([(x, y + h - 10), (x + 60, y + 22), (x + 120, y + h - 10)], fill=(92, 140, 96))
    d.polygon([(x + 80, y + h - 10), (x + 140, y + 16), (x + w, y + h - 10)], fill=(76, 124, 84))
    for i in range(4):
        fx = x + 30 + i * 34
        fy = y + h - 26
        d.ellipse([fx, fy - 10, fx + 7, fy - 3], fill=(60, 44, 30))
        d.line([fx + 3, fy - 3, fx + 3, fy + 6], fill=(60, 44, 30), width=2)
        d.rectangle([fx + 5, fy - 8, fx + 13, fy], fill=(200, 160, 90))
    d.rectangle([x + 6, y + 4, x + 122, y + 20], fill=WHITE)
    d.text((x + 10, y + 7), "THOUSANDS FLEE", font=font(SANS_B, 10), fill=NAVY)


def mini_plant(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(206, 220, 232))
    for tx in [x + 36, x + 104]:
        d.polygon([(tx, y + h - 12), (tx + 12, y + 18), (tx + 44, y + 18), (tx + 56, y + h - 12)], fill=(196, 202, 208))
        d.ellipse([tx + 12, y + 12, tx + 44, y + 24], fill=(226, 232, 238))
    d.line([x + w - 30, y + 14, x + w - 30, y + h - 12], fill=INK, width=2)
    d.line([x + w - 44, y + 22, x + w - 16, y + 22], fill=INK, width=2)
    d.text((x + 8, y + 6), "FROM 5 DEC", font=font(SANS_B, 10), fill=NAVY)


def mini_coalition(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(220, 226, 234))
    d.rectangle([x + 34, y + 20, x + w - 34, y + h - 10], fill=(232, 226, 206))
    d.polygon([(x + 26, y + 20), (x + w - 26, y + 20), (x + w // 2, y + 8)], fill=(150, 140, 116))
    for i in range(4):
        cx = x + 50 + i * 28
        d.rectangle([cx, y + 26, cx + 8, y + h - 16], fill=(140, 130, 108))
    d.ellipse([x + w - 46, y + 8, x + w - 20, y + 34], outline=RED, width=2)
    d.line([x + w - 33, y + 14, x + w - 33, y + 22], fill=RED, width=2)
    d.line([x + w - 33, y + 22, x + w - 27, y + 24], fill=RED, width=2)
    d.text((x + 8, y + 6), "DEADLINE NEARS", font=font(SANS_B, 10), fill=RED)


def mini_satellite(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(16, 24, 48))
    for sx, sy in [(20, 12), (60, 26), (150, 10), (120, 40), (36, 44)]:
        d.ellipse([x + sx, y + sy, x + sx + 3, y + sy + 3], fill=WHITE)
    cx, cy = x + w // 2, y + h // 2
    d.rectangle([cx - 12, cy - 6, cx + 12, cy + 6], fill=WHITE)
    d.rectangle([cx - 44, cy - 4, cx - 14, cy + 4], fill=BLUE)
    d.rectangle([cx + 14, cy - 4, cx + 44, cy + 4], fill=BLUE)
    d.ellipse([cx - 5, cy - 14, cx + 5, cy - 4], fill=GOLD)
    d.text((x + 8, y + h - 18), "RASSVET", font=font(SANS_B, 10), fill=WHITE)


def mini_clipper(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(10, 16, 36))
    ex, ey, er = x + 44, y + h - 24, 26
    d.ellipse([ex - er, ey - er, ex + er, ey + er], fill=(50, 110, 190))
    d.ellipse([ex - 14, ey - 8, ex + 2, ey + 6], fill=(70, 160, 90))
    d.arc([x + 8, y + 6, x + w - 6, y + h - 8], start=200, end=340, fill=GOLD, width=2)
    sx, sy = x + w - 46, y + 22
    d.rectangle([sx - 12, sy - 4, sx + 12, sy + 4], fill=WHITE)
    d.rectangle([sx - 38, sy - 3, sx - 14, sy + 3], fill=BLUE)
    d.rectangle([sx + 14, sy - 3, sx + 38, sy + 3], fill=BLUE)
    d.ellipse([sx - 5, sy - 12, sx + 5, sy - 2], fill=GOLD)
    d.text((x + w - 86, y + h - 18), "TONIGHT 20:14", font=font(SANS_B, 10), fill=WHITE)


def mini_court(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(214, 222, 232))
    d.rectangle([x + 28, y + 20, x + w - 28, y + h - 10], fill=(238, 240, 242))
    d.polygon([(x + 20, y + 20), (x + w - 20, y + 20), (x + w // 2, y + 6)], fill=(160, 170, 184))
    for i in range(5):
        cx = x + 42 + i * 26
        d.rectangle([cx, y + 26, cx + 8, y + h - 16], fill=(140, 152, 168))
    d.text((x + 8, y + 6), "BAN WEIGHED", font=font(SANS_B, 10), fill=RED)


SCENES = {"kyiv": scene_kyiv, "boat": scene_boat, "beijing": scene_beijing,
          "un": mini_un, "hormuz": mini_hormuz, "hearing": mini_hearing,
          "village": mini_village, "kivu": mini_kivu, "plant": mini_plant,
          "coalition": mini_coalition, "satellite": mini_satellite,
          "clipper": mini_clipper, "court": mini_court}


# ------------------------------------------------------------------- map
# Simplified world continents as polygons in map-box fractions.
CONTINENTS = [
    # North America
    [(0.02, 0.30), (0.10, 0.16), (0.24, 0.12), (0.32, 0.20), (0.30, 0.34), (0.24, 0.44), (0.16, 0.48), (0.08, 0.42), (0.03, 0.36)],
    # South America
    [(0.20, 0.54), (0.28, 0.54), (0.31, 0.64), (0.27, 0.80), (0.22, 0.86), (0.19, 0.70)],
    # Europe
    [(0.44, 0.24), (0.52, 0.18), (0.58, 0.22), (0.57, 0.32), (0.50, 0.36), (0.45, 0.32)],
    # Africa
    [(0.44, 0.42), (0.56, 0.40), (0.60, 0.50), (0.56, 0.70), (0.50, 0.76), (0.45, 0.60)],
    # Asia
    [(0.58, 0.18), (0.78, 0.12), (0.90, 0.22), (0.86, 0.36), (0.74, 0.44), (0.66, 0.52), (0.60, 0.42), (0.58, 0.30)],
    # SE Asia / Indonesia
    [(0.70, 0.56), (0.82, 0.56), (0.84, 0.62), (0.72, 0.63)],
    # Australia
    [(0.80, 0.68), (0.90, 0.68), (0.91, 0.78), (0.81, 0.79)],
]


def draw_map(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(232, 238, 242), outline=INK, width=1)
    d.text((x + 8, y + 6), "WHERE IT HAPPENED — PINS 1–13", font=font(SANS_B, 11), fill=INK)
    mx, my, mw, mh = x + 8, y + 26, w - 16, h - 52
    for poly in CONTINENTS:
        pts = [(mx + fx * mw, my + fy * mh) for fx, fy in poly]
        d.polygon(pts, fill=(196, 188, 164), outline=(150, 142, 118))
    for num, (fx, fy) in PINS.items():
        px, py = mx + fx * mw, my + fy * mh
        d.ellipse([px - 9, py - 9, px + 9, py + 9], fill=RED, outline=WHITE, width=1)
        label = str(num)
        tw = d.textlength(label, font=font(SANS_B, 9))
        d.text((px - tw / 2, py - 6), label, font=font(SANS_B, 9), fill=WHITE)
    d.text((x + 8, y + h - 20), "pins = the pictured stories. 12 is not pinned: tonight it flies by Earth.",
           font=font(SANS_I, 9), fill=GREY)


# ----------------------------------------------------------------- page
def hero(d, x, y, w, hgt, p):
    SCENES[p["scene"]](d, x, y, w, 126)
    badge(d, x + w - 8, y + 8, p["badge"])
    d.rectangle([x, y, x + w, y + 126], outline=INK, width=1)
    yy = y + 133
    d.text((x, yy), p["kicker"], font=font(SANS_B, 11), fill=RED)
    yy += 16
    head = fit(d, p["headline"], font(SERIF_B, 19), w, 3, f"hero{p['num']} head")
    yy = draw_lines(d, head, x, yy, font(SERIF_B, 19), INK, 22) + 3
    body = fit(d, p["body"], font(SANS, 11), w, 5, f"hero{p['num']} body")
    yy = draw_lines(d, body, x, yy, font(SANS, 11), INK, 14) + 4
    why = fit(d, "WHY IT MATTERS  " + p["why"], font(SANS, 10), w, 3, f"hero{p['num']} why")
    for i, ln in enumerate(why):
        if i == 0:
            d.text((x, yy), "WHY IT MATTERS", font=font(SANS_B, 10), fill=RED)
            rest = ln[len("WHY IT MATTERS"):].strip()
            d.text((x + d.textlength("WHY IT MATTERS  ", font=font(SANS_B, 10)), yy), rest, font=font(SANS, 10), fill=INK)
        else:
            d.text((x, yy + i * 13), ln, font=font(SANS, 10), fill=INK)
    fy = y + hgt - 16
    d.text((x, fy), p["source"], font=font(SANS, 9), fill=GREY)
    cw = int(d.textlength(p["chip"], font=font(SANS_B, 9))) + 12
    chip(d, x + w - cw, fy - 2, p["chip"])


def card(d, x, y, w, hgt, p):
    SCENES[p["scene"]](d, x, y, w, 48)
    d.rectangle([x, y, x + w, y + 48], outline=INK, width=1)
    yy = y + 52
    kick = fit(d, p["kicker"], font(SANS_B, 8), w, 2, f"card{p['num']} kick")
    yy = draw_lines(d, kick, x, yy, font(SANS_B, 8), RED, 9) + 1
    head = fit(d, p["headline"], font(SERIF_B, 12), w, 3, f"card{p['num']} head")
    yy = draw_lines(d, head, x, yy, font(SERIF_B, 12), INK, 13) + 2
    body = fit(d, p["body"], font(SANS, 9), w, 3, f"card{p['num']} body")
    draw_lines(d, body, x, yy, font(SANS, 9), INK, 11)
    fy = y + hgt - 15
    src = fit(d, p["source"], font(SANS, 7), w - 74, 1, f"card{p['num']} src")
    d.text((x, fy + 1), src[0], font=font(SANS, 7), fill=GREY)
    cw = int(d.textlength(p["chip"], font=font(SANS_B, 9))) + 12
    chip(d, x + w - cw, fy - 2, p["chip"])


def main(out):
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)
    d.rectangle([4, 4, W - 5, H - 5], outline=INK, width=1)

    # masthead
    d.text((16, 10), "THE WORLD IN ONE DAY", font=font(SANS_B, 13), fill=INK)
    right = "44 STORIES · 10 REGIONS · 13 SOURCES · 15 FIELDS · THU 3 DEC 2026"
    d.text((W - 16 - d.textlength(right, font=font(SANS, 11)), 12), right, font=font(SANS, 11), fill=INK)
    d.text((16, 26), "Thursday 3 December 2026", font=font(SERIF_B, 42), fill=INK)
    stand = ("Kyiv counts 25 dead as strikes hit the German embassy · 224 die in a boat off Mauritania · "
             "Kim ends his Beijing visit, pledging closer ties with Xi")
    sl = fit(d, stand, font(SERIF_I, 13), 992, 2, "standfirst")
    draw_lines(d, sl, 16, 74, font(SERIF_I, 13), RED, 16)

    # numbers strip
    ny = 106
    d.rectangle([16, ny, 1008, ny + 34], fill=(243, 238, 224), outline=INK, width=1)
    cell = 992 / 6
    for i, (num, label) in enumerate(NUMBERS):
        cx = 16 + i * cell
        nw = d.textlength(num, font=font(SERIF_B, 19))
        d.text((cx + (cell - nw) / 2, ny + 2), num, font=font(SERIF_B, 19), fill=RED)
        lw = d.textlength(label, font=font(SANS, 8))
        d.text((cx + (cell - lw) / 2, ny + 23), label, font=font(SANS, 8), fill=INK)
        if i:
            d.line([cx, ny + 4, cx, ny + 30], fill=(200, 194, 176), width=1)

    # timeline strip
    ty = ny + 39
    d.rectangle([16, ty, 1008, ty + 19], fill=NAVY)
    tcell = 992 / 6
    for i, (when, what) in enumerate(TIMELINE):
        cx = 16 + i * tcell
        d.text((cx + 6, ty + 5), when, font=font(SANS_B, 9), fill=GOLD)
        d.text((cx + 6 + d.textlength(when + " ", font=font(SANS_B, 9)), ty + 5), what, font=font(SANS, 9), fill=WHITE)

    # heroes
    hy, hh = ty + 25, 318
    for i, p in enumerate(HEROES):
        hero(d, 16 + i * 336, hy, 320, hh, p)
    d.line([16, hy + hh + 5, 1008, hy + hh + 5], fill=INK, width=1)

    # cards: two rows of five
    cy = hy + hh + 10
    ch = 152
    for r in range(2):
        for c in range(5):
            p = CARDS[r * 5 + c]
            card(d, 16 + c * 200, cy + r * (ch + 6), 190, ch, p)
    by = cy + 2 * ch + 12

    # map + also list (two wide columns, one line per story)
    draw_map(d, 16, by, 300, 150)
    ax = 330
    d.text((ax, by), "AND ALSO — STORIES 14–44", font=font(SANS_B, 12), fill=INK)
    d.text((1008 - d.textlength("every item names its source", font=font(SANS_I, 9)), by + 2),
           "every item names its source", font=font(SANS_I, 9), fill=GREY)
    d.line([ax, by + 17, 1008, by + 17], fill=RED, width=1)
    colw = 334
    per_col = 16
    for ci in range(2):
        cx = ax + ci * (colw + 10)
        for ri in range(per_col):
            idx = ci * per_col + ri
            if idx >= len(ALSO):
                break
            num, text, src = ALSO[idx]
            yy = by + 22 + ri * 9
            d.text((cx, yy), str(num), font=font(SANS_B, 8), fill=RED)
            full = f"{text} ({src})"
            lines = fit(d, full, font(SANS, 8), colw - 22, 1, f"also{num}")
            d.text((cx + 22, yy), lines[0], font=font(SANS, 8), fill=INK)

    # date check + footer
    fy = by + 166
    d.rectangle([16, fy, 1008, fy + 26], fill=(250, 240, 238), outline=RED, width=1)
    d.rectangle([16, fy, 92, fy + 26], fill=RED)
    d.text((24, fy + 2), "DATE", font=font(SANS_B, 10), fill=WHITE)
    d.text((24, fy + 14), "CHECK", font=font(SANS_B, 10), fill=WHITE)
    dcl = fit(d, DATE_CHECK, font(SANS, 8), 900, 2, "datecheck")
    draw_lines(d, dcl, 100, fy + 3, font(SANS, 8), INK, 10)
    fl = fit(d, FOOTER, font(SANS, 7), 992, 1, "footer")
    draw_lines(d, fl, 16, fy + 28, font(SANS, 7), GREY, 9)

    img.save(out, "PNG")
    print(f"wrote {out}")


if __name__ == "__main__":
    main(sys.argv[1] if len(sys.argv) > 1 else "entry.png")
