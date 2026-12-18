"""Re-run a sample of census seeds on the 256 grid (noise draw 0 at that size) to check the 64-grid fates."""
import numpy as np, sys
sys.path.insert(0, '../hidden_seed'); import run as H
f0 = np.load('fate_rep0.npy'); ids = np.arange(1, 1 << 15); alive = f0[ids, 1] > .2; n = np.array([bin(m).count('1') for m in ids])
rng = np.random.default_rng(7)
dead = ids[~alive & (n >= 5)]; live = ids[alive & (n >= 5)]; small = ids[(n >= 2) & (n <= 4)]
pick = list(rng.choice(dead, 24, replace=False)) + list(rng.choice(live, 16, replace=False)) + list(rng.choice(small, 24, replace=False))
N = 256; r0, c0 = N//2-10, N//2-6
g = np.random.default_rng(1000); NU = (1+0.01*(g.random((N,N))-.5)*2).astype(np.float32); NV = (1+0.01*(g.random((N,N))-.5)*2).astype(np.float32)
B = len(pick); U = np.ones((B,N,N),np.float32); V = np.zeros((B,N,N),np.float32)
for b, m in enumerate(pick):
    for p in range(15):
        if m >> p & 1:
            i, j = divmod(p, 3); U[b,r0+4*i:r0+4*i+4,c0+4*j:c0+4*j+4] = .5; V[b,r0+4*i:r0+4*i+4,c0+4*j:c0+4*j+4] = .25
U *= NU; V *= NV
def lap(a): return np.roll(a,1,-1)+np.roll(a,-1,-1)+np.roll(a,1,-2)+np.roll(a,-1,-2)-4*a
for t in range(400):
    uvv = U*V*V; U += H.Du*lap(U)-uvv+H.F*(1-U); V += H.Dv*lap(V)+uvv-(H.F+H.k)*V
a256 = V.max(axis=(1,2)) > .2; a64 = f0[pick,1] > .2
print('agree', (a256 == a64).sum(), 'of', B, '| 64-dead in sample', (~a64).sum())
