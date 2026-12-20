"""Mean time between z-maxima, and block entropy of the wing sequence, from one long run."""
import numpy as np
from collections import Counter
from lorenz import rk4, B

dt = 0.002
X = np.array([[1.0], [1.0], [1.0]])
for _ in range(int(50 / dt)):
    X = rk4(X, dt)
# many parallel trajectories for speed
rng = np.random.default_rng(7)
X = X + rng.normal(0, 1e-3, (3, 200))
for _ in range(int(50 / dt)):
    X = rk4(X, dt)
T = 2000.0
syms = [[] for _ in range(200)]
times = [[] for _ in range(200)]
dzp = X[0] * X[1] - B * X[2]
t = 0.0
for _ in range(int(T / dt)):
    X = rk4(X, dt); t += dt
    dz = X[0] * X[1] - B * X[2]
    for i in np.nonzero((dzp > 0) & (dz <= 0))[0]:
        syms[i].append(int(X[0, i] > 0)); times[i].append(t)
    dzp = dz
laps = np.concatenate([np.diff(tt) for tt in times])
print('symbols', sum(map(len, syms)), 'mean lap %.4f' % laps.mean(), 'sd %.4f' % laps.std())
for k in (1, 2, 4, 8, 12, 16):
    c = Counter()
    for s in syms:
        st = ''.join(map(str, s))
        for j in range(len(st) - k + 1):
            c[st[j:j + k]] += 1
    n = sum(c.values()); p = np.array(list(c.values())) / n
    H = -(p * np.log2(p)).sum()
    print(k, 'words seen', len(c), 'of', 2 ** k, 'H/k %.4f bits' % (H / k))
# run lengths
runs = Counter()
for s in syms:
    st = ''.join(map(str, s)); r = 1
    for a, b in zip(st, st[1:]):
        if a == b: r += 1
        else: runs[r] += 1; r = 1
print('run lengths', sorted(runs.items())[:20])
