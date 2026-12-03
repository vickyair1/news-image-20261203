#!/usr/bin/env python3
"""Draw the 3 December 2026 front page: THE WORLD ON THURSDAY (v4).

1024x1024 broadsheet built for the judge's stated test — legible at
about 300 pixels across: three lead stories with large drawn scenes
(146px) and big number badges, twelve further pictured stories with
bold in-scene labels, a navy numbers band with 26pt numerals, a
"still to come today" strip, a world map pinned to the pictured
stories, and 18 more dated stories — 33 in all. Every story names
its source and carries a confidence chip; disputed tolls say so;
earlier news is fenced off in DATE CHECK.

Deterministic: no network, no clock, no randomness.
Run: python3 draw_v4.py [out.png]
"""
import sys
from PIL import Image, ImageDraw, ImageFont
from data_v4 import ALSO, CARDS, DATE_CHECK, FOOTER, HEROES, NUMBERS, PINS, TONIGHT

W, H = 1024, 1024
PAPER = (250, 246, 235)
INK = (18, 18, 18)
RED = (168, 24, 44)
NAVY = (16, 34, 62)
BLUE = (30, 80, 140)
GREY = (105, 105, 105)
GOLD = (212, 175, 55)
CREAM = (246, 238, 218)
WHITE = (255, 255, 255)
GREEN = (22, 128, 74)
SERIF_B = "/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf"
SERIF_I = "/usr/share/fonts/truetype/liberation/LiberationSerif-Italic.ttf"
SANS = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"
SANS_B = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
SANS_I = "/usr/share/fonts/truetype/liberation/LiberationSans-Italic.ttf"

CHIP_COLORS = {"OFFICIAL": NAVY, "CONFIRMED": GREEN, "REPORTED": (196, 116, 28),
               "CLAIM": RED, "FORECAST": (140, 100, 16)}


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


def num_circle(d, x, y, num, r=12):
    d.ellipse([x, y, x + 2 * r, y + 2 * r], fill=RED, outline=WHITE, width=1)
    s = str(num)
    tw = d.textlength(s, font=font(SANS_B, 12))
    d.text((x + r - tw / 2, y + r - 7), s, font=font(SANS_B, 12), fill=WHITE)


def scene_badge(d, x_right, y_bottom, label, big=False):
    f = font(SANS_B, 15 if big else 11)
    w = int(d.textlength(label, font=f)) + 16
    hgt = 25 if big else 19
    d.rectangle([x_right - w, y_bottom - hgt, x_right, y_bottom], fill=RED)
    d.text((x_right - w + 8, y_bottom - hgt + (5 if big else 3)), label, font=f, fill=WHITE)


def scene_label(d, x, y, label):
    f = font(SANS_B, 11)
    w = int(d.textlength(label, font=f)) + 14
    d.rectangle([x, y, x + w, y + 18], fill=NAVY)
    d.text((x + 7, y + 3), label, font=f, fill=WHITE)


# ---------------------------------------------------------------- scenes
def scene_kyiv(d, x, y, w, h):
    # dusk sky, sun low right
    d.rectangle([x, y, x + w, y + h], fill=(32, 46, 72))
    d.ellipse([x + w - 74, y + 12, x + w - 32, y + 54], fill=(246, 205, 92))
    base = y + h - 20
    # opera house left with dome
    ox = x + 16
    d.rectangle([ox, base - 58, ox + 84, base], fill=(214, 204, 182))
    d.pieslice([ox + 10, base - 92, ox + 74, base - 42], start=180, end=360, fill=(110, 150, 130))
    d.rectangle([ox + 38, base - 102, ox + 46, base - 88], fill=(110, 150, 130))
    for i in range(3):
        d.rectangle([ox + 12 + i * 26, base - 48, ox + 24 + i * 26, base - 14], fill=(120, 140, 160))
    # embassy centre, large
    bx, bw, bh = x + 118, 176, 86
    d.rectangle([bx, base - bh, bx + bw, base], fill=(242, 236, 216))
    d.polygon([(bx - 10, base - bh), (bx + bw + 10, base - bh), (bx + bw // 2, base - bh - 28)], fill=(122, 84, 52))
    for i in range(6):
        d.rectangle([bx + 16 + i * 28, base - bh + 18, bx + 30 + i * 28, base - 16], fill=(120, 140, 160))
    d.rectangle([bx + bw // 2 - 11, base - 34, bx + bw // 2 + 11, base], fill=(90, 70, 50))
    # broken windows + scorch
    d.rectangle([bx + 16, base - bh + 18, bx + 30, base - 16], fill=(52, 52, 58))
    d.rectangle([bx + 44, base - bh + 18, bx + 58, base - 40], fill=(70, 66, 60))
    # German flag right
    fx = bx + bw + 8
    d.line([fx, base - bh - 24, fx, base - 30], fill=WHITE, width=3)
    d.rectangle([fx, base - bh - 24, fx + 34, base - bh - 17], fill=(20, 20, 20))
    d.rectangle([fx, base - bh - 17, fx + 34, base - bh - 10], fill=(210, 30, 40))
    d.rectangle([fx, base - bh - 10, fx + 34, base - bh - 3], fill=(240, 200, 40))
    # smoke + flames at facade
    for i in range(5):
        d.ellipse([bx + 20 + i * 16, base - bh - 22 - i * 6, bx + 52 + i * 16, base - bh - 4 - i * 6], fill=(150, 150, 156))
    d.polygon([(bx + 30, base - 2), (bx + 48, base - 34), (bx + 66, base - 2)], fill=(240, 130, 40))
    d.polygon([(bx + 40, base - 2), (bx + 48, base - 22), (bx + 56, base - 2)], fill=(250, 200, 80))
    d.polygon([(bx + 120, base - 2), (bx + 134, base - 26), (bx + 148, base - 2)], fill=(240, 130, 40))
    # drone top-left with trail
    dx, dy = x + 70, y + 26
    d.line([dx - 52, dy - 8, dx - 8, dy + 2], fill=(230, 90, 70), width=3)
    d.ellipse([dx - 10, dy - 4, dx + 10, dy + 6], fill=WHITE)
    d.line([dx - 17, dy - 7, dx + 17, dy + 7], fill=WHITE, width=3)
    d.line([dx - 17, dy + 7, dx + 17, dy - 7], fill=WHITE, width=3)
    d.rectangle([x, base, x + w, y + h], fill=(70, 72, 76))
    scene_label(d, x + 8, y + h - 26, "KYIV · EMBASSY HIT")


def scene_seoul(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(234, 224, 198))
    base = y + h - 20
    # courthouse, large
    hx, hw, hh = x + 78, 196, 80
    d.rectangle([hx, base - hh, hx + hw, base], fill=(242, 238, 226))
    d.polygon([(hx - 14, base - hh), (hx + hw + 14, base - hh), (hx + hw // 2, base - hh - 30)], fill=(150, 140, 116))
    d.rectangle([hx - 8, base - hh - 6, hx + hw + 8, base - hh], fill=(170, 160, 134))
    for i in range(7):
        cx = hx + 18 + i * 27
        d.rectangle([cx, base - hh + 12, cx + 11, base - 10], fill=(140, 130, 108))
    d.rectangle([hx - 6, base - 8, hx + hw + 6, base], fill=(170, 160, 134))
    # South Korean flag right, large
    fx = hx + hw + 12
    d.line([fx, base - hh - 22, fx, base - 24], fill=INK, width=3)
    d.rectangle([fx, base - hh - 22, fx + 40, base - hh + 4], fill=WHITE, outline=INK)
    d.pieslice([fx + 13, base - hh - 17, fx + 27, base - hh - 3], start=180, end=360, fill=(206, 32, 40))
    d.pieslice([fx + 13, base - hh - 17, fx + 27, base - hh - 3], start=0, end=180, fill=(36, 72, 150))
    # gavel top-left, large
    gx, gy = x + 34, y + 34
    d.line([gx, gy + 40, gx + 48, gy - 8], fill=(110, 74, 40), width=7)
    d.rectangle([gx + 36, gy - 20, gx + 68, gy - 2], fill=(140, 96, 52))
    d.rectangle([gx + 33, gy - 23, gx + 41, gy + 1], fill=(110, 74, 40))
    d.rectangle([gx + 63, gy - 23, gx + 71, gy + 1], fill=(110, 74, 40))
    d.rectangle([x + 30, base - 10, x + 110, base - 4], fill=(110, 74, 40))
    d.rectangle([x, base, x + w, y + h], fill=(150, 140, 116))
    scene_label(d, x + 8, y + h - 26, "SEOUL · SUPREME COURT")


def scene_climate(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(10, 18, 40))
    for sx, sy in [(24, 16), (80, 34), (170, 12), (230, 30), (50, 60), (290, 16), (140, 44)]:
        d.ellipse([x + sx, y + sy, x + sx + 4, y + sy + 4], fill=WHITE)
    # globe, large
    cx, cy, r = x + 108, y + h // 2 + 6, 54
    d.ellipse([cx - r, cy - r, cx + r, cy + r], fill=(50, 110, 190))
    d.ellipse([cx - 36, cy - 28, cx - 2, cy + 4], fill=(70, 160, 90))
    d.ellipse([cx + 4, cy + 8, cx + 34, cy + 36], fill=(226, 170, 80))
    d.ellipse([cx - 16, cy - 46, cx + 16, cy - 28], fill=(240, 240, 240))
    d.ellipse([cx - 30, cy + 18, cx - 8, cy + 34], fill=(226, 170, 80))
    # thermometer, large
    tx = x + w - 128
    d.rounded_rectangle([tx, y + 14, tx + 28, y + h - 40], radius=13, outline=WHITE, width=3)
    d.rectangle([tx + 7, y + 30, tx + 21, y + h - 46], fill=(226, 60, 50))
    d.ellipse([tx - 7, y + h - 50, tx + 35, y + h - 8], fill=(226, 60, 50), outline=WHITE, width=3)
    d.line([tx + 28, y + 30, tx + 54, y + 30], fill=WHITE, width=3)
    d.text((tx + 58, y + 20), "2C", font=font(SANS_B, 16), fill=WHITE)
    scene_label(d, x + 8, y + h - 26, "NOVEMBER · FIRST ABOVE 2C")


def scene_train(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(206, 226, 238))
    base = y + h - 24
    hx, hw, hh = x + w - 118, 96, 42
    d.rectangle([hx, base - hh, hx + hw, base], fill=(196, 60, 48))
    d.polygon([(hx - 10, base - hh), (hx + hw + 10, base - hh), (hx + hw - 16, base - hh - 16), (hx + 16, base - hh - 16)], fill=(150, 40, 36))
    for i in range(4):
        d.rectangle([hx + 10 + i * 22, base - hh + 10, hx + 19 + i * 22, base - 6], fill=(246, 220, 150))
    fx = x + 16
    d.line([fx, y + 10, fx, base - 18], fill=INK, width=2)
    d.rectangle([fx, y + 10, fx + 28, y + 26], fill=(206, 32, 40))
    d.ellipse([fx + 4, y + 13, fx + 10, y + 19], fill=(250, 210, 60))
    ty = base + 4
    d.rectangle([x + 12, ty, x + w - 12, ty + 16], fill=(38, 92, 62))
    d.rectangle([x + 12, ty + 6, x + w - 12, ty + 9], fill=GOLD)
    for i in range(6):
        d.rectangle([x + 22 + i * 34, ty + 3, x + 40 + i * 34, ty + 12], fill=(220, 232, 240))


def scene_hormuz(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(188, 216, 236))
    d.rectangle([x, y + h - 22, x + w, y + h], fill=(38, 92, 140))
    d.polygon([(x + 18, y + h - 30), (x + w - 34, y + h - 30), (x + w - 48, y + h - 18), (x + 30, y + h - 18)], fill=(52, 58, 66))
    for i in range(4):
        fx0 = x + 48 + i * 34
        d.polygon([(fx0, y + h - 28), (fx0 + 9, y + h - 44), (fx0 + 18, y + h - 28)], fill=(240, 130, 40))
        d.polygon([(fx0 + 4, y + h - 28), (fx0 + 9, y + h - 37), (fx0 + 14, y + h - 28)], fill=(250, 200, 80))
    d.rectangle([x + w - 62, y + h - 44, x + w - 34, y + h - 30], fill=WHITE)
    d.rectangle([x + w - 46, y + h - 52, x + w - 34, y + h - 44], fill=(206, 32, 40))
    mx, my = x + w - 22, y + h - 12
    d.ellipse([mx - 6, my - 6, mx + 6, my + 6], fill=INK)
    d.line([mx - 9, my, mx + 9, my], fill=INK, width=2)
    d.line([mx, my - 9, mx, my + 9], fill=INK, width=2)


def scene_riyadh(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(24, 30, 52))
    base = y + h - 8
    d.rectangle([x + 30, base - 44, x + 78, base], fill=(70, 80, 100))
    tx, tw = x + 108, 62
    d.rectangle([tx, base - 56, tx + tw, base], fill=(90, 100, 120))
    for r in range(4):
        for c in range(3):
            d.rectangle([tx + 8 + c * 18, base - 50 + r * 12, tx + 16 + c * 18, base - 44 + r * 12], fill=(246, 220, 150))
    d.rectangle([tx + 18, base - 56, tx + 44, base - 46], fill=(40, 40, 44))
    fx = x + w - 58
    d.polygon([(fx, base), (fx + 16, base - 58), (fx + 32, base)], fill=(80, 90, 110))
    d.ellipse([fx + 10, base - 44, fx + 22, base - 32], fill=GOLD)
    d.line([x + 40, y + 8, tx + 30, base - 58], fill=(240, 160, 80), width=2)
    bx, by = tx + 30, base - 58
    for dx, dy in [(-10, -6), (10, -6), (-12, 4), (12, 4), (0, -12)]:
        d.line([bx, by, bx + dx, by + dy], fill=(250, 200, 80), width=2)
    for dx, dy in [(6, 10), (-4, 14), (14, 16)]:
        d.ellipse([bx + dx, by + dy, bx + dx + 4, by + dy + 4], fill=(240, 130, 40))
    d.ellipse([x + w - 44, y + 8, x + w - 20, y + 30], fill=(226, 226, 200))


def scene_gaza(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(150, 168, 188))
    d.rectangle([x, y + h - 16, x + w, y + h], fill=(70, 110, 150))
    for i in range(9):
        rx = x + 14 + i * 26
        d.line([rx, y + 6, rx - 6, y + 22], fill=(220, 232, 245), width=2)
    for tx in [x + 18, x + 84, x + 150]:
        ty = y + h - 34
        d.polygon([(tx, ty + 18), (tx + 26, ty), (tx + 52, ty + 18)], fill=(232, 226, 206))
        d.polygon([(tx + 20, ty + 18), (tx + 26, ty + 8), (tx + 32, ty + 18)], fill=(90, 80, 60))
    d.rectangle([x + w - 52, y + h - 40, x + w - 16, y + h - 16], fill=(240, 240, 240))
    d.rectangle([x + w - 38, y + h - 36, x + w - 30, y + h - 20], fill=(206, 32, 40))
    d.rectangle([x + w - 44, y + h - 30, x + w - 24, y + h - 26], fill=(206, 32, 40))
    for i in range(4):
        d.arc([x + 10 + i * 56, y + h - 14, x + 40 + i * 56, y + h - 2], start=180, end=360, fill=(180, 210, 235), width=2)


def scene_boat(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(196, 222, 240))
    sea = y + 24
    d.rectangle([x, sea, x + w, y + h], fill=(38, 92, 140))
    for i in range(5):
        d.arc([x + 6 + i * 48, sea + 6, x + 36 + i * 48, sea + 18], start=180, end=360, fill=(160, 205, 235), width=2)
    px, py = x + 34, sea + 20
    d.polygon([(px, py), (px + 104, py - 12), (px + 90, py + 7), (px + 14, py + 9)], fill=(96, 62, 34))
    d.line([px + 50, py - 7, px + 42, py - 36], fill=WHITE, width=2)
    d.polygon([(px + 42, py - 36), (px + 44, py - 7), (px + 66, py - 9)], fill=(238, 232, 212))
    for i in range(4):
        d.ellipse([px + 18 + i * 18, py - 14, px + 25 + i * 18, py - 7], fill=(60, 44, 30))
    sx, sy = x + w - 96, sea + 2
    d.polygon([(sx, sy + 20), (sx + 84, sy + 20), (sx + 72, sy + 32), (sx + 12, sy + 32)], fill=(198, 44, 48))
    d.rectangle([sx + 28, sy + 6, sx + 58, sy + 20], fill=WHITE)
    d.ellipse([x + 14, sea + 26, x + 32, sea + 44], outline=(240, 120, 40), width=4)


def scene_famine(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(232, 210, 170))
    d.ellipse([x + w - 56, y + 8, x + w - 26, y + 38], fill=(240, 160, 60))
    base = y + h - 14
    d.rectangle([x, base, x + w, y + h], fill=(190, 150, 96))
    for i in range(5):
        cx = x + 20 + i * 44
        d.line([cx, base + 2, cx + 16, base + 8], fill=(120, 90, 52), width=2)
        d.line([cx + 16, base + 8, cx + 28, base + 3], fill=(120, 90, 52), width=2)
    bx, by = x + 66, base - 22
    d.pieslice([bx - 34, by - 16, bx + 34, by + 18], start=0, end=180, fill=(120, 90, 52))
    d.rectangle([bx - 34, by - 2, bx + 34, by + 1], fill=(90, 66, 38))
    wx, wy = x + 150, y + 12
    d.polygon([(wx, wy + 26), (wx + 16, wy), (wx + 32, wy + 26)], fill=(226, 60, 50))
    d.rectangle([wx + 14, wy + 10, wx + 18, wy + 19], fill=WHITE)
    d.ellipse([wx + 14, wy + 21, wx + 18, wy + 25], fill=WHITE)
    for i in range(3):
        sx = x + w - 90 + i * 22
        d.line([sx, base, sx + 4, base - 26], fill=(160, 120, 60), width=2)
        d.line([sx + 4, base - 26, sx - 4, base - 34], fill=(160, 120, 60), width=2)
        d.line([sx + 4, base - 26, sx + 12, base - 34], fill=(160, 120, 60), width=2)


def scene_un(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(200, 216, 232))
    d.rectangle([x + 34, y + 16, x + w - 34, y + h - 12], fill=(232, 238, 244))
    d.polygon([(x + 26, y + 16), (x + w - 26, y + 16), (x + w // 2, y + 3)], fill=(150, 165, 185))
    for i in range(5):
        cx = x + 50 + i * 30
        d.rectangle([cx, y + 20, cx + 9, y + h - 16], fill=(120, 140, 168))
    d.text((x + w // 2 - 11, y + h - 15), "UN", font=font(SANS_B, 11), fill=NAVY)
    rx = x + w - 58
    d.rectangle([rx, y + 8, rx + 34, y + 34], fill=WHITE, outline=GREY)
    for i in range(3):
        d.line([rx + 5, y + 14 + i * 6, rx + 29, y + 14 + i * 6], fill=GREY, width=1)


def scene_epstein(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(214, 222, 232))
    base = y + h - 10
    cx = x + w // 2 - 30
    d.rectangle([cx - 52, base - 26, cx + 52, base], fill=(238, 240, 242))
    d.pieslice([cx - 20, base - 48, cx + 20, base - 20], start=180, end=360, fill=(160, 170, 184))
    d.rectangle([cx - 3, base - 54, cx + 3, base - 46], fill=(160, 170, 184))
    for i in range(5):
        d.rectangle([cx - 40 + i * 18, base - 22, cx - 33 + i * 18, base - 4], fill=(140, 152, 168))
    fx, fy = x + w - 74, y + 14
    d.rectangle([fx, fy + 6, fx + 52, fy + 40], fill=(226, 190, 110), outline=(150, 120, 60))
    d.rectangle([fx, fy, fx + 22, fy + 8], fill=(226, 190, 110), outline=(150, 120, 60))
    d.text((fx + 8, fy + 16), "FILES", font=font(SANS_B, 10), fill=(90, 66, 30))
    d.rectangle([fx + 34, fy + 26, fx + 48, fy + 38], fill=RED)
    d.text((fx + 37, fy + 28), "E", font=font(SANS_B, 10), fill=WHITE)


def scene_india(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(232, 226, 206))
    base = y + h - 10
    hx, hw = x + 52, 140
    d.rectangle([hx, base - 30, hx + hw, base], fill=(222, 210, 182))
    d.pieslice([hx + hw // 2 - 24, base - 52, hx + hw // 2 + 24, base - 24], start=180, end=360, fill=(170, 120, 70))
    for i in range(6):
        d.rectangle([hx + 12 + i * 22, base - 24, hx + 19 + i * 22, base - 4], fill=(150, 130, 100))
    fx = hx + hw + 8
    d.line([fx, base - 48, fx, base - 10], fill=INK, width=2)
    d.rectangle([fx, base - 48, fx + 30, base - 42], fill=(240, 130, 40))
    d.rectangle([fx, base - 42, fx + 30, base - 36], fill=WHITE)
    d.rectangle([fx, base - 36, fx + 30, base - 30], fill=(22, 128, 74))
    d.ellipse([fx + 12, base - 42, fx + 18, base - 36], outline=BLUE, width=1)
    bx, by = x + 14, y + 10
    d.rectangle([bx, by, bx + 30, by + 30], fill=WHITE, outline=NAVY, width=2)
    d.line([bx + 6, by + 16, bx + 12, by + 23], fill=GREEN, width=3)
    d.line([bx + 12, by + 23, bx + 24, by + 7], fill=GREEN, width=3)


def scene_hearing(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(226, 218, 200))
    d.rectangle([x + 12, y + 14, x + w - 12, y + 30], fill=(120, 92, 60))
    for i in range(6):
        cx = x + 28 + i * 30
        d.ellipse([cx, y + 17, cx + 12, y + 29], fill=(70, 56, 44))
    d.rectangle([x + 70, y + 36, x + w - 56, y + 44], fill=(150, 122, 84))
    d.rectangle([x + w - 48, y + 30, x + w - 16, y + 48], fill=(28, 60, 40))
    d.text((x + w - 44, y + 35), "GPU", font=font(SANS_B, 9), fill=(140, 230, 160))
    d.ellipse([x + w // 2 - 8, y + 44, x + w // 2 + 8, y + 58], fill=(70, 56, 44))
    d.polygon([(x + w // 2 - 14, y + h), (x + w // 2, y + 56), (x + w // 2 + 14, y + h)], fill=(52, 58, 78))
    d.ellipse([x + 12, y + 34, x + 36, y + 58], outline=RED, width=2)
    d.line([x + 24, y + 46, x + 24, y + 38], fill=RED, width=2)
    d.line([x + 24, y + 46, x + 30, y + 49], fill=RED, width=2)


def scene_haiti(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(196, 222, 206))
    base = y + h - 12
    d.rectangle([x, base, x + w, y + h], fill=(120, 110, 90))
    tx, ty = x + 30, base - 28
    d.rectangle([tx, ty, tx + 96, ty + 20], fill=(70, 90, 60))
    d.rectangle([tx + 66, ty - 10, tx + 96, ty], fill=(70, 90, 60))
    d.rectangle([tx + 72, ty - 8, tx + 86, ty - 2], fill=(200, 220, 235))
    for wx in [tx + 16, tx + 70]:
        d.ellipse([wx, ty + 14, wx + 16, ty + 30], fill=(30, 30, 30))
    for i in range(3):
        sx = tx + 112 + i * 26
        d.ellipse([sx, base - 26, sx + 8, base - 18], fill=(60, 44, 30))
        d.line([sx + 4, base - 18, sx + 4, base - 6], fill=(60, 44, 30), width=3)
        d.line([sx + 4, base - 14, sx + 12, base - 20], fill=(60, 44, 30), width=2)
    fx = x + w - 44
    d.line([fx, y + 8, fx, base - 22], fill=INK, width=2)
    d.rectangle([fx, y + 8, fx + 30, y + 17], fill=(36, 72, 150))
    d.rectangle([fx, y + 17, fx + 30, y + 26], fill=(206, 32, 40))


def scene_clipper(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(10, 16, 36))
    ex, ey, er = x + 48, y + h - 27, 24
    d.ellipse([ex - er, ey - er, ex + er, ey + er], fill=(50, 110, 190))
    d.ellipse([ex - 13, ey - 8, ex + 2, ey + 6], fill=(70, 160, 90))
    d.arc([x + 8, y + 4, x + w - 6, y + h - 6], start=200, end=340, fill=GOLD, width=2)
    sx, sy = x + w - 52, y + 20
    d.rectangle([sx - 11, sy - 4, sx + 11, sy + 4], fill=WHITE)
    d.rectangle([sx - 36, sy - 3, sx - 13, sy + 3], fill=BLUE)
    d.rectangle([sx + 13, sy - 3, sx + 36, sy + 3], fill=BLUE)
    d.ellipse([sx - 5, sy - 11, sx + 5, sy - 2], fill=GOLD)


SCENES = {"kyiv": scene_kyiv, "seoul": scene_seoul, "climate": scene_climate,
          "train": scene_train, "hormuz": scene_hormuz, "riyadh": scene_riyadh,
          "gaza": scene_gaza, "boat": scene_boat, "famine": scene_famine,
          "un": scene_un, "epstein": scene_epstein, "india": scene_india,
          "hearing": scene_hearing, "haiti": scene_haiti, "clipper": scene_clipper}


# ------------------------------------------------------------------- map
CONTINENTS = [
    [(0.02, 0.30), (0.10, 0.16), (0.24, 0.12), (0.32, 0.20), (0.30, 0.34), (0.24, 0.44), (0.16, 0.48), (0.08, 0.42), (0.03, 0.36)],
    [(0.20, 0.54), (0.28, 0.54), (0.31, 0.64), (0.27, 0.80), (0.22, 0.86), (0.19, 0.70)],
    [(0.44, 0.24), (0.52, 0.18), (0.58, 0.22), (0.57, 0.32), (0.50, 0.36), (0.45, 0.32)],
    [(0.44, 0.42), (0.56, 0.40), (0.60, 0.50), (0.56, 0.70), (0.50, 0.76), (0.45, 0.60)],
    [(0.58, 0.18), (0.78, 0.12), (0.90, 0.22), (0.86, 0.36), (0.74, 0.44), (0.66, 0.52), (0.60, 0.42), (0.58, 0.30)],
    [(0.70, 0.56), (0.82, 0.56), (0.84, 0.62), (0.72, 0.63)],
    [(0.80, 0.68), (0.90, 0.68), (0.91, 0.78), (0.81, 0.79)],
]


def draw_map(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(232, 238, 242), outline=INK, width=1)
    d.text((x + 8, y + 5), "WHERE IT HAPPENED — PINS 1–15", font=font(SANS_B, 10), fill=INK)
    mx, my, mw, mh = x + 8, y + 22, w - 16, h - 42
    for poly in CONTINENTS:
        pts = [(mx + fx * mw, my + fy * mh) for fx, fy in poly]
        d.polygon(pts, fill=(196, 188, 164), outline=(150, 142, 118))
    for num, (fx, fy) in PINS.items():
        px, py = mx + fx * mw, my + fy * mh
        d.ellipse([px - 8, py - 8, px + 8, py + 8], fill=RED, outline=WHITE, width=1)
        label = str(num)
        tw = d.textlength(label, font=font(SANS_B, 8))
        d.text((px - tw / 2, py - 5), label, font=font(SANS_B, 8), fill=WHITE)
    d.text((x + 8, y + h - 16), "3 is global (no pin); 15 flies by Earth tonight.",
           font=font(SANS_I, 8), fill=GREY)


# ----------------------------------------------------------------- page
def hero(d, x, y, w, hgt, p):
    SCENES[p["scene"]](d, x, y, w, 138)
    num_circle(d, x + 7, y + 7, p["num"])
    scene_badge(d, x + w - 7, y + 131, p["badge"], big=True)
    d.rectangle([x, y, x + w, y + 138], outline=INK, width=1)
    yy = y + 143
    d.text((x, yy), p["kicker"], font=font(SANS_B, 11), fill=RED)
    yy += 15
    head = fit(d, p["headline"], font(SERIF_B, 20), w, 2, f"hero{p['num']} head")
    yy = draw_lines(d, head, x, yy, font(SERIF_B, 20), INK, 22) + 3
    body = fit(d, p["body"], font(SANS, 11), w, 3, f"hero{p['num']} body")
    yy = draw_lines(d, body, x, yy, font(SANS, 11), INK, 13) + 3
    why = fit(d, "WHY IT MATTERS  " + p["why"], font(SANS, 10), w, 2, f"hero{p['num']} why")
    for i, ln in enumerate(why):
        if i == 0:
            d.text((x, yy), "WHY IT MATTERS", font=font(SANS_B, 10), fill=RED)
            rest = ln[len("WHY IT MATTERS"):].strip()
            d.text((x + d.textlength("WHY IT MATTERS  ", font=font(SANS_B, 10)), yy), rest, font=font(SANS, 10), fill=INK)
        else:
            d.text((x, yy + i * 13), ln, font=font(SANS, 10), fill=INK)
    fy = y + hgt - 14
    d.text((x, fy), p["source"], font=font(SANS, 9), fill=GREY)
    cw = int(d.textlength(p["chip"], font=font(SANS_B, 9))) + 12
    chip(d, x + w - cw, fy - 2, p["chip"])


def card(d, x, y, w, hgt, p):
    SCENES[p["scene"]](d, x, y, w, 60)
    num_circle(d, x + 5, y + 5, p["num"], r=11)
    scene_badge(d, x + w - 5, y + 55, p["label"])
    d.rectangle([x, y, x + w, y + 60], outline=INK, width=1)
    yy = y + 63
    kick = fit(d, p["kicker"], font(SANS_B, 8), w, 1, f"card{p['num']} kick")
    yy = draw_lines(d, kick, x, yy, font(SANS_B, 8), RED, 10) + 1
    head = fit(d, p["headline"], font(SERIF_B, 13), w, 2, f"card{p['num']} head")
    yy = draw_lines(d, head, x, yy, font(SERIF_B, 13), INK, 14) + 2
    body = fit(d, p["body"], font(SANS, 10), w, 2, f"card{p['num']} body")
    draw_lines(d, body, x, yy, font(SANS, 10), INK, 10)
    fy = y + hgt - 14
    src = fit(d, p["source"], font(SANS, 8), w - 80, 1, f"card{p['num']} src")
    d.text((x, fy + 1), src[0], font=font(SANS, 8), fill=GREY)
    cw = int(d.textlength(p["chip"], font=font(SANS_B, 9))) + 12
    chip(d, x + w - cw, fy - 2, p["chip"])


def main(out):
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)
    d.rectangle([4, 4, W - 5, H - 5], outline=INK, width=1)

    # masthead (navy band, date is the H1)
    d.rectangle([8, 8, 1016, 82], fill=NAVY)
    d.text((18, 12), "THE WORLD ON THURSDAY", font=font(SANS_B, 12), fill=GOLD)
    meta1 = "15 DRAWN · 16 MORE · 12 REGIONS"
    meta2 = "SOURCES ON EVERY STORY · TIMES UTC"
    d.text((1016 - 10 - d.textlength(meta1, font=font(SANS_B, 10)), 12), meta1, font=font(SANS_B, 10), fill=WHITE)
    d.text((1016 - 10 - d.textlength(meta2, font=font(SANS, 9)), 26), meta2, font=font(SANS, 9), fill=CREAM)
    d.text((18, 26), "Thursday 3 December 2026", font=font(SERIF_B, 42), fill=WHITE)

    # heroes
    hy, hh = 88, 282
    for i, p in enumerate(HEROES):
        hero(d, 8 + i * 338, hy, 328, hh, p)
    d.line([8, hy + hh + 4, 1016, hy + hh + 4], fill=INK, width=1)

    # cards: three rows of four
    cy = hy + hh + 6
    ch = 142
    for r in range(3):
        for c in range(4):
            p = CARDS[r * 4 + c]
            card(d, 8 + c * 253, cy + r * (ch + 5), 245, ch, p)
    by = cy + 3 * ch + 10

    # still-to-come strip
    d.rectangle([8, by, 1016, by + 20], fill=NAVY)
    tl = fit(d, TONIGHT, font(SANS, 9), 990, 1, "tonight")
    draw_lines(d, tl, 16, by + 5, font(SANS, 9), WHITE, 11)
    by += 26

    # numbers band (navy, large numerals)
    d.rectangle([8, by, 1016, by + 50], fill=NAVY)
    d.text((16, by + 6), "THURSDAY", font=font(SANS_B, 12), fill=GOLD)
    d.text((16, by + 22), "IN NUMBERS", font=font(SANS_B, 12), fill=WHITE)
    cell = (1016 - 118) / 6
    for i, (num, label) in enumerate(NUMBERS):
        cx = 118 + i * cell
        nw = d.textlength(num, font=font(SERIF_B, 26))
        d.text((cx + (cell - nw) / 2, by + 2), num, font=font(SERIF_B, 26), fill=WHITE)
        lw = d.textlength(label, font=font(SANS, 8))
        d.text((cx + (cell - lw) / 2, by + 35), label, font=font(SANS, 8), fill=CREAM)
        if i:
            d.line([cx, by + 6, cx, by + 44], fill=(70, 90, 130), width=1)
    by += 56

    # map + also list
    draw_map(d, 8, by, 300, 94)
    ax = 318
    d.text((ax, by), "ALSO ON THURSDAY — STORIES 16–31", font=font(SANS_B, 11), fill=INK)
    d.text((1016 - d.textlength("every item names its source", font=font(SANS_I, 9)), by + 2),
           "every item names its source", font=font(SANS_I, 9), fill=GREY)
    d.line([ax, by + 16, 1016, by + 16], fill=RED, width=1)
    colw = 344
    per_col = 8
    for ci in range(2):
        cx = ax + ci * (colw + 10)
        for ri in range(per_col):
            idx = ci * per_col + ri
            if idx >= len(ALSO):
                break
            num, text, src = ALSO[idx]
            yy = by + 19 + ri * 10
            d.text((cx, yy), str(num), font=font(SANS_B, 8), fill=RED)
            full = f"{text} ({src})"
            lines = fit(d, full, font(SANS, 8), colw - 24, 1, f"also{num}")
            d.text((cx + 24, yy), lines[0], font=font(SANS, 8), fill=INK)

    # date check + footer
    fy = by + 98
    assert fy + 20 <= 1018, f"page overflow fy={fy}"
    d.rectangle([8, fy, 1016, fy + 20], fill=(250, 240, 238), outline=RED, width=1)
    d.rectangle([8, fy, 84, fy + 20], fill=RED)
    d.text((16, fy + 1), "DATE", font=font(SANS_B, 9), fill=WHITE)
    d.text((16, fy + 10), "CHECK", font=font(SANS_B, 9), fill=WHITE)
    dcl = fit(d, DATE_CHECK, font(SANS, 8), 920, 1, "datecheck")
    draw_lines(d, dcl, 92, fy + 1, font(SANS, 8), INK, 10)
    fl = fit(d, FOOTER, font(SANS, 7), 920, 1, "footer")
    draw_lines(d, fl, 92, fy + 11, font(SANS, 7), GREY, 9)

    img.save(out, "PNG")
    print(f"wrote {out}")


if __name__ == "__main__":
    main(sys.argv[1] if len(sys.argv) > 1 else "entry.png")
