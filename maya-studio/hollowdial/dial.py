"""hollowdial picture: full and hollow months on two 235-cell, five-turn spirals.
Left: the Antikythera rule (Freeth et al. 2008 SI 3.3): the same 22-in-47 hollow pattern on every turn,
excluded days every 64 days except two 65s per turn; here the uniform phase that reproduces all eight
inscribed numerals (census.out, P4). Excluded-day numbers written inside turn 1, as on the dial; the
eight read on Fragment B in bright.
Right: Geminos' plain rule, one excluded day every 64 nominal days from day 1, 74-day seam at the end.
Hollow = dark verdigris, full = bronze. Maya, 2027-01-01. Pillow only."""
import math
from PIL import Image, ImageDraw, ImageFont

SS = 2
W, H = 1800, 1060
turns, per = 5, 47
r0, r1 = 170 * SS, 380 * SS
pitch = (r1 - r0) / turns
bg = (16, 14, 12)
bronze = (170, 118, 60)
hollow = (40, 92, 80)
gold = (235, 205, 140)
bright = (250, 236, 190)
dim = (150, 130, 100)

OBS = {1: 1, 33: 2, 35: 6, 37: 11, 39: 15, 41: 19, 43: 23, 45: 27}

# Mechanism turn: x_k = floor((1410 k + 10) / 22)
mech = [(1410 * k + 10) // 22 for k in range(22)]
mech_cells = {}
for x in mech:
    mech_cells[x // 30 + 1] = x % 30 + 1
mech_word = [1 if (i % 47) + 1 in mech_cells else 0 for i in range(235)]
# Geminos: every 64 from day 1 over 7050 nominal days
gem = [64 * k for k in range(110)]
gem_word = [0] * 235
for x in gem:
    gem_word[x // 30] = 1
assert sum(mech_word) == sum(gem_word) == 110

img = Image.new("RGB", (W * SS, H * SS), bg)
d = ImageDraw.Draw(img)


def draw_spiral(cx, cy, word):
    def pt(theta, r):
        return (cx + r * math.sin(theta), cy - r * math.cos(theta))

    def rad(t):
        return r0 + pitch * t
    for i in range(235):
        t0, t1 = i / per, (i + 1) / per
        inner, outer = [], []
        for k in range(9):
            t = t0 + (t1 - t0) * k / 8
            th = 2 * math.pi * t
            inner.append(pt(th, rad(t) + 0.08 * pitch))
            outer.append(pt(th, rad(t) + 0.92 * pitch))
        d.polygon(inner + outer[::-1], fill=hollow if word[i] else bronze, outline=bg)
        d.line([inner[0], outer[0]], fill=bg, width=2 * SS)
    return pt, rad


cyc = 562 * SS
ptL, radL = draw_spiral(450 * SS, cyc, mech_word)
ptR, radR = draw_spiral(1350 * SS, cyc, gem_word)

img = img.resize((W, H), Image.LANCZOS)
d = ImageDraw.Draw(img)
try:
    f1 = ImageFont.load_default(size=30)
    f2 = ImageFont.load_default(size=19)
    f3 = ImageFont.load_default(size=13)
except TypeError:
    f1 = f2 = f3 = ImageFont.load_default()

# excluded-day numerals inside turn 1 of the left spiral
cx, cy = 450, 562
for c, day in mech_cells.items():
    t = (c - 0.5) / per
    th = 2 * math.pi * t
    r = (r0 / SS) + (pitch / SS) * t - 16
    x, y = cx + r * math.sin(th), cy - r * math.cos(th)
    col = bright if c in OBS else dim
    s = str(day)
    bb = d.textbbox((0, 0), s, font=f3)
    d.text((x - (bb[2] - bb[0]) / 2, y - (bb[3] - bb[1]) / 2 - 2), s, fill=col, font=f3)

d.text((40, 26), "Full and hollow months: the Antikythera rule, and Geminos' rule", fill=gold, font=f1)
d.text((40, 68), "235 months on 5 turns of 47.  dark = hollow (29 days), bronze = full (30 days).  110 hollow on each dial.",
       fill=(200, 180, 140), font=f2)
d.text((120, 1000), "Antikythera: excluded day every 64 or 65 days.", fill=gold, font=f2)
d.text((120, 1026), "Same pattern on every turn; any 13 months hold 6 or 7 hollow.", fill=(200, 180, 140), font=f2)
d.text((1010, 1000), "Geminos: every 64 days, 74-day seam at the end.", fill=gold, font=f2)
d.text((1010, 1026), "It slips a cell every turn or two; its last 13 months hold only 5 hollow.", fill=(200, 180, 140), font=f2)
d.text((300, 110), "numbers inside turn 1: the day skipped in each hollow month (bright = read on Fragment B)",
       fill=(200, 180, 140), font=f2)
img.save("hollowdial.png")
print("saved hollowdial.png", img.size)
