#!/usr/bin/env python3
"""Draw entry.png: a newspaper front page summing up the world news of
Sunday 6 December 2026. Build-time only (uses Pillow); the graded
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
t2 = "SUNDAY  ·  6 DECEMBER 2026"
d.text(((W - d.textlength(t2, font=f_date)) / 2, 80), t2, font=f_date, fill=GOLD)

# ---------------------------------------------------------------- lead story
MX = 28
LX, LW = MX, 600            # lead text column
IX, IW = 660, 1024 - 28 - 660   # lead illustration column
LY = 140

f_kick = font(SANS_B, 20)
d.text((LX, LY), "UNITED STATES  —  FORT HOOD, TEXAS", font=f_kick, fill=RED)
f_head = font(SANS_B, 40)
y = headline(d, LX, LY + 30, "FORT HOOD SHOOTER EXECUTED BY FIRING SQUAD",
             f_head, INK, LW, 46)
f_deck = font(SANS, 19)
y = para(d, LX, y + 8,
         "Nidal Hasan, who killed 13 people in 2009, is put to death by a "
         "14-soldier firing squad on Saturday — the first U.S. military "
         "firing squad since World War II.",
         f_deck, INK, LW, 26)
f_src = font(SANS_B, 14)
d.text((LX, y + 10), "AP · WSJ · CNN — 5 DEC 2026", font=f_src, fill=GREY)

# lead illustration: flag at half-mast over the Fort Hood gate
ix0, iy0, ix1, iy1 = IX, 140, 1024 - 28, 400
d.rectangle([ix0, iy0, ix1, iy1], outline=LIGHT, width=2)
d.rectangle([ix0, iy0, ix1, iy0 + 150], fill=SKY)
d.rectangle([ix0, iy0 + 150, ix1, iy1 - 24], fill=(226, 232, 236))
# sun
d.ellipse([ix0 + 18, iy0 + 16, ix0 + 58, iy0 + 56], fill=(240, 200, 90))
# flagpole with the flag at half-mast
px = ix0 + 240
d.rectangle([px, iy0 + 14, px + 6, iy0 + 196], fill=INK)
d.ellipse([px - 3, iy0 + 8, px + 9, iy0 + 20], fill=GOLD)
# flag, lowered to half-mast
fx0, fy0 = px + 6, iy0 + 66
d.rectangle([fx0, fy0, fx0 + 78, fy0 + 46], fill=WHITE, outline=INK, width=2)
for i in range(4):
    d.rectangle([fx0, fy0 + i * 12, fx0 + 78, fy0 + i * 12 + 6], fill=RED)
d.rectangle([fx0, fy0, fx0 + 32, fy0 + 24], fill=NAVY)
for sx in range(4):
    for sy in range(3):
        d.ellipse([fx0 + 5 + sx * 8, fy0 + 4 + sy * 8,
                   fx0 + 8 + sx * 8, fy0 + 7 + sy * 8], fill=WHITE)
# base gate: two pillars and a sign
d.rectangle([ix0 + 20, iy0 + 130, ix0 + 44, iy0 + 206], fill=(150, 140, 125))
d.rectangle([ix0 + 292, iy0 + 130, ix0 + 316, iy0 + 206], fill=(150, 140, 125))
d.rectangle([ix0 + 20, iy0 + 122, ix0 + 316, iy0 + 136], fill=INK)
d.text((ix0 + 96, iy0 + 96), "FORT HOOD", font=font(SANS_B, 18), fill=INK)
# fence lines
for fy in (iy0 + 148, iy0 + 164, iy0 + 180):
    d.line([ix0 + 44, fy, ix0 + 292, fy], fill=GREY, width=2)
d.rectangle([ix0, iy1 - 24, ix1, iy1], fill=NAVY)
d.text((ix0 + 8, iy1 - 20), "FORT HOOD, TEXAS — 5 DECEMBER",
       font=font(SANS_B, 13), fill=WHITE)

d.line([MX, 424, W - MX, 424], fill=INK, width=3)

# ---------------------------------------------------------------- story cards
def card(x, y, w, h, kicker, head, deck, source, draw_icon):
    d.rectangle([x, y, x + w, y + h], fill=WHITE, outline=LIGHT, width=2)
    d.rectangle([x, y, x + w, y + 6], fill=RED)
    draw_icon(x + 14, y + 12, w - 28, 78)
    ty = y + 98
    d.text((x + 14, ty), kicker, font=font(SANS_B, 17), fill=RED)
    ty = headline(d, x + 14, ty + 22, head, font(SANS_B, 24), INK, w - 28, 26)
    para(d, x + 14, ty + 5, deck, font(SANS, 17), INK, w - 28, 20)
    d.text((x + 14, y + h - 24), source, font=font(SANS_B, 13), fill=GREY)


def icon_mine(x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(238, 232, 214))
    # mountains
    d.polygon([(x + 10, y + 78), (x + 90, y + 12), (x + 170, y + 78)],
              fill=(150, 130, 105))
    d.polygon([(x + 120, y + 78), (x + 200, y + 22), (x + 270, y + 78)],
              fill=(120, 100, 80))
    # snow caps
    d.polygon([(x + 78, y + 24), (x + 90, y + 12), (x + 102, y + 24)],
              fill=WHITE)
    d.polygon([(x + 190, y + 32), (x + 200, y + 22), (x + 210, y + 32)],
              fill=WHITE)
    # mine entrance
    d.rectangle([x + 108, y + 46, x + 168, y + 78], fill=(40, 32, 26))
    d.pieslice([x + 108, y + 26, x + 168, y + 66], 180, 360, fill=(40, 32, 26))
    # crossed pickaxes
    d.line([x + 30, y + 60, x + 70, y + 24], fill=INK, width=5)
    d.line([x + 246, y + 60, x + 206, y + 24], fill=INK, width=5)
    d.arc([x + 52, y + 12, x + 84, y + 34], 200, 340, fill=INK, width=5)
    d.arc([x + 192, y + 12, x + 224, y + 34], 200, 340, fill=INK, width=5)


def icon_jet(x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=SKY)
    d.ellipse([x + 20, y + 10, x + 52, y + 42], fill=(240, 200, 90))
    # sea
    d.rectangle([x, y + 60, x + w, y + h], fill=SEA)
    for wx in range(x + 6, x + w - 16, 28):
        d.arc([wx, y + 64, wx + 20, y + 74], 180, 360, fill=WHITE, width=2)
    # jet silhouette
    jx, jy = x + 78, y + 26
    d.polygon([(jx, jy + 6), (jx + 120, jy), (jx + 132, jy + 6),
               (jx + 120, jy + 12), (jx, jy + 12)], fill=INK)
    d.polygon([(jx + 52, jy + 12), (jx + 78, jy + 26), (jx + 96, jy + 12)],
              fill=INK)
    d.polygon([(jx + 84, jy), (jx + 100, jy - 12), (jx + 112, jy)],
              fill=INK)
    d.polygon([(jx + 118, jy + 2), (jx + 136, jy + 6), (jx + 118, jy + 10)],
              fill=(90, 110, 130))
    # parachute of the rescued pilot
    d.pieslice([x + 196, y + 8, x + 244, y + 40], 180, 360, fill=RED)
    d.line([x + 202, y + 26, x + 216, y + 46], fill=INK, width=2)
    d.line([x + 238, y + 26, x + 224, y + 46], fill=INK, width=2)
    d.line([x + 220, y + 24, x + 220, y + 46], fill=INK, width=2)
    d.ellipse([x + 214, y + 46, x + 226, y + 58], fill=INK)


def icon_missile(x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(20, 32, 54))
    for sx, sy in ((x + 24, y + 14), (x + 240, y + 18), (x + 130, y + 10),
                   (x + 258, y + 58), (x + 40, y + 56)):
        d.ellipse([sx, sy, sx + 4, sy + 4], fill=WHITE)
    # Riyadh tower (Kingdom Centre style, tall with an arch top)
    tx = x + 108
    d.rectangle([tx, y + 18, tx + 60, y + 84], fill=(70, 90, 115))
    d.polygon([(tx, y + 18), (tx + 30, y + 2), (tx + 60, y + 18)],
              fill=(70, 90, 115))
    d.rectangle([tx + 22, y + 26, tx + 38, y + 40], fill=SKY)
    for bx, bw, bh in ((x + 20, 30, 40), (x + 56, 26, 54), (x + 176, 28, 48),
                       (x + 210, 32, 38)):
        d.rectangle([bx, y + 84 - bh, bx + bw, y + 84], fill=(50, 68, 90))
    # intercept burst over the tower
    cx, cy = x + 216, y + 26
    pts = []
    for i in range(12):
        ang = math.pi * i / 6
        r = 20 if i % 2 == 0 else 8
        pts.append((cx + r * math.cos(ang), cy + r * math.sin(ang)))
    d.polygon(pts, fill=(240, 150, 40))
    d.ellipse([cx - 6, cy - 6, cx + 6, cy + 6], fill=(255, 220, 120))


def icon_tunnel(x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(60, 58, 52))
    # tunnel mouth
    d.rectangle([x + 78, y + 14, x + 198, y + 78], fill=(20, 18, 16))
    d.pieslice([x + 78, y - 6, x + 198, y + 54], 180, 360, fill=(20, 18, 16))
    # flames inside the mouth
    for fx, fh, col in ((x + 108, 34, (240, 120, 30)), (x + 128, 46, (255, 180, 40)),
                        (x + 150, 30, (240, 120, 30))):
        d.polygon([(fx, y + 74), (fx + 8, y + 74 - fh), (fx + 16, y + 74)],
                  fill=col)
    # road and lane dashes
    d.rectangle([x, y + 66, x + w, y + 78], fill=(90, 88, 82))
    for rx in range(x + 12, x + w - 12, 34):
        d.line([rx, y + 72, rx + 18, y + 72], fill=(240, 220, 120), width=3)
    # warning triangle
    d.polygon([(x + 224, y + 18), (x + 244, y + 52), (x + 204, y + 52)],
              fill=(240, 200, 40), outline=INK)
    d.text((x + 221, y + 32), "!", font=font(SANS_B, 18), fill=INK)


def icon_gavel(x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(238, 236, 228))
    # courthouse pediment and columns
    d.polygon([(x + 88, y + 8), (x + 138, y - 4), (x + 188, y + 8)], fill=NAVY)
    d.ellipse([x + 130, y + 2, x + 146, y + 14], fill=GOLD)
    for i in range(4):
        px = x + 96 + i * 26
        d.rectangle([px, y + 12, px + 8, y + 56], fill=WHITE, outline=INK)
    d.rectangle([x + 88, y + 56, x + 188, y + 62], fill=INK)
    d.rectangle([x + 84, y + 62, x + 192, y + 68], fill=INK)
    # gavel
    d.line([x + 214, y + 22, x + 250, y + 58], fill=(120, 80, 40), width=6)
    d.rectangle([x + 204, y + 12, x + 232, y + 30], fill=(120, 80, 40),
                outline=INK)
    d.rectangle([x + 200, y + 58, x + 252, y + 66], fill=(150, 140, 125))
    # scales of justice, small, left
    d.line([x + 40, y + 16, x + 40, y + 62], fill=INK, width=3)
    d.line([x + 22, y + 20, x + 58, y + 20], fill=INK, width=3)
    d.polygon([(x + 14, y + 34), (x + 30, y + 34), (x + 22, y + 22)], fill=GOLD,
              outline=INK)
    d.polygon([(x + 50, y + 34), (x + 66, y + 34), (x + 58, y + 22)], fill=GOLD,
              outline=INK)


def icon_jobs(x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(238, 236, 228))
    # descending bars
    base = y + 70
    for i, bh in enumerate((52, 42, 32, 20)):
        bx = x + 40 + i * 44
        d.rectangle([bx, base - bh, bx + 28, base], fill=NAVY)
    # red down arrow over the bars
    d.line([x + 48, y + 12, x + 120, y + 26, x + 190, y + 44], fill=RED, width=4)
    d.polygon([(x + 190, y + 44), (x + 172, y + 38), (x + 182, y + 58)],
              fill=RED)
    # briefcase
    d.rectangle([x + 206, y + 44, x + 252, y + 70], fill=(120, 80, 40),
                outline=INK)
    d.rectangle([x + 220, y + 36, x + 238, y + 44], fill=(120, 80, 40),
                outline=INK)


CW, CH, GAP = 304, 270, 20
CY1, CY2 = 436, 716
cards1 = [
    ("PAKISTAN", "REKO DIQ: EIGHT HOSTAGES KILLED",
     "Gunmen storm Barrick's copper-gold camp; all seven attackers are "
     "killed.",
     "AP · REUTERS — 5 DEC", icon_mine),
    ("THE GULF", "F-16 DOWN OFF HORMUZ",
     "Jet crashes on Friday, pilot rescued; Iran says it seized the U.S. "
     "rescue boat.",
     "CENTCOM · REUTERS — 5 DEC", icon_jet),
    ("YEMEN", "RIYADH INTERCEPTS HOUTHI MISSILE",
     "Saudi defences stop a missile aimed at the capital; coalition "
     "strikes back.",
     "REUTERS · ISW — 5 DEC", icon_missile),
]
cards2 = [
    ("DISASTER", "TUNNEL FIRE IN CHINA KILLS 26",
     "A truck catches fire in the Jikeng tunnel in Fujian late on Friday "
     "night.",
     "XINHUA — 5 DEC", icon_tunnel),
    ("WASHINGTON", "BOLTON GETS SIX MONTHS IN PRISON",
     "Ex-national security adviser sentenced for keeping classified "
     "records; fined $2.25 million.",
     "CNN · REUTERS — 4 DEC", icon_gavel),
    ("ECONOMY", "U.S. SHEDS 6,000 JOBS IN NOVEMBER",
     "Hiring stalls, but the jobless rate falls to 4%, the Labour "
     "Department says.",
     "U.S. LABOUR DEPT — 5 DEC", icon_jobs),
]
for i, (k, h, dk, s, ic) in enumerate(cards1):
    card(MX + i * (CW + GAP), CY1, CW, CH, k, h, dk, s, ic)
for i, (k, h, dk, s, ic) in enumerate(cards2):
    card(MX + i * (CW + GAP), CY2, CW, CH, k, h, dk, s, ic)

# ---------------------------------------------------------------- footer
d.line([MX, 994, W - MX, 994], fill=INK, width=2)
f_foot = font(SANS, 13)
t3 = ("ALSO: Trump names Waltz press secretary  ·  China fires water cannon at Philippine "
      "vessel  ·  UK spy chief: 600,000 Russian troops killed")
d.text(((W - d.textlength(t3, font=f_foot)) / 2, 1002), t3, font=f_foot, fill=GREY)

img.save("entry.png", optimize=True)
print("saved entry.png")
