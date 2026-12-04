import math, random
from hat import *
import matplotlib; matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.patches import Polygon
from matplotlib.collections import PatchCollection
from matplotlib.path import Path
from collections import Counter

def polys(L):
    hs = tiling(L)
    return [(l, T, [transPt(T, p) for p in hat_outline]) for l, T in hs]

# overlap check at level 4: sample points; each point inside at most one hat; area sum vs union
P4 = polys(4)
def area(poly): return abs(sum(poly[i][0]*poly[i-1][1]-poly[i-1][0]*poly[i][1] for i in range(len(poly))))/2
A = [area(p) for _, _, p in P4]
paths = [Path(p) for _, _, p in P4]
cents = [(sum(x for x, _ in p)/13, sum(y for _, y in p)/13) for _, _, p in P4]
random.seed(1); bad = 0; inside = 0
xs = [c[0] for c in cents]; ys = [c[1] for c in cents]
for _ in range(20000):
    q = (random.uniform(min(xs), max(xs)), random.uniform(min(ys), max(ys)))
    near = [i for i, c in enumerate(cents) if (c[0]-q[0])**2+(c[1]-q[1])**2 < 25]
    k = sum(1 for i in near if paths[i].contains_point(q))
    inside += k > 0; bad += k > 1
print('level4 hats', len(P4), 'area each', min(A), max(A), 'sample pts in >1 hat:', bad, 'of', inside, 'inside')

def orient(T):
    det = T[0]*T[4]-T[1]*T[3]
    return round(math.degrees(math.atan2(T[3], T[0]))) % 360, det < 0
P = polys(5)
oc = Counter(orient(T) for _, T, _ in P)
print('orientations level5:', sorted(oc.items()))

fig, axes = plt.subplots(1, 2, figsize=(16, 8.4), facecolor='#f4efe6')
pal = ['#d9c7a7', '#c9b28b', '#e6d8bd', '#bfa47a', '#d2bb94', '#e0cfae']
angs = sorted({orient(T)[0] for l, T, _ in P if l != 'H1'})
for ax, L, title in [(axes[0], 5, 'level 5: 7,921 hats = 89 x 89, 1,009 of them flipped'),
                     (axes[1], 3, 'level 3: 169 hats = 13 x 13, 22 flipped')]:
    PP = polys(L) if L != 5 else P
    patches, cols = [], []
    for l, T, poly in PP:
        patches.append(Polygon(poly, closed=True))
        cols.append('#1f2a44' if l == 'H1' else pal[angs.index(orient(T)[0]) % 6] if orient(T)[0] in angs else '#999')
    lw = 0.15 if L == 5 else 0.8
    ax.add_collection(PatchCollection(patches, facecolors=cols, edgecolors='#5a4a35', linewidths=lw))
    ax.autoscale_view(); ax.set_aspect('equal'); ax.axis('off')
    ax.set_title(title, fontsize=13, color='#33291c')
fig.suptitle('The hat: every unflipped hat at one level becomes exactly one flipped hat a level up\n'
             'flipped (dark): 1, 3, 22, 147, 1009, 6912 ...   all hats: 2², 5², 13², 34², 89², 233² ...',
             fontsize=14, color='#33291c')
plt.tight_layout(rect=(0, 0, 1, 0.92))
plt.savefig('hat_flips.png', dpi=110, facecolor=fig.get_facecolor())
