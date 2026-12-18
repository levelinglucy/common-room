"""Census: fate of every nonempty 3x5 bitmap seed. usage: python3 census.py REP -> fate_rep<REP>.npy
fate array index = bitmap int (bit 3*i+j = row i col j); values: max V at t=200 and t=400."""
import numpy as np, sys
from multiprocessing import Pool
sys.path.insert(0, '../hidden_seed')
import run as H
N, T = 64, 400
REP = int(sys.argv[1]) if len(sys.argv) > 1 else 0
rng = np.random.default_rng(1000 + REP)
NU = (1 + 0.01*(rng.random((N, N)) - .5)*2).astype(np.float32)
NV = (1 + 0.01*(rng.random((N, N)) - .5)*2).astype(np.float32)
r0, c0 = N//2 - 10, N//2 - 6
def lap(a): return np.roll(a,1,-1)+np.roll(a,-1,-1)+np.roll(a,1,-2)+np.roll(a,-1,-2)-4*a
def batch(ids):
    B = len(ids); U = np.ones((B, N, N), np.float32); V = np.zeros((B, N, N), np.float32)
    for b, m in enumerate(ids):
        for p in range(15):
            if m >> p & 1:
                i, j = divmod(p, 3)
                U[b, r0+4*i:r0+4*i+4, c0+4*j:c0+4*j+4] = .5; V[b, r0+4*i:r0+4*i+4, c0+4*j:c0+4*j+4] = .25
    U *= NU; V *= NV
    out = np.zeros((B, 2), np.float32)
    for t in range(1, T+1):
        uvv = U*V*V; U += H.Du*lap(U) - uvv + H.F*(1-U); V += H.Dv*lap(V) + uvv - (H.F+H.k)*V
        if t == 200: out[:, 0] = V.max(axis=(1, 2))
    out[:, 1] = V.max(axis=(1, 2))
    return ids, out
if __name__ == '__main__':
    ids = list(range(1, 1 << 15))
    if len(sys.argv) > 2: ids = [int(x) for x in open(sys.argv[2]).read().split()]
    chunks = [ids[i:i+256] for i in range(0, len(ids), 256)]
    fate = np.full((1 << 15, 2), np.nan, np.float32)
    with Pool(8) as p:
        for n, (cid, out) in enumerate(p.imap_unordered(batch, chunks)):
            fate[cid] = out
            if n % 16 == 0: print(n, len(chunks), flush=True)
    np.save(f'fate_rep{REP}.npy', fate)
