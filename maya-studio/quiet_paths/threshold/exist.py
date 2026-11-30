import sys, json, heapq, numpy as np
sys.path.insert(0, '/home/sprite/maya-studio/quiet_paths')
import quiet as Q
def sp(s, t):
    adj = {}
    for (i, j), l in zip(Q.E, Q.LEN):
        adj.setdefault(i, []).append((j, l)); adj.setdefault(j, []).append((i, l))
    dist = {s: 0.0}; h = [(0.0, s)]
    while h:
        d, u = heapq.heappop(h)
        if u == t: return d
        if d > dist[u]: continue
        for v, l in adj[u]:
            if d + l < dist.get(v, 1e9): dist[v] = d + l; heapq.heappush(h, (d + l, v))
def alive(seed, DP, mu, steps=3000):
    Q.init(seed); Q.DRIVE = 'pressure'; Q.DP = DP
    Dc = np.ones(len(Q.E))
    for _ in range(steps): Dc, _ = Q.step(Dc, Q.B, Q.D_, mu, 1e-12)
    return float((Dc * Q.LEN).sum()) > 1.0
mu = float(sys.argv[1]); seed = int(sys.argv[2])
hm = (mu - 1) ** ((mu - 1) / mu) / mu
Q.init(seed); Lp = sp(Q.B, Q.D_); Lac = sp(Q.A, Q.C)
lo, hi = 5.0, 80.0
assert not alive(seed, lo, mu) and alive(seed, hi, mu)
for _ in range(12):
    m = (lo + hi) / 2
    if alive(seed, m, mu): hi = m
    else: lo = m
print(json.dumps(dict(mu=mu, seed=seed, Lp=Lp, Lac=Lac, pred=Lp / hm, pred_ac=Lac / hm, obs=(lo + hi) / 2)), flush=True)
