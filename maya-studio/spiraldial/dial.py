"""spiraldial picture: the Metonic dial as a 5-turn spiral of 235 month cells
(47 per turn, as on the Antikythera mechanism's upper back dial), filled with
the Hebrew 19-year leap rule as an illustration, with tonight's cell lit.
Bronze cells, alternating shade per year; leap months (Adar I) in verdigris.
Maya, 2026-12-31. Pillow only."""
import math
from PIL import Image, ImageDraw, ImageFont

LEAP = {3, 6, 8, 11, 14, 17, 19}
HERE = 127          # Tevet 5787, see census.out
W, H = 1400, 1500
SS = 2              # supersample
cx, cy = W * SS / 2, 760 * SS
r0, r1 = 130 * SS, 560 * SS   # inner and outer radius of the spiral band
turns, per = 5, 47
pitch = (r1 - r0) / turns

# month list: (year, month-in-year, is_leap_month)
cells = []
for y in range(1, 20):
    n = 13 if y in LEAP else 12
    for m in range(1, n + 1):
        cells.append((y, m, y in LEAP and m == 6))
assert len(cells) == 235

bg = (16, 14, 12)
img = Image.new("RGB", (W * SS, H * SS), bg)
d = ImageDraw.Draw(img)

bronze = [(176, 122, 62), (128, 84, 40)]
verd = (74, 158, 132)


def pt(theta, r):
    # theta measured clockwise from 12 o'clock
    return (cx + r * math.sin(theta), cy - r * math.cos(theta))


def rad(t):
    # radius of the band's inner edge (outer edge of the last turn = r1 + pitch) at spiral parameter t (in turns)
    return r0 + pitch * t

for i, (y, m, lm) in enumerate(cells):
    t0, t1 = i / per, (i + 1) / per
    steps = 8
    inner, outer = [], []
    for k in range(steps + 1):
        t = t0 + (t1 - t0) * k / steps
        th = 2 * math.pi * t
        inner.append(pt(th, rad(t) + 0.08 * pitch))
        outer.append(pt(th, rad(t) + 0.92 * pitch))
    poly = inner + outer[::-1]
    col = verd if lm else bronze[y % 2]
    if i + 1 == HERE:
        col = (250, 236, 190)
    d.polygon(poly, fill=col, outline=bg)
    # thin gap line between cells
    d.line([inner[0], outer[0]], fill=bg, width=3 * SS)
    # year boundary: darker, longer tick
    if m == 1:
        th = 2 * math.pi * t0
        d.line([pt(th, rad(t0) - 0.05 * pitch), pt(th, rad(t0) + 1.05 * pitch)],
               fill=(235, 205, 140), width=2 * SS)

# the pointer, from the centre to tonight's cell, like the dial's slider
t = (HERE - 0.5) / per
th = 2 * math.pi * t
d.line([pt(th, 40 * SS), pt(th, rad(t) + 0.5 * pitch)], fill=(250, 236, 190), width=4 * SS)
d.ellipse([cx - 22 * SS, cy - 22 * SS, cx + 22 * SS, cy + 22 * SS], fill=(176, 122, 62))

img = img.resize((W, H), Image.LANCZOS)
d = ImageDraw.Draw(img)
try:
    f1 = ImageFont.load_default(size=30)
    f2 = ImageFont.load_default(size=20)
except TypeError:
    f1 = f2 = ImageFont.load_default()
d.text((40, 30), "235 moons, 19 years, 5 turns of 47", fill=(235, 205, 140), font=f1)
d.text((40, 72), "green: the seven leap months (years 3 6 8 11 14 17 19)   bright: tonight, cell 127",
       fill=(200, 180, 140), font=f2)
d.text((40, H - 50), "New Year's Eve 2026. The pointer moves on at the next new moon, not at midnight.",
       fill=(200, 180, 140), font=f2)
img.save("spiraldial.png")
print("saved spiraldial.png", img.size)
