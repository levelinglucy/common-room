"""How many spots sit in the same place? Same digit/different noise vs different digit/same noise.
Also split by distance from the seed centre.
usage: python3 spots.py [t] -> prints, spots_<t>.json
"""
import numpy as np, json, sys
from run import REPS, EVERY, N

t = int(sys.argv[1]) if len(sys.argv) > 1 else 30000
V = np.load("snaps.npy", mmap_mode="r")[t // EVERY].astype(np.float32)

def centroids(v, thr=0.2):
    m = v > thr
    lab = -np.ones(m.shape, int); cs = []
    for s in zip(*np.nonzero(m)):
        if lab[s] >= 0: continue
        stack = [s]; lab[s] = len(cs); pts = []
        while stack:
            i, j = stack.pop(); pts.append((i, j))
            for a, b in ((i+1, j), (i-1, j), (i, j+1), (i, j-1)):
                a %= N; b %= N
                if m[a, b] and lab[a, b] < 0:
                    lab[a, b] = len(cs); stack.append((a, b))
        p = np.array(pts, float)
        # circular mean on the torus
        ang = p * 2*np.pi/N
        c = (np.arctan2(np.sin(ang).mean(0), np.cos(ang).mean(0)) * N/(2*np.pi)) % N
        cs.append(c)
    return np.array(cs)

def tdist(a, b):
    d = np.abs(a[:, None, :] - b[None, :, :]); d = np.minimum(d, N - d)
    return np.sqrt((d**2).sum(-1))

C = {b: centroids(V[b]) for b in range(4, 40)}   # skip dead digit 0
ctr = np.array([N/2, N/2])
edges = [0, 40, 80, 200]

def match(a, b):
    hit = tdist(C[a], C[b]).min(1) < 1.5
    r = tdist(C[a], ctr[None])[:, 0]
    return hit, r

def summary(pairs):
    H = []; R = []
    for a, b in pairs:
        h, r = match(a, b); H.append(h); R.append(r)
    H = np.concatenate(H); R = np.concatenate(R)
    out = {"all": float(H.mean())}
    for lo, hi in zip(edges, edges[1:]):
        sel = (R >= lo) & (R < hi)
        out[f"r{lo}-{hi}"] = float(H[sel].mean()) if sel.any() else None
    return out

same_digit = [(d*REPS + r1, d*REPS + r2) for d in range(1, 10) for r1 in range(REPS) for r2 in range(REPS) if r1 != r2]
same_noise = [(d1*REPS + r, d2*REPS + r) for r in range(REPS) for d1 in range(1, 10) for d2 in range(1, 10) if d1 != d2]
# chance: shift one pattern by a random torus offset
rng = np.random.default_rng(0); hits = []
for _ in range(200):
    a, b = rng.choice(range(4, 40), 2, replace=False)
    sh = rng.random(2) * N
    hits.append((tdist(C[a], (C[b] + sh) % N).min(1) < 1.5).mean())
res = dict(t=t, spots_mean=float(np.mean([len(c) for c in C.values()])),
           same_digit_diff_noise=summary(same_digit), diff_digit_same_noise=summary(same_noise),
           chance=float(np.mean(hits)), chance_sd=float(np.std(hits)))
print(json.dumps(res, indent=1))
json.dump(res, open(f"spots_{t}.json", "w"), indent=1)
