"""Hat twins with ancestry, parallel. Same patch definition as twins.py (rotation twins only).
usage: python3 twins_anc.py LEVEL r1 r2 ...   -> anc_L{L}.pkl (once) and tw_L{L}_r{r}.npz per radius
"""
import sys, os, time, pickle, hashlib
import numpy as np
from multiprocessing import Pool
from scipy.spatial import cKDTree
sys.setrecursionlimit(10000)
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from hat_anc import build
from hat import hat_outline

L = int(sys.argv[1]); radii = [float(x) for x in sys.argv[2:]]
t0 = time.time()
hats, P, inst = build(L)
N = len(hats)
Tm = np.array([T for _, T in hats]); flip = np.array([l == 'H1' for l, _ in hats])
out = np.array(hat_outline)
cx = (Tm[:, 0:1]*out[:, 0] + Tm[:, 1:2]*out[:, 1] + Tm[:, 2:3]).mean(1)
cy = (Tm[:, 3:4]*out[:, 0] + Tm[:, 4:5]*out[:, 1] + Tm[:, 5:6]).mean(1)
C = np.stack([cx, cy], 1)
A = Tm[:, [0, 1, 3, 4]].reshape(N, 2, 2)
A = A / np.sqrt(np.abs(np.linalg.det(A)))[:, None, None]
Ainv = np.linalg.inv(A)
tree = cKDTree(C)
Pid = np.array(P, dtype=np.int64)          # N x L, column 0 = level L ... column L-1 = level 1
anc_file = f'anc_L{L}.pkl'
if not os.path.exists(anc_file):
    pickle.dump(dict(C=C, flip=flip, A=A, Pid=Pid, inst=inst), open(anc_file, 'wb'))
del hats, P, Tm
cnt = tree.query_ball_point(C, 6.0, return_length=True)
cen = C.mean(0); dist = np.linalg.norm(C - cen, axis=1)
bnd = cnt < 0.85*np.median(cnt)
Rin = dist[bnd].min() - 6.0
print(f'level {L}: {N} hats, Rin {Rin:.1f}, built {time.time()-t0:.0f}s', flush=True)

def keys_for(args):
    idx, r = args
    reff = r + 3.1e-6; ties = 0; ks = []
    for i in idx:
        j = np.array(tree.query_ball_point(C[i], reff + 1e-6))
        dj = np.linalg.norm(C[j] - C[i], axis=1)
        ties += int((np.abs(dj - reff) < 1e-8).sum())
        j = j[dj < reff]
        loc = (C[j] - C[i]) @ Ainv[i].T
        ori = np.einsum('ab,nbc->nac', Ainv[i], A[j]).reshape(-1, 4)
        M = np.round(np.hstack([loc, ori]) * 1000).astype(np.int64)
        M = M[np.lexsort(M.T[::-1])]
        ks.append(hashlib.md5(M.tobytes()).digest())
    return ks, ties

if __name__ == '__main__':
    with Pool(8) as pool:
        for r in radii:
            t1 = time.time()
            valid = np.where(dist < Rin - r)[0]
            chunks = np.array_split(valid, 64)
            res = pool.map(keys_for, [(c, r) for c in chunks])
            keys = [k for ks, _ in res for k in ks]; ties = sum(t for _, t in res)
            groups = {}
            for i, k in zip(valid, keys): groups.setdefault(k, []).append(i)
            D = np.full(N, np.nan); tw = np.full(N, -1)
            for g in groups.values():
                g = np.array(g)
                if len(g) < 2: D[g] = np.inf; continue
                d, ii = cKDTree(C[g]).query(C[g], 2)
                D[g] = d[:, 1]; tw[g] = g[ii[:, 1]]
            ok = np.isfinite(D) & (D <= (Rin - r) - dist)
            unc = valid[~ok[valid]]
            Rcert = dist[unc].min() if len(unc) else Rin - r
            inner = ok & (dist < Rcert)
            w = np.where(inner)[0][np.argmax(D[inner])]
            np.savez(f'tw_L{L}_r{r:g}.npz', D=D, tw=tw, inner=inner, Rcert=Rcert, Rin=Rin, patches=len(groups), ties=ties)
            print(f'r={r:g} patches {len(groups)} ties {ties} Rcert {Rcert:.0f} max {D[w]:.2f} (/r {D[w]/r:.2f}) '
                  f'mean {D[inner].mean():.2f} worst {w} twin {tw[w]} flipped {flip[w]}  {time.time()-t1:.0f}s', flush=True)
