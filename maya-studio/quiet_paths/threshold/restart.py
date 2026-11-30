"""Restart test: all edges at floor d, offered flow B->D. Does a route grow? Uses ../quiet.py."""
import sys, json, numpy as np
sys.path.insert(0, '/home/sprite/maya-studio/quiet_paths')
import quiet as Q
from thresh import dstar

def restart(seed, DP, mu, d, steps=3000):
    Q.init(seed); Q.DRIVE = 'pressure'; Q.DP = DP
    Dc = np.full(len(Q.E), d)
    for _ in range(steps):
        Dc, R = Q.step(Dc, Q.B, Q.D_, mu, d)
    return float((Dc * Q.LEN).sum() / (d * Q.LEN.sum())), float(Dc.max())

if __name__ == '__main__':
    mu = float(sys.argv[1]); DP = float(sys.argv[2]); seed = int(sys.argv[3])
    ds = dstar(seed, DP, mu)
    rows = []
    for k in np.arange(-1.0, 1.01, 0.125):   # d from d*/10 to 10 d*
        d = ds * 10 ** k
        if d >= 0.95: continue
        gain, mx = restart(seed, DP, mu, d)
        rows.append((round(float(k), 3), d, gain, mx))
    print(json.dumps(dict(mu=mu, DP=DP, seed=seed, dstar=ds, rows=rows)), flush=True)
