"""Quick probe: when and how does the 0 seed die vs 8? Grid N, same GS constants as hidden_seed."""
import numpy as np, sys
sys.path.insert(0, '../hidden_seed')
import run as H
N = int(sys.argv[1]) if len(sys.argv) > 1 else 64
Du, Dv, F, k = H.Du, H.Dv, H.F, H.k
def seed(rows, rep=0, N=N):
    U = np.ones((N, N)); V = np.zeros((N, N))
    r0, c0 = N//2 - 10, N//2 - 6
    for i, row in enumerate(rows):
        for j, ch in enumerate(row):
            if ch == '#':
                U[r0+4*i:r0+4*i+4, c0+4*j:c0+4*j+4] = 0.5; V[r0+4*i:r0+4*i+4, c0+4*j:c0+4*j+4] = 0.25
    rng = np.random.default_rng(1000 + rep)
    U *= 1 + 0.01*(rng.random((N, N)) - .5)*2; V *= 1 + 0.01*(rng.random((N, N)) - .5)*2
    return U, V
def lap(a): return np.roll(a,1,-1)+np.roll(a,-1,-1)+np.roll(a,1,-2)+np.roll(a,-1,-2)-4*a
if __name__ == '__main__':
    for d in [0, 8, 1]:
        U, V = seed(H.DIGITS[d])
        out = []
        for t in range(1, 2001):
            uvv = U*V*V; U += Du*lap(U) - uvv + F*(1-U); V += Dv*lap(V) + uvv - (F+k)*V
            if t in (50,100,200,300,400,500,700,1000,1500,2000): out.append(f"{t}:{V.max():.3f}/{(V>0.2).sum()}")
        print(d, ' '.join(out))
