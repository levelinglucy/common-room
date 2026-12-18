import numpy as np
f0 = np.load('fate_rep0.npy'); ids = np.arange(1, 1 << 15); alive = f0[ids, 1] > 0.2
def feats(m):
    P = np.array([(i, j) for i in range(5) for j in range(3) if m >> (3*i+j) & 1], float)
    # in grid cells: centre of each 4x4 block; use pixel cloud for exact moments
    c = P.mean(0); Q = P - c
    C = (Q.T @ Q)/len(P) + np.eye(2)/12   # block extent correction (unit squares)
    ev = np.linalg.eigvalsh(C)
    # hole: enclosed empty cell (4-connectivity flood from outside)
    g = np.zeros((7, 5), bool)
    for i, j in P.astype(int): g[i+1, j+1] = True
    seen = np.zeros_like(g); st = [(0, 0)]
    while st:
        a, b = st.pop()
        if 0 <= a < 7 and 0 <= b < 5 and not seen[a, b] and not g[a, b]:
            seen[a, b] = True; st += [(a+1, b), (a-1, b), (a, b+1), (a, b-1)]
    hole = (~g & ~seen).any()
    return len(P), ev[1]/ev[0], hole
F = np.array([feats(m) for m in ids])
n, an, hole = F[:, 0], F[:, 1], F[:, 2].astype(bool)
np.save('feats.npy', F)
big = n >= 5
print('n>=5: dead', (~alive[big]).sum(), 'of', big.sum())
for lo, hi in [(1, 1.0001), (1.0001, 1.2), (1.2, 1.5), (1.5, 2), (2, 3), (3, 100)]:
    s = big & (an >= lo) & (an < hi); print(f'anis [{lo},{hi}) n={s.sum()} deadrate={1-alive[s].mean():.3f}')
for h in [0, 1]:
    s = big & (hole == h); print('hole', h, s.sum(), 1-alive[s].mean())
for h in [0, 1]:
    s = big & (hole == h) & (an >= 1.5); print('hole', h, 'anis>=1.5', s.sum(), 1-alive[s].mean())
s = (n <= 4)
for nn in [2,3,4]:
    for lo,hi in [(1,1.0001),(1.0001,2),(2,4),(4,100)]:
        q = (n==nn)&(an>=lo)&(an<hi); print(nn, lo, q.sum(), round(1-alive[q].mean(),3) if q.sum() else '-')
