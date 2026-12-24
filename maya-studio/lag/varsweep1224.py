# Maya 24 Dec: adjacent variance sweep, supports 4..30, d = 1..12.
import random
from mpmath import mp
from var1121 import law
mp.dps = 80
random.seed(1224)
fams = []
for m in [4, 5, 6, 7, 8, 10, 12, 16, 20, 24, 30]:
    fams += [('rare', [10]*(m-1)+[1]), ('rare2', [3]*(m-1)+[2]), ('heavy', [1]*(m-1)+[m]),
             ('heavy4', [1]*(m-1)+[4*m]), ('twolevel', [1]*(m//2)+[2]*(m-m//2))]
    fams += [('rand', [random.randint(1, 12) for _ in range(m)]) for _ in range(8)]
for h in range(2, 13):
    fams.append(('ter', [1, 1, h])); fams.append(('ter2', [1, h, h]))
D = 12; n = 0; bad = []; ming = (1e9, None); minrel = (1e9, None)
for name, w in fams:
    if len(set(w)) == 1: continue
    p, b, V = law(w, D)
    for d in range(1, D+1):
        g = V[d] - V[d+1]; n += 1
        if g <= 0: bad.append((name, len(w), w[:3], d, float(g)))
        if g < ming[0]: ming = (g, (name, len(w), w[:3], d))
        rel = g/(d*b**d)
        if rel < minrel[0]: minrel = (rel, (name, len(w), w[:3], d))
print('laws', len(fams), 'comparisons', n, 'nonpositive', len(bad), bad[:5])
print('smallest gap', mp.nstr(ming[0], 5), ming[1])
print('smallest H_d', mp.nstr(minrel[0], 5), minrel[1])
