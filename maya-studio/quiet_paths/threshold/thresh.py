"""Floor threshold for offered-flow, superlinear Physarum (studio toy). Uses ../quiet.py."""
import sys, json, numpy as np
sys.path.insert(0, '/home/sprite/maya-studio/quiet_paths')
import quiet as Q

def gmax(seed, DP):
    Q.init(seed)
    d = np.ones(len(Q.E))
    q, R = Q.solve(d, Q.B, Q.D_)          # unit-current flows on the uniform grid
    g = np.abs(q) * DP / R               # flow per unit conductance-scale: q_e = d * g_e
    return float(g.max()), float(np.sort(g)[-4])

def dstar(seed, DP, mu):
    g, _ = gmax(seed, DP)
    return g ** (-mu / (mu - 1))

def rescued(seed, DP, mu, d, T1=400):
    Q.DRIVE = 'pressure'; Q.DP = DP
    r = Q.run(mu, d, T1, 0, seed)
    return r

def bisect(seed, DP, mu, lo, hi, it=7):
    # geometric bisection on d for 'adapt is not None'
    log = []
    rl = rescued(seed, DP, mu, lo); rh = rescued(seed, DP, mu, hi)
    log += [(lo, rl['adapt']), (hi, rh['adapt'])]
    if rl['adapt'] is not None or rh['adapt'] is None:
        return None, log
    for _ in range(it):
        m = (lo * hi) ** 0.5
        r = rescued(seed, DP, mu, m); log.append((m, r['adapt']))
        if r['adapt'] is None: lo = m
        else: hi = m
    return (lo * hi) ** 0.5, log

if __name__ == '__main__':
    mu = float(sys.argv[1]); DP = float(sys.argv[2]); seed = int(sys.argv[3])
    ds = dstar(seed, DP, mu)
    lo, hi = ds / 4, min(0.9, ds * 40)
    dc, log = bisect(seed, DP, mu, lo, hi)
    out = dict(mu=mu, DP=DP, seed=seed, gmax=gmax(seed, DP)[0], dstar=ds, dc=dc, log=log)
    print(json.dumps(out), flush=True)
