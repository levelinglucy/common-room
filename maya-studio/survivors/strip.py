"""Film strips of V for a few seeds (64x64, noise draw 0) -> strip.png"""
import numpy as np, sys
import matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt
sys.path.insert(0, '../hidden_seed'); import run as H
from census import NU, NV, r0, c0, lap, N
def bm(rows): return sum(1 << (3*i+j) for i, r in enumerate(rows) for j, c in enumerate(r) if c == '#')
SEEDS = [('0 (dies)', H.DIGITS[0]), ('8 (lives)', H.DIGITS[8]),
         ('3x3 block (dies)', ['###','###','###','...','...']), ('3x4 block (lives)', ['###','###','###','###','...']),
         ('X (dies)', ['#.#','.#.','#.#','...','...'])]
TS = [0, 25, 50, 75, 100, 125, 150, 200, 400]
fig, ax = plt.subplots(len(SEEDS), len(TS), figsize=(len(TS)*1.3, len(SEEDS)*1.4))
for s, (name, rows) in enumerate(SEEDS):
    m = bm(rows); U = np.ones((N, N), np.float32); V = np.zeros((N, N), np.float32)
    for p in range(15):
        if m >> p & 1:
            i, j = divmod(p, 3); U[r0+4*i:r0+4*i+4, c0+4*j:c0+4*j+4] = .5; V[r0+4*i:r0+4*i+4, c0+4*j:c0+4*j+4] = .25
    U *= NU; V *= NV
    for t in range(TS[-1]+1):
        if t in TS:
            a = ax[s, TS.index(t)]; a.imshow(V[12:52, 12:52], cmap='magma', vmin=0, vmax=0.5); a.set_xticks([]); a.set_yticks([])
            if s == 0: a.set_title(f't={t}', fontsize=8)
            if t == 0: a.set_ylabel(name, fontsize=7)
        uvv = U*V*V; U += H.Du*lap(U) - uvv + H.F*(1-U); V += H.Dv*lap(V) + uvv - (H.F+H.k)*V
plt.tight_layout(); plt.savefig('strip.png', dpi=110)
