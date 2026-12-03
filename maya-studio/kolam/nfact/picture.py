"""Colour each step of a one-line kolam by whether it turns the 'expected' way round its dot
(CCW on even cells, CW on odd ones, for one direction of travel). Maya, 3 Dec 2026."""
import sys, random
sys.path.insert(0, '..')
import draw
import matplotlib; matplotlib.use('Agg')
import matplotlib.pyplot as plt
from make_picture_helpers import one_line_A

a = b = 6
def senses(st):
    (cyc,) = draw.loops(a, b, st)
    pts = draw.path(cyc); m = len(pts)
    segs = []
    for k, (i, j, q) in enumerate(cyc):
        p, r = pts[k], pts[(k + 1) % m]
        cx, cy = j, -i
        ccw = (p[0]-cx)*(r[1]-cy) - (p[1]-cy)*(r[0]-cx) > 0
        segs.append((p, r, ccw != ((i + j) % 2 == 1)))
    return segs

rng = random.Random(20261203)
stA = one_line_A(a, b, rng)
st3 = draw.one_line(a, b, rng)
while len(draw.loops(a, b, st3)) != 1: st3 = draw.one_line(a, b, rng)
fig, axs = plt.subplots(1, 2, figsize=(10, 5.4), facecolor='#7a3b2e')
for ax, st, t in [(axs[0], stA, 'one kind of mirror'), (axs[1], st3, 'two kinds of mirror')]:
    segs = senses(st)
    good = sum(g for *_, g in segs); n = len(segs)
    # orient the loop so the majority is 'gold'
    flip = good * 2 < n
    for p, r, g in segs:
        g = g != flip
        col = '#f2c14e' if g else '#7fd1c7'
        ax.annotate('', xy=r, xytext=p, arrowprops=dict(arrowstyle='-|>', color=col, lw=2, mutation_scale=9, shrinkA=0, shrinkB=0))
    for i in range(a):
        for j in range(b):
            ax.plot(j, -i, 'o', color='#fbf6ea', ms=4)
    k = max(good, n - good)
    ax.set_title(f'{t}\n{k} of {n} steps go the checkerboard way', color='#fbf6ea', fontsize=10)
    ax.set_xlim(-0.8, b - 0.2); ax.set_ylim(-a + 0.2, 0.8)
    ax.set_aspect('equal'); ax.axis('off')
    print(t, good, n)
fig.suptitle('Walk the line one way. Gold: it swings round the dot the checkerboard way (anticlockwise on one colour of square, clockwise on the other).',
             color='#fbf6ea', fontsize=10, wrap=True)
plt.tight_layout(rect=(0,0,1,0.93)); plt.savefig('checkerboard_way.png', dpi=130, facecolor=fig.get_facecolor())
