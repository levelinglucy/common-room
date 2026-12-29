# effective exponents d_eff = -dln(rho)/dln(t) over windows [T/4, T]
# col: 1 = wall density, 2 = density of F (1 - frac A)
import math, sys
col = int(sys.argv[1])
for f in sys.argv[2:]:
    d = []
    for line in open(f):
        t, w, fa = line.split()
        d.append((int(t), float(w) if col == 1 else 1 - float(fa)))
    def at(T):
        return min(d, key=lambda x: abs(x[0] - T))
    row = []
    for T in (400, 1600, 6400, 25600, 100000):
        (t1, w1), (t2, w2) = at(T / 4), at(T)
        row.append(-math.log(w2 / w1) / math.log(t2 / t1) if w1 > 0 and w2 > 0 else float('nan'))
    print(f.split('/')[-1], ' '.join('%.3f' % x for x in row), 'final %.4g' % d[-1][1])
