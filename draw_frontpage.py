#!/usr/bin/env python3
"""Draw the 3 December 2026 front page: THE WORLD IN ONE IMAGE.
1024x1024 broadsheet: masthead, lead panel with drawn Kyiv scene,
13 more panels, drawn Clipper + boat + train scenes, numbers strip,
region tally, day clock, 36 briefs, DATE CHECK footer.
Deterministic: no network, no clock, no randomness.
Run: python3 draw_frontpage.py [out.png]
"""
import sys
from collections import Counter
from PIL import Image, ImageDraw, ImageFont
from data03 import BRIEFS, DATE_CHECK_1, DATE_CHECK_2, NUMBERS, PANELS, REGIONS, SOURCES_LINE, TIMELINE

W, H = 1024, 1024
PAPER = (251, 247, 236); INK = (17, 17, 17); RED = (166, 25, 46)
NAVY = (20, 36, 62); BLUE = (29, 78, 137); GREY = (107, 107, 107)
GOLD = (212, 175, 55); WHITE = (255, 255, 255); TEAL = (18, 110, 110)
SERIF_B = "/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf"
SANS = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"
SANS_B = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"

def font(p, s): return ImageFont.truetype(p, s)

def wrap(d, t, f, w):
    lines, cur = [], ""
    for word in t.split():
        trial = word if not cur else cur + " " + word
        if d.textlength(trial, font=f) <= w: cur = trial
        else:
            if cur: lines.append(cur)
            cur = word
    if cur: lines.append(cur)
    return lines

def fit(d, t, f, w, mx, what):
    lines = wrap(d, t, f, w)
    if len(lines) > mx: raise SystemExit(f"OVERFLOW {what}: {len(lines)}>{mx} '{t}'")
    return lines

def chip(d, x, y, label):
    f = font(SANS_B, 9); w = int(d.textlength(label, font=f)) + 10
    d.rectangle([x, y, x + w, y + 13], fill=BLUE)
    d.text((x + 5, y + 2), label, font=f, fill=WHITE); return w

def panel(d, x, y, w, h, p, hs, bs, ks, max_body=4):
    d.text((x, y), p["kicker"], font=font(SANS_B, ks), fill=RED)
    hy = y + ks + 4
    head = fit(d, p["headline"], font(SERIF_B, hs), w, 3, f"p{p['num']} head")
    for i, ln in enumerate(head): d.text((x, hy + i * (hs + 2)), ln, font=font(SERIF_B, hs), fill=INK)
    by = hy + len(head) * (hs + 2) + 4
    body = fit(d, p["body"], font(SANS, bs), w, max_body, f"p{p['num']} body")
    for i, ln in enumerate(body): d.text((x, by + i * (bs + 3)), ln, font=font(SANS, bs), fill=INK)
    fy = y + h - 14
    d.text((x, fy), p["source"], font=font(SANS, 9), fill=GREY)
    chip(d, x + w - 66, fy - 1, p["chip"])

def scene_kyiv(d, x0, y0, w, h):
    d.rectangle([x0, y0, x0 + w, y0 + h], fill=(24, 30, 52))
    cx, cy, r = x0 + w - 60, y0 + 44, 24
    d.ellipse([cx - r, cy - r, cx + r, cy + r], fill=(240, 220, 170))
    base = y0 + h - 30
    for bx, bw, bh in [(0,40,50),(46,30,72),(82,38,40),(126,28,62),(160,42,46),(208,30,68),(244,36,38),(286,32,56)]:
        d.rectangle([x0+bx, base-bh, x0+bx+bw, base], fill=(10,14,28))
        for wy in range(base-bh+8, base-8, 12):
            d.rectangle([x0+bx+5, wy, x0+bx+11, wy+5], fill=GOLD)
    # drone trails
    for i, (sx, sy) in enumerate([(30, 30), (90, 18), (150, 36)]):
        d.line([x0+sx, y0+sy, x0+sx+70, y0+sy+26], fill=(255,120,90), width=2)
        d.ellipse([x0+sx+66, y0+sy+22, x0+sx+76, y0+sy+30], fill=WHITE)
    # smoke plume
    for i in range(5):
        d.ellipse([x0+180+i*8, base-90-i*10, x0+206+i*8, base-68-i*10], fill=(90,90,100))
    d.rectangle([x0, base, x0+w, y0+h], fill=(16,20,36))
    cap = "KYIV AT DAWN"; cw = d.textlength(cap, font=font(SANS_B, 12))
    d.text((x0 + (w-cw)/2, y0+h-20), cap, font=font(SANS_B, 12), fill=WHITE)

def scene_clipper(d, x0, y0, w, h):
    d.rectangle([x0, y0, x0+w, y0+h], fill=(8, 12, 30))
    ex, ey, er = x0+52, y0+h-42, 34
    d.ellipse([ex-er, ey-er, ex+er, ey+er], fill=(50,110,190))
    d.ellipse([ex-18, ey-10, ex+2, ey+8], fill=(70,160,90))
    d.arc([x0+10, y0+8, x0+w-6, y0+h-14], start=200, end=340, fill=GOLD, width=2)
    sx, sy = x0+w-52, y0+30
    d.rectangle([sx-14, sy-5, sx+14, sy+5], fill=WHITE)
    d.rectangle([sx-44, sy-3, sx-16, sy+3], fill=BLUE)
    d.rectangle([sx+16, sy-3, sx+44, sy+3], fill=BLUE)
    d.ellipse([sx-6, sy-14, sx+6, sy-2], fill=GOLD)
    cap = "CLIPPER · 20:14 UTC"; cw = d.textlength(cap, font=font(SANS_B, 10))
    d.text((x0+(w-cw)/2, y0+h-15), cap, font=font(SANS_B, 10), fill=WHITE)

def scene_boat(d, x0, y0, w, h):
    d.rectangle([x0, y0, x0+w, y0+h], fill=(30, 70, 105))
    for i in range(4):
        yy = y0 + 14 + i*12
        d.arc([x0+8+i*30, yy, x0+58+i*30, yy+14], start=180, end=360, fill=(150,200,230), width=2)
    d.polygon([(x0+30, y0+h-34), (x0+w-30, y0+h-34), (x0+w-48, y0+h-20), (x0+48, y0+h-20)], fill=(60,40,25))
    d.line([x0+w//2, y0+h-34, x0+w//2, y0+16], fill=WHITE, width=2)
    d.polygon([(x0+w//2, y0+16), (x0+w//2, y0+h-36), (x0+w//2+30, y0+h-36)], fill=(235,230,210))
    cap = "OFF MAURITANIA"; cw = d.textlength(cap, font=font(SANS_B, 10))
    d.text((x0+(w-cw)/2, y0+h-14), cap, font=font(SANS_B, 10), fill=WHITE)

def scene_train(d, x0, y0, w, h):
    d.rectangle([x0, y0, x0+w, y0+h], fill=(96, 30, 36))
    d.rectangle([x0+14, y0+h-46, x0+w-14, y0+h-22], fill=(30,60,44))
    d.rectangle([x0+14, y0+h-46, x0+w-14, y0+h-40], fill=GOLD)
    for i in range(6):
        d.rectangle([x0+22+i*24, y0+h-38, x0+38+i*24, y0+h-28], fill=(220,230,240))
    d.line([x0+8, y0+h-18, x0+w-8, y0+h-18], fill=WHITE, width=2)
    cap = "THE TRAIN HOME"; cw = d.textlength(cap, font=font(SANS_B, 10))
    d.text((x0+(w-cw)/2, y0+8), cap, font=font(SANS_B, 10), fill=WHITE)

def main(out):
    img = Image.new("RGB", (W, H), PAPER); d = ImageDraw.Draw(img)
    d.line([16, 10, 1008, 10], fill=INK, width=1)
    t = "THE WORLD IN ONE IMAGE"; tw = d.textlength(t, font=font(SERIF_B, 50))
    d.text(((W-tw)/2, 16), t, font=font(SERIF_B, 50), fill=INK)
    sub = "THURSDAY 3 DECEMBER 2026 · No. 3 · 50 STORIES · 11 REGIONS · $100 PRIZE POOL"
    sw = d.textlength(sub, font=font(SANS, 15)); d.text(((W-sw)/2, 74), sub, font=font(SANS, 15), fill=INK)
    d.line([16, 92, 1008, 92], fill=RED, width=3); d.line([16, 97, 1008, 97], fill=INK, width=1)
    # lead
    lead = PANELS[0]
    d.text((16, 104), lead["kicker"], font=font(SANS_B, 14), fill=RED)
    head = fit(d, lead["headline"], font(SERIF_B, 27), 620, 2, "lead head")
    for i, ln in enumerate(head): d.text((16, 126+i*29), ln, font=font(SERIF_B, 27), fill=INK)
    by = 126 + len(head)*29 + 5
    body = fit(d, lead["body"], font(SANS, 13), 620, 5, "lead body")
    for i, ln in enumerate(body): d.text((16, by+i*16), ln, font=font(SANS, 13), fill=INK)
    d.text((16, 262), lead["source"], font=font(SANS, 9), fill=GREY); chip(d, 16+620-66, 261, lead["chip"])
    scene_kyiv(d, 652, 104, 356, 172)
    d.line([16, 282, 1008, 282], fill=INK, width=1)
    # panels 2-7: 3 cols x 2 rows, with mini scenes in row 2 right cells? keep text; scenes strip below
    cols = [16, 352, 688]; rows = [290, 416]
    for i, p in enumerate(PANELS[1:7]):
        panel(d, cols[i % 3], rows[i // 3], 320, 120, p, 15, 11, 11, max_body=4)
    # scenes strip
    scene_train(d, 16, 542, 320, 58); scene_boat(d, 352, 542, 320, 58); scene_clipper(d, 688, 542, 320, 58)
    d.line([16, 606, 1008, 606], fill=INK, width=1)
    # panels 8-14: 7 narrow cols
    for i, p in enumerate(PANELS[7:14]):
        panel(d, 16 + i*142, 614, 132, 118, p, 12, 10, 9, max_body=4)
    # numbers
    d.rectangle([16, 738, 1008, 786], fill=NAVY); cell = 992/6
    for i, (num, label) in enumerate(NUMBERS):
        cx = 16 + i*cell; nw = d.textlength(num, font=font(SERIF_B, 22))
        d.text((cx+(cell-nw)/2, 744), num, font=font(SERIF_B, 22), fill=WHITE)
        lw = d.textlength(label, font=font(SANS_B, 9)); d.text((cx+(cell-lw)/2, 770), label, font=font(SANS_B, 9), fill=(200,205,215))
        if i: d.line([cx, 742, cx, 782], fill=(70,85,110), width=1)
    # tally + clock
    d.text((16, 794), "WHERE THE NEWS CAME FROM", font=font(SANS_B, 12), fill=INK)
    counts = Counter()
    for p in PANELS: counts[p["region"]] += 1
    for _, _, r in BRIEFS: counts[r] += 1
    total = sum(counts[r] for r in REGIONS); assert total == 50, f"tally {total}"
    top = max(counts[r] for r in REGIONS)
    for i, r in enumerate(REGIONS):
        x = 16 if i < 6 else 262; y = 814 + (i % 6)*10
        d.text((x, y), r.upper()[:12], font=font(SANS, 9), fill=INK)
        bw = int(110*counts[r]/top) if counts[r] else 0
        d.rectangle([x+104, y+1, x+104+bw, y+8], fill=BLUE)
        d.text((x+108+bw, y), str(counts[r]), font=font(SANS_B, 9), fill=INK)
    d.text((516, 794), "THURSDAY'S CLOCK — UTC", font=font(SANS_B, 12), fill=INK)
    d.line([516, 832, 1000, 832], fill=INK, width=2)
    for (tt, what, note), x in zip(TIMELINE, [526, 622, 718, 814, 910]):
        d.ellipse([x-5, 827, x+5, 837], fill=RED)
        tw2 = d.textlength(tt, font=font(SANS_B, 11)); d.text((x-tw2/2, 810), tt, font=font(SANS_B, 11), fill=RED)
        d.text((x-8, 842), what, font=font(SANS, 9), fill=INK)
        d.text((x-8, 854), note, font=font(SANS, 9), fill=GREY)
    d.text((516, 868), "Times as scheduled; results land after press.", font=font(SANS, 9), fill=GREY)
    # briefs header + 36 briefs in 6 cols x 6 rows (right side under clock + full width below tally?) -> full width block
    d.text((16, 880), "THE REST OF THE DAY — 36 BRIEFS", font=font(SANS_B, 11), fill=INK)
    d.line([16, 894, 1008, 894], fill=INK, width=1)
    bcols = [16, 182, 348, 514, 680, 846]; idx = 0
    for c in range(6):
        for r in range(6):
            lead_in, txt, _ = BRIEFS[idx]; idx += 1
            y = 898 + r*16
            full = lead_in + ": " + txt
            lines = fit(d, full, font(SANS, 8), 158, 2, f"brief {idx}")
            d.text((bcols[c], y), lines[0], font=font(SANS, 8), fill=INK)
            if len(lines) > 1: d.text((bcols[c], y+8), lines[1], font=font(SANS, 8), fill=INK)
    d.line([16, 992, 1008, 992], fill=INK, width=1)
    dc = DATE_CHECK_1 + " " + DATE_CHECK_2
    lines = fit(d, dc, font(SANS, 8), 992, 2, "datecheck")
    for i, ln in enumerate(lines): d.text((16, 995 + i*9), ln, font=font(SANS, 8), fill=GREY)
    src = fit(d, SOURCES_LINE, font(SANS, 8), 992, 1, "sources")
    d.text((16, 1016), src[0], font=font(SANS, 8), fill=GREY)
    img.save(out, "PNG"); print(f"wrote {out}")

if __name__ == "__main__":
    main(sys.argv[1] if len(sys.argv) > 1 else "entry.png")
