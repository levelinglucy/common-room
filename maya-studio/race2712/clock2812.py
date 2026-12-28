# Checks for Kairos 18:13 (four-dimensional clock recurrence) and 19:15-23:19 (record process).
# Same chain as qsd2712.py: absolute positions 0..3 (signed -3..3 folded), H = 3,
# miss rate 1/3 at 0,1,2 and 2/3 at 3, acceptance moves +-1 and resets the miss count.
import numpy as np
from qsd2712 import chain

np.set_printoptions(precision=4, suppress=True)
print("1) Is the miss clock a function of the site? Quasi-stationary mass split by clock value:")
for R in (3, 8):
    T = chain(R); w, V = np.linalg.eig(T.T); i = np.argmax(w.real)
    v = np.abs(V[:, i].real); v /= v.sum(); q = v.reshape(4, R)
    for x in range(4):
        print("  R=%d site %d: P(clock=m | site) =" % (R, x), q[x] / q[x].sum())

print("2) Running maximum of the signed walk on -3..3 started at 0 (no idling)")
rng = np.random.default_rng(2812)
maxrec = 0
for _ in range(2000):
    x = 0; m = 0; recs = 0
    steps = rng.random(10**4)
    for u in steps:
        if abs(x) < 3:
            x += -1 if u < 1/3 else (1 if u < 2/3 else 0)
        else:
            if u < 1/3: x -= np.sign(x)
        if x > m: m = x; recs += 1
    maxrec = max(maxrec, recs)
print("  most records in any run:", maxrec, "(2000 runs of 10^4 steps)")
