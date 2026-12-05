#!/usr/bin/env python3
"""Draw the 4 December 2026 world-news front page (1024x1024 PNG).

All facts were verified against AP / Reuters / Al Jazeera reporting dated
4 December 2026; see README.md for sources. Run: python3 draw.py
"""
from PIL import Image, ImageDraw, ImageFont
import math, os

W = H = 1024
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "entry.png")

PAPER = (247, 243, 233)
INK = (24, 26, 32)
RED = (178, 34, 34)
NAVY = (22, 42, 74)
TEAL = (13, 107, 107)
GOLD = (196, 138, 26)
GREY = (92, 96, 104)
LIGHT = (255, 253, 247)

SERIF_B = "/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf"
SERIF = "/usr/share/fonts/truetype/dejavu/DejaVuSerif.ttf"
SANS_B = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
SANS = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"

def F(path, size):
    return ImageFont.truetype(path, size)

img = Image.new("RGB", (W, H), PAPER)
d = ImageDraw.Draw(img, "RGBA")

def wrap(text, font, max_w):
    words, lines, cur = text.split(), [], ""
    for w in words:
        t = (cur + " " + w).strip()
        if d.textlength(t, font=font) <= max_w:
            cur = t
        else:
            lines.append(cur); cur = w
    if cur: lines.append(cur)
    return lines

def text_block(x, y, text, font, fill, max_w, leading=1.18, align="left"):
    for line in wrap(text, font, max_w):
        tx = x if align == "left" else x + (max_w - d.textlength(line, font=font)) / 2
        d.text((tx, y), line, font=font, fill=fill)
        y += font.size * leading
    return y

def panel(x, y, w, h, accent):
    d.rounded_rectangle([x, y, x + w, y + h], 14, fill=LIGHT, outline=(210, 204, 188), width=2)
    d.rounded_rectangle([x, y, x + w, y + 10], 5, fill=accent)

def kicker(x, y, text, color):
    d.text((x, y), text, font=F(SANS_B, 19), fill=color)
    return y + 28

# ---------- masthead ----------
d.rectangle([0, 0, W, 148], fill=NAVY)
d.text((36, 18), "THE WORLD IN ONE DAY", font=F(SERIF_B, 52), fill=(255, 255, 255))
d.text((38, 84), "FRIDAY  ·  4 DECEMBER 2026", font=F(SANS_B, 34), fill=(255, 205, 92))
d.text((W - 36 - d.textlength("SIX STORIES", font=F(SANS_B, 22)), 92), "SIX STORIES", font=F(SANS_B, 22), fill=(200, 214, 235))
d.rectangle([0, 148, W, 156], fill=RED)

# ---------- lead: Sarov ----------
x, y, w, h = 28, 176, 596, 318
panel(x, y, w, h, RED)
# illustration: factory + atom + flame
ix, iy = x + 310, y + 132
d.rectangle([ix, iy + 92, ix + 210, iy + 168], fill=(70, 78, 92))
d.rectangle([ix + 18, iy + 40, ix + 52, iy + 168], fill=(92, 100, 114))
d.rectangle([ix + 140, iy + 62, ix + 168, iy + 168], fill=(92, 100, 114))
for wx in range(ix + 70, ix + 200, 26):
    d.rectangle([wx, iy + 112, wx + 15, iy + 132], fill=(255, 205, 92))
# flame burst
cx, cy = ix + 35, iy + 26
for ang, ln, col in [(0, 44, (232, 116, 26)), (45, 36, (245, 166, 35)), (90, 46, (232, 116, 26)),
                     (135, 34, (245, 166, 35)), (180, 42, (232, 116, 26)), (225, 32, (245, 166, 35)),
                     (270, 40, (232, 116, 26)), (315, 34, (245, 166, 35))]:
    a = math.radians(ang)
    d.line([cx, cy, cx + ln * math.cos(a), cy + ln * math.sin(a)], fill=col, width=9)
d.ellipse([cx - 17, cy - 17, cx + 17, cy + 17], fill=(250, 197, 66))
# atom symbol
ax, ay = ix + 30, iy + 138
for rot in (0, 60, 120):
    pts = []
    for t in range(0, 361, 6):
        a = math.radians(t); r = math.radians(rot)
        ex, ey = 52 * math.cos(a), 20 * math.sin(a)
        pts.append((ax + ex * math.cos(r) - ey * math.sin(r), ay + ex * math.sin(r) + ey * math.cos(r)))
    d.line(pts, fill=TEAL, width=4)
d.ellipse([ax - 8, ay - 8, ax + 8, ay + 8], fill=TEAL)

ty = kicker(x + 24, y + 22, "RUSSIA  ·  SAROV", RED)
ty = text_block(x + 24, ty, "Blast at nuclear-arms research centre kills 5", F(SERIF_B, 37), INK, w - 48, 1.12)
text_block(x + 24, y + 188, "A gunpowder charge self-detonated at a munitions plant in closed Sarov. Officials and the IAEA: radiation normal, no leak.",
           F(SANS, 19), (52, 55, 62), 262, 1.2)

# ---------- Gaza ----------
x, y, w, h = 644, 176, 352, 318
panel(x, y, w, h, TEAL)
ty = kicker(x + 22, y + 22, "GAZA  ·  CEASEFIRE PLAN", TEAL)
ty = text_block(x + 22, ty, "Peace force could enter Gaza in 30–60 days", F(SERIF_B, 32), INK, w - 44, 1.14)
# big number
d.text((x + 22, ty + 8), "500", font=F(SANS_B, 64), fill=TEAL)
d.text((x + 22 + d.textlength("500", font=F(SANS_B, 64)) + 12, ty + 34), "troops first,\nat Rafah", font=F(SANS_B, 21), fill=INK)
text_block(x + 22, ty + 96, "Board of Peace chief Mladenov told AP deployment is near; police training in Egypt starts “very soon”.",
           F(SANS, 18), (52, 55, 62), w - 44, 1.2)

# ---------- row 2: Iran / US jobs / Papua ----------
panels = [
    ("IRAN  ·  TEHRAN SUMMIT", GOLD, "Iran courts neighbours against sanctions",
     "Tehran hosted the 10-nation ECO summit, seeking trade ties as a US blockade chokes oil exports."),
    ("UNITED STATES  ·  JOBS", NAVY, "US payrolls fall 6,000 in November",
     "Hiring unexpectedly shrank; unemployment still eased to 4.0% as 178,000 people left the workforce. Leisure and hospitality lost 31,000 jobs."),
    ("INDONESIA  ·  PAPUA", RED, "Papua death toll rises to 62",
     "Police said 69 were injured and over 11,000 evacuated after days of riots linked to the independence-anniversary protests; 39 died in Wamena alone."),
]
px = 28
for kick, accent, head, body in panels:
    w2, h2, y2 = 312, 296, 514
    panel(px, y2, w2, h2, accent)
    ty = kicker(px + 20, y2 + 20, kick, accent)
    ty = text_block(px + 20, ty, head, F(SERIF_B, 29), INK, w2 - 40, 1.14)
    text_block(px + 20, ty + 10, body, F(SANS, 19), (52, 55, 62), w2 - 40, 1.24)
    px += w2 + 16

# ---------- bottom strip: France ----------
x, y, w, h = 28, 830, 968, 118
panel(x, y, w, h, GOLD)
# candle / home icon
cx, cy = x + 62, y + 62
d.ellipse([cx - 30, cy - 30, cx + 30, cy + 30], outline=GOLD, width=5)
d.polygon([(cx, cy - 18), (cx + 11, cy + 2), (cx - 11, cy + 2)], fill=(245, 166, 35))
d.rectangle([cx - 5, cy + 4, cx + 5, cy + 20], fill=INK)
ty = kicker(x + 118, y + 18, "FRANCE → FRENCH GUIANA  ·  AFTER 134 YEARS", GOLD)
text_block(x + 118, ty, "Remains of six Indigenous people shown in an 1892 Paris “human zoo” arrive home for burial. Macron: an “act of truth”.",
           F(SERIF_B, 23), INK, w - 150, 1.12)

# ---------- footer ----------
d.text((28, 966), "FRIDAY 4 DECEMBER 2026  ·  Reported that day by AP, Reuters and Al Jazeera", font=F(SANS_B, 19), fill=GREY)
d.text((28, 992), "Sarov blast · Gaza force · Tehran summit · US jobs · Papua toll · A homecoming after 134 years", font=F(SANS, 18), fill=GREY)

img.save(OUT, optimize=True)
print(OUT, os.path.getsize(OUT), "bytes", img.size)
