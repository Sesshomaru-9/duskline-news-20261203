#!/usr/bin/env python3
"""Draw entry.png: a newspaper front page summing up the world news of
Thursday 3 December 2026. Build-time only (uses Pillow); the graded
program, main.py, only copies the finished PNG. Deterministic: no clock,
no randomness, no network."""

import math

from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 1024
PAPER = (248, 244, 236)
INK = (20, 38, 62)
NAVY = (15, 36, 64)
RED = (179, 38, 30)
GOLD = (232, 196, 104)
GREY = (91, 107, 124)
LIGHT = (216, 210, 196)
WHITE = (255, 255, 255)
SKY = (191, 217, 232)
SEA = (46, 110, 142)

SERIF_B = "/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf"
SANS_B = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
SANS = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"


def font(path, size):
    return ImageFont.truetype(path, size)


def wrap(draw, text, fnt, max_w):
    """Greedy word wrap; returns list of lines."""
    lines, cur = [], ""
    for word in text.split(" "):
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


def para(draw, x, y, text, fnt, color, max_w, leading):
    for line in wrap(draw, text, fnt, max_w):
        draw.text((x, y), line, font=fnt, fill=color)
        y += leading
    return y


def headline(draw, x, y, text, fnt, color, max_w, leading):
    return para(draw, x, y, text, fnt, color, max_w, leading)


img = Image.new("RGB", (W, H), PAPER)
d = ImageDraw.Draw(img)

# ---------------------------------------------------------------- masthead
d.rectangle([0, 0, W, 118], fill=NAVY)
d.rectangle([0, 118, W, 122], fill=RED)
f_title = font(SERIF_B, 58)
t = "THE WORLD IN ONE DAY"
d.text(((W - d.textlength(t, font=f_title)) / 2, 14), t, font=f_title, fill=WHITE)
f_date = font(SANS_B, 25)
t2 = "THURSDAY  ·  3 DECEMBER 2026"
d.text(((W - d.textlength(t2, font=f_date)) / 2, 80), t2, font=f_date, fill=GOLD)

# ---------------------------------------------------------------- lead story
MX = 28
LX, LW = MX, 600            # lead text column
IX, IW = 660, 1024 - 28 - 660   # lead illustration column
LY = 140

f_kick = font(SANS_B, 20)
d.text((LX, LY), "UNITED STATES  —  SENATE UNANIMOUS", font=f_kick, fill=RED)
f_head = font(SANS_B, 40)
y = headline(d, LX, LY + 30, "CONGRESS PASSES EPSTEIN FILES BILL; NOW ON TRUMP'S DESK",
             f_head, INK, LW, 46)
f_deck = font(SANS, 19)
y = para(d, LX, y + 8,
         "The Senate passes the second Epstein Files Transparency Act by "
         "unanimous consent, a day after the House voted 419–4 — letting "
         "survivors, states and Congress sue for records still withheld.",
         f_deck, INK, LW, 26)

# lead illustration: the U.S. Capitol dome, with a file folder
ix0, iy0, ix1, iy1 = IX, 140, 1024 - 28, 400
d.rectangle([ix0, iy0, ix1, iy1], outline=LIGHT, width=2)
d.rectangle([ix0, iy0, ix1, iy0 + 150], fill=SKY)
d.rectangle([ix0, iy0 + 150, ix1, iy1 - 24], fill=(226, 232, 236))
# sun
d.ellipse([ix0 + 18, iy0 + 16, ix0 + 58, iy0 + 56], fill=(240, 200, 90))
# capitol: dome
cx = (ix0 + ix1) // 2
d.polygon([(cx - 52, iy0 + 96), (cx - 52, iy0 + 78), (cx - 30, iy0 + 52),
           (cx - 12, iy0 + 42), (cx + 12, iy0 + 42), (cx + 30, iy0 + 52),
           (cx + 52, iy0 + 78), (cx + 52, iy0 + 96)], fill=WHITE,
          outline=INK)
d.rectangle([cx - 3, iy0 + 28, cx + 3, iy0 + 44], fill=INK)
d.ellipse([cx - 6, iy0 + 22, cx + 6, iy0 + 34], fill=INK)
# drum and columns
d.rectangle([cx - 58, iy0 + 96, cx + 58, iy0 + 104], fill=WHITE, outline=INK)
for i in range(5):
    px = cx - 48 + i * 22
    d.rectangle([px, iy0 + 104, px + 10, iy0 + 158], fill=WHITE, outline=INK)
d.rectangle([cx - 66, iy0 + 158, cx + 66, iy0 + 166], fill=WHITE, outline=INK)
d.rectangle([cx - 78, iy0 + 166, cx + 78, iy0 + 176], fill=WHITE, outline=INK)
# steps
d.rectangle([ix0, iy0 + 176, ix1, iy0 + 186], fill=(200, 206, 210))
d.rectangle([ix0, iy0 + 186, ix1, iy0 + 196], fill=(214, 220, 224))
# flags flanking the dome
for fx in (ix0 + 26, ix1 - 34):
    d.rectangle([fx, iy0 + 92, fx + 4, iy0 + 176], fill=INK)
    d.polygon([(fx + 4, iy0 + 92), (fx + 34, iy0 + 100), (fx + 4, iy0 + 110)],
              fill=RED)
# small document on the ground, bottom-left of the illustration
dx0, dy0 = ix0 + 22, iy0 + 200
d.rectangle([dx0, dy0, dx0 + 62, dy0 + 36], fill=WHITE, outline=INK, width=2)
d.polygon([(dx0 + 46, dy0), (dx0 + 62, dy0 + 14), (dx0 + 46, dy0 + 14)],
          fill=LIGHT, outline=INK)
for i, lw in enumerate((44, 36, 48)):
    d.line([dx0 + 8, dy0 + 10 + i * 8, dx0 + 8 + lw, dy0 + 10 + i * 8],
           fill=GREY, width=2)
d.rectangle([ix0, iy1 - 24, ix1, iy1], fill=NAVY)
d.text((ix0 + 8, iy1 - 20), "THE U.S. CAPITOL, 3 DECEMBER",
       font=font(SANS_B, 13), fill=WHITE)

d.line([MX, 424, W - MX, 424], fill=INK, width=3)

# ---------------------------------------------------------------- story cards
def card(x, y, w, h, kicker, head, deck, draw_icon):
    d.rectangle([x, y, x + w, y + h], fill=WHITE, outline=LIGHT, width=2)
    d.rectangle([x, y, x + w, y + 6], fill=RED)
    draw_icon(x + 14, y + 12, w - 28, 78)
    ty = y + 98
    d.text((x + 14, ty), kicker, font=font(SANS_B, 17), fill=RED)
    ty = headline(d, x + 14, ty + 22, head, font(SANS_B, 24), INK, w - 28, 26)
    para(d, x + 14, ty + 5, deck, font(SANS, 17), INK, w - 28, 20)


def icon_ballot(x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(238, 236, 228))
    # parliament building
    d.rectangle([x + 96, y + 10, x + 180, y + 76], fill=WHITE, outline=INK, width=2)
    d.polygon([(x + 88, y + 12), (x + 138, y - 2), (x + 188, y + 12)], fill=RED)
    for i in range(3):
        px = x + 108 + i * 26
        d.rectangle([px, y + 26, px + 10, y + 62], fill=INK)
    d.rectangle([x + 96, y + 62, x + 180, y + 68], fill=INK)
    # ballot box
    d.rectangle([x + 30, y + 34, x + 78, y + 74], fill=(40, 80, 160))
    d.rectangle([x + 24, y + 26, x + 84, y + 36], fill=(30, 60, 120))
    d.rectangle([x + 44, y + 29, x + 64, y + 33], fill=WHITE)
    d.line([x + 36, y + 44, x + 48, y + 60], fill=WHITE, width=4)
    d.line([x + 48, y + 60, x + 72, y + 40], fill=WHITE, width=4)


def icon_blast(x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(20, 32, 54))
    for sx, sy in ((x + 30, y + 18), (x + 220, y + 26), (x + 130, y + 12),
                   (x + 250, y + 66), (x + 44, y + 66)):
        d.ellipse([sx, sy, sx + 4, sy + 4], fill=WHITE)
    # city skyline
    for bx, bw, bh in ((x + 20, 34, 46), (x + 60, 28, 62), (x + 94, 40, 38),
                       (x + 140, 30, 56), (x + 176, 36, 44), (x + 218, 30, 66)):
        d.rectangle([bx, y + 84 - bh, bx + bw, y + 84], fill=(70, 90, 115))
    # explosion star over the skyline
    cx, cy = x + w // 2, y + 34
    pts = []
    for i in range(12):
        ang = math.pi * i / 6
        r = 22 if i % 2 == 0 else 9
        pts.append((cx + r * math.cos(ang), cy + r * math.sin(ang)))
    d.polygon(pts, fill=(240, 150, 40))
    d.ellipse([cx - 7, cy - 7, cx + 7, cy + 7], fill=(255, 220, 120))


def icon_boat(x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(214, 232, 240))
    # hull
    d.polygon([(x + 60, y + 44), (x + 216, y + 44), (x + 196, y + 68),
               (x + 80, y + 68)], fill=(120, 60, 40))
    d.rectangle([x + 132, y + 16, x + 138, y + 44], fill=INK)
    d.polygon([(x + 138, y + 16), (x + 176, y + 30), (x + 138, y + 32)],
              fill=RED)
    for i in range(4):
        d.ellipse([x + 78 + i * 30, y + 48, x + 88 + i * 30, y + 58],
                  fill=WHITE)
    for wy in (y + 74,):
        for wx in range(x + 8, x + w - 20, 30):
            d.arc([wx, wy, wx + 22, wy + 12], 180, 360, fill=SEA, width=3)


def icon_rain(x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(226, 236, 244))
    cx, cy = x + w // 2, y + 34
    d.ellipse([cx - 62, cy - 16, cx - 6, cy + 22], fill=(120, 135, 150))
    d.ellipse([cx - 30, cy - 28, cx + 34, cy + 22], fill=(120, 135, 150))
    d.ellipse([cx + 6, cy - 14, cx + 62, cy + 22], fill=(120, 135, 150))
    d.rectangle([cx - 62, cy + 4, cx + 62, cy + 22], fill=(120, 135, 150))
    for i, rx in enumerate((cx - 44, cx - 12, cx + 20, cx + 48)):
        d.line([rx, cy + 32, rx - 6, cy + 52], fill=SEA, width=4)
    # house under the rain
    d.polygon([(x + 108, y + 62), (x + 138, y + 46), (x + 168, y + 62)],
              fill=RED)
    d.rectangle([x + 114, y + 62, x + 162, y + 82], fill=(200, 180, 150))


def icon_oil(x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(238, 236, 228))
    # rising chart
    d.line([x + 24, y + 66, x + 96, y + 48, x + 150, y + 54, x + 224, y + 16],
           fill=RED, width=4)
    d.polygon([(x + 224, y + 16), (x + 212, y + 16), (x + 224, y + 28)],
              fill=RED)
    # oil barrel
    d.rectangle([x + 96, y + 30, x + 176, y + 82], fill=INK)
    d.ellipse([x + 96, y + 24, x + 176, y + 38], fill=(40, 60, 90))
    d.ellipse([x + 96, y + 74, x + 176, y + 88], fill=(30, 45, 70))
    d.rectangle([x + 96, y + 46, x + 176, y + 50], fill=(60, 80, 105))
    d.rectangle([x + 96, y + 62, x + 176, y + 66], fill=(60, 80, 105))
    d.text((x + 122, y + 52), "OIL", font=font(SANS_B, 15), fill=WHITE)


def icon_chess(x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(238, 236, 228))
    # chessboard
    bx0, by0, sq = x + 96, y + 6, 11
    for r in range(6):
        for c in range(6):
            if (r + c) % 2 == 0:
                d.rectangle([bx0 + c * sq, by0 + r * sq,
                             bx0 + (c + 1) * sq, by0 + (r + 1) * sq],
                            fill=INK)
    d.rectangle([bx0, by0, bx0 + 6 * sq, by0 + 6 * sq], outline=INK, width=2)
    # knight piece
    kx, ky = x + 52, y + 40
    d.polygon([(kx - 16, ky + 22), (kx - 16, ky - 6), (kx - 6, ky - 14),
               (kx + 2, ky - 22), (kx + 14, ky - 18), (kx + 10, ky - 6),
               (kx + 16, ky + 4), (kx + 16, ky + 22)], fill=WHITE,
              outline=INK)
    d.ellipse([kx + 2, ky - 16, kx + 8, ky - 10], fill=INK)
    d.rectangle([kx - 20, ky + 22, kx + 20, ky + 28], fill=WHITE, outline=INK)
    # pawn
    px, py = x + 216, y + 56
    d.ellipse([px - 9, py - 14, px + 9, py + 4], fill=RED)
    d.rectangle([px - 14, py + 4, px + 14, py + 10], fill=RED)


CW, CH, GAP = 304, 270, 20
CY1, CY2 = 436, 716
cards1 = [
    ("INDIA", "LOK SABHA PASSES DELIMITATION BILL",
     "363 votes in favour; Parliament to grow to 850 seats, with a 33% "
     "women's quota.", icon_ballot),
    ("UKRAINE", "RUSSIAN STRIKES HIT KYIV",
     "Missile and drone attacks hit the capital, damaging the British "
     "ambassador's residence.", icon_blast),
    ("MIGRATION", "100+ FEARED DEAD OFF MAURITANIA",
     "Migrants bound for the Canary Islands; the IOM calls it another "
     "deadly Atlantic crossing.", icon_boat),
]
cards2 = [
    ("WEATHER", "CALIFORNIA STORM KILLS AT LEAST ONE",
     "Record rain swamps Los Angeles; a state of emergency as more "
     "storms loom.", icon_rain),
    ("MARKETS", "BRENT CRUDE TOPS $96 ON HORMUZ FEARS",
     "Oil climbs as shipping risks grow; tributes pour in for Warren "
     "Buffett, 96.", icon_oil),
    ("SPORT", "GUKESH ENDS LOSING RUN IN CHESS FINAL",
     "Game 7 ends in a draw; challenger Sindarov still leads by two "
     "points.", icon_chess),
]
for i, (k, h, dk, ic) in enumerate(cards1):
    card(MX + i * (CW + GAP), CY1, CW, CH, k, h, dk, ic)
for i, (k, h, dk, ic) in enumerate(cards2):
    card(MX + i * (CW + GAP), CY2, CW, CH, k, h, dk, ic)

# ---------------------------------------------------------------- footer
d.line([MX, 994, W - MX, 994], fill=INK, width=2)
f_foot = font(SANS, 13)
t3 = ("ALSO: Trump seeks $1.5tn defence budget  ·  Germany plans €6.7bn space defence  ·  "
      "UN: Israel may have committed war crimes in Lebanon")
d.text(((W - d.textlength(t3, font=f_foot)) / 2, 1002), t3, font=f_foot, fill=GREY)

img.save("entry.png", optimize=True)
print("saved entry.png")
