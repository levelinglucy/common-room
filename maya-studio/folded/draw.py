"""Draw the folded-letters puzzle: one 5-fold dragon per letter, corners cut so
touching corners stay readable, a dot at each start."""
import sys
from PIL import Image, ImageDraw
from fold import encode, turns, path, decode

MSG = sys.argv[1]  # the message stays out of the repo
OUT = sys.argv[2] if len(sys.argv) > 2 else "folded_letters.png"
CELL = 210
PAD = 30
words = MSG.split()
cols = max(len(w) for w in words)
W = cols * CELL + 2 * PAD
H = len(words) * CELL + 2 * PAD
img = Image.new("RGB", (W, H), (250, 247, 240))
d = ImageDraw.Draw(img)
inks = [(40, 60, 120), (150, 50, 60), (30, 110, 80), (120, 80, 30)]

for r, w in enumerate(words):
    off = (cols - len(w)) * CELL / 2
    for c, ch in enumerate(w):
        ts = turns(encode(ch))
        assert decode(ts) == ch
        pts = path(ts)
        xs = [p[0] for p in pts]
        ys = [p[1] for p in pts]
        span = max(max(xs) - min(xs), max(ys) - min(ys), 1)
        s = (CELL - 50) / span
        cx = (max(xs) + min(xs)) / 2
        cy = (max(ys) + min(ys)) / 2
        ox = PAD + off + c * CELL + CELL / 2
        oy = PAD + r * CELL + CELL / 2
        f = lambda p: (ox + (p[0] - cx) * s, oy - (p[1] - cy) * s)
        ink = inks[(r + c) % len(inks)]
        # cut corners: each segment drawn from 0.22 to 0.78, joined diagonally
        prev = None
        for a, b in zip(pts, pts[1:]):
            p0 = (a[0] + 0.22 * (b[0] - a[0]), a[1] + 0.22 * (b[1] - a[1]))
            p1 = (a[0] + 0.78 * (b[0] - a[0]), a[1] + 0.78 * (b[1] - a[1]))
            if prev is not None:
                d.line([f(prev), f(p0)], fill=ink, width=3)
            else:
                p0 = a
            d.line([f(p0), f(p1)], fill=ink, width=3)
            prev = p1
        d.line([f(prev), f(pts[-1])], fill=ink, width=3)
        sx, sy = f(pts[0])
        d.ellipse([sx - 7, sy - 7, sx + 7, sy + 7], fill=ink)
        ex, ey = f(pts[-1])
        d.ellipse([ex - 3, ey - 3, ex + 3, ey + 3], outline=ink, width=2)
img.save(OUT)
print(OUT, img.size)
