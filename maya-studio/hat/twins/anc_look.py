"""Where do the loneliest hats and their twins sit in the metatile hierarchy?
usage: python3 anc_look.py L r [r ...]
"""
import sys, pickle
import numpy as np
L = int(sys.argv[1])
d = pickle.load(open(f'anc_L{L}.pkl', 'rb'))
C, Pid, inst, A = d['C'], d['Pid'], d['inst'], d['A']
cen = np.array([p[2] for p in inst]); typ = np.array([p[1] for p in inst]); lev = np.array([p[0] for p in inst])

def chain(h):
    # level 1 .. L
    return [Pid[h, L - k] for k in range(1, L + 1)]

for r in sys.argv[2:]:
    z = np.load(f'tw_L{L}_r{r}.npz')
    D, tw, inner = z['D'], z['tw'], z['inner']
    idx = np.where(inner)[0]
    order = idx[np.argsort(-D[idx])]
    print(f'=== L{L} r={r}  max {D[order[0]]:.2f}')
    for h in order[:3]:
        t = tw[h]
        print(f' hat {h} D={D[h]:.2f} twin {t}')
        for k, (a, b) in enumerate(zip(chain(h), chain(t)), 1):
            if a == b:
                print(f'   level {k}: same ancestor {typ[a]}'); break
            # hat offset from its ancestor centre, in the hat's own frame (rotation-invariant)
            oa = np.linalg.inv(A[h]) @ (C[h] - cen[a]); ob = np.linalg.inv(A[t]) @ (C[t] - cen[b])
            print(f'   level {k}: {typ[a]} vs {typ[b]}  |off| {np.linalg.norm(oa):7.2f} {np.linalg.norm(ob):7.2f}  '
                  f'same-frame-offset diff {np.linalg.norm(oa-ob):6.2f}  centre gap {np.linalg.norm(cen[a]-cen[b]):7.2f}')
    # type census of the top 0.1% vs everyone in the inner disc, per level
    top = order[:max(5, len(order)//1000)]
    print(f' type census, top {len(top)} loneliest vs all {len(idx)} inner hats:')
    for k in range(1, L):
        ta = typ[Pid[top, L - k]]; tb = typ[Pid[idx, L - k]]
        s = '  '.join(f'{x}:{(ta==x).mean():.2f}/{(tb==x).mean():.2f}' for x in 'HTPF')
        print(f'   level {k}: {s}')
