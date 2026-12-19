"""Hat twins: distance from each hat to the nearest hat with an identical r-patch.
Uses ../hat.py (port of Kaplan's hatviz). numpy + scipy (KD tree) for speed.
usage: python3 twins.py LEVEL r1 r2 ...
"""
import sys, time, pickle, os, hashlib
import numpy as np
from scipy.spatial import cKDTree
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..'))
from hat import tiling, hat_outline, transPt

L = int(sys.argv[1]); radii = [float(x) for x in sys.argv[2:]]
cache = f'/tmp/hat_L{L}.pkl'
t0 = time.time()
if os.path.exists(cache):
    hs = pickle.load(open(cache, 'rb'))
else:
    hs = tiling(L); pickle.dump(hs, open(cache, 'wb'))
N = len(hs)
Tm = np.array([T for _, T in hs])                  # a b c d e f
flip = np.array([l == 'H1' for l, _ in hs])
out = np.array(hat_outline)
cx = (Tm[:, 0:1]*out[:, 0] + Tm[:, 1:2]*out[:, 1] + Tm[:, 2:3]).mean(1)
cy = (Tm[:, 3:4]*out[:, 0] + Tm[:, 4:5]*out[:, 1] + Tm[:, 5:6]).mean(1)
C = np.stack([cx, cy], 1)
A = Tm[:, [0, 1, 3, 4]].reshape(N, 2, 2)
sc = np.sqrt(np.abs(np.linalg.det(A)))             # all hats same size; normalise
A = A / sc[:, None, None]
Ainv = np.linalg.inv(A)
tree = cKDTree(C)
print(f'level {L}: {N} hats, {flip.sum()} flipped, built {time.time()-t0:.1f}s', flush=True)

# inscribed radius: boundary hats have few neighbours within 6
cnt = tree.query_ball_point(C, 6.0, return_length=True)
cen = C.mean(0); dist = np.linalg.norm(C - cen, axis=1)
bnd = cnt < 0.85*np.median(cnt)
Rin = dist[bnd].min() - 6.0
print(f'inscribed radius ~ {Rin:.1f} (hat centres spaced ~{np.sqrt(np.pi*Rin**2/(dist<Rin).sum()):.2f})', flush=True)
# absolute orientation code for translation-only twins
orient = [hashlib.md5(np.round(A[i], 3).tobytes()).hexdigest()[:8] for i in range(N)]

res = {}
for r in radii:
    t1 = time.time()
    valid = np.where(dist < Rin - r)[0]
    reff = r + 3.1e-6; ties = 0
    keys = {}
    for k, i in enumerate(valid):
        # centre distances are quantised, so many neighbours sit exactly on the circle;
        # nudge the radius off the grid and check nothing lies within 1e-8 of it
        j = np.array(tree.query_ball_point(C[i], reff + 1e-6))
        dj = np.linalg.norm(C[j] - C[i], axis=1)
        ties += int((np.abs(dj - reff) < 1e-8).sum())
        j = j[dj < reff]
        loc = (C[j] - C[i]) @ Ainv[i].T                  # neighbours in i's frame
        ori = np.einsum('ab,nbc->nac', Ainv[i], A[j]).reshape(-1, 4)
        M = np.round(np.hstack([loc, ori]) * 1000).astype(np.int64)
        M = M[np.lexsort(M.T[::-1])]
        keys[i] = hashlib.md5(M.tobytes()).hexdigest()
    groups = {}
    for i, kk in keys.items(): groups.setdefault(kk, []).append(i)
    def nearest(grouping):
        D = {}
        for g in grouping.values():
            g = np.array(g)
            if len(g) < 2:
                for i in g: D[i] = np.inf
                continue
            t = cKDTree(C[g]); d, _ = t.query(C[g], 2)
            for i, dd in zip(g, d[:, 1]): D[i] = dd
        return D
    Drot = nearest(groups)
    gtr = {}
    for i, kk in keys.items(): gtr.setdefault(kk + orient[i], []).append(i)
    Dtr = nearest(gtr)
    # certified centres: twin found within the valid disc, so no nearer twin was missed
    def cert(D):
        ok = [i for i in D if D[i] <= (Rin - r) - dist[i]]
        return np.array(ok)
    cr = cert(Drot); ct = cert(Dtr)
    dr = np.array([Drot[i] for i in cr]); dt = np.array([Dtr[i] for i in ct])
    worst = cr[np.argmax(dr)]
    # region within which every hat is certified (largest R with all certified)
    crs = set(cr.tolist()); unc = [i for i in Drot if i not in crs]
    Rcert = min(dist[unc]) if unc else Rin - r
    inner = dist[cr] < Rcert
    res[r] = dict(patches=len(groups), patches_tr=len(gtr), n=len(cr), Rcert=Rcert,
                  maxrot=dr[inner].max(), meanrot=dr[inner].mean(),
                  maxtr=dt[dist[ct] < Rcert].max() if len(ct) else np.nan,
                  meantr=dt[dist[ct] < Rcert].mean() if len(ct) else np.nan,
                  worst_flipped=bool(flip[cr[inner][np.argmax(dr[inner])]]),
                  flipped_share_top=float(flip[cr[inner][np.argsort(dr[inner])[-max(1, inner.sum()//100):]]].mean()))
    s = res[r]; s['ties'] = ties
    print('near-ties at the circle:', ties)
    print(f"r={r:5.1f} patches {s['patches']:6d} (tr {s['patches_tr']:6d})  certified {s['n']} within R {Rcert:.0f}  "
          f"rot: max {s['maxrot']:.2f} (/r {s['maxrot']/r:.2f}) mean {s['meanrot']:.2f}  "
          f"tr: max {s['maxtr']:.2f} mean {s['meantr']:.2f}  worst flipped {s['worst_flipped']} top1% flipped {s['flipped_share_top']:.2f}  {time.time()-t1:.0f}s", flush=True)
pickle.dump(res, open(f'res_L{L}_' + '_'.join(sys.argv[2:]) + '.pkl', 'wb'))
