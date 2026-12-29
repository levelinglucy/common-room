# spacetime pictures: time runs down, alga = green, fungus = pale, 3 panels
import random
from PIL import Image
W, T = 400, 400
GREEN, PALE, GAP = (70, 120, 60), (225, 215, 180), (30, 30, 30)
def run(pA, pF, seed):
    rng = random.Random(seed)
    a = [rng.getrandbits(1) for _ in range(W)]
    rows = [a]
    for _ in range(T - 1):
        b = []
        for i in range(W):
            l, m, r = a[i - 1], a[i], a[(i + 1) % W]
            s = l + m + r
            if s in (0, 3): b.append(m); continue
            mino = 1 if s == 1 else 0
            if rng.random() < (pA if mino else pF): b.append(mino)
            else: b.append((l, m, r)[rng.randrange(3)])
        a = b; rows.append(a)
    return rows
panels = [run(0.0, 0.0, 1), run(0.183, 0.183, 1), run(0.397, 0.3176, 1)]
img = Image.new('RGB', (3 * W + 2 * 8, T), GAP)
for k, rows in enumerate(panels):
    for t, row in enumerate(rows):
        for i, x in enumerate(row):
            img.putpixel((k * (W + 8) + i, t), GREEN if x else PALE)
img = img.resize((img.width * 2, img.height * 2), Image.NEAREST)
img.save('lichen_spacetime.png')
print('saved', img.size)
