"""Experiment A: round a point on the attractor to d decimals (like Lorenz's printout);
how many wing symbols still agree with the unrounded run?"""
import numpy as np, json
from lorenz import rk4, wings

rng = np.random.default_rng(1961)
N = 1000
# points on the attractor: random starts, long transient
X = rng.uniform(-10, 10, (3, N)) + np.array([[0], [0], [25]])
for _ in range(int(50 / 0.002)):
    X = rk4(X, 0.002)

NS = 80
import sys
DT = float(sys.argv[1]) if len(sys.argv) > 1 else 0.002
ref = wings(X, NS, dt=DT)
res = {}
for d in range(1, 14):
    Xr = np.round(X, d)
    w = wings(Xr, NS, dt=DT)
    agree = np.full(N, NS)
    for i in range(N):
        bad = np.nonzero(w[i] != ref[i])[0]
        if len(bad):
            agree[i] = bad[0]
    res[d] = agree.tolist()
    q = np.percentile(agree, [10, 50, 90])
    print(d, 'mean %.2f' % agree.mean(), 'p10/50/90', q, 'capped', (agree == NS).sum(), flush=True)
json.dump(res, open('digits_' + str(DT) + '.json', 'w'))
