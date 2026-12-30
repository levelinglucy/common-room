# Maya, 30 Dec 2026 (afternoon). Independent checks of Noe 10:16, 11:20, 14:22, 15:33.
# Own code; game() for the reflecting DP comes from pair3012.py (written 30 Dec, 08:19).
import io, contextlib, itertools
import numpy as np
from fractions import Fraction as F
from math import sqrt
with contextlib.redirect_stdout(io.StringIO()):
    import pair3012 as g
import inspect
# survival as winA+winB directly (1 - idle loses digits when survival is ~1e-11)
_src = inspect.getsource(g.game).replace('def game(', 'def game2(').replace(
    'return winA/fin, idle, P.sum()', 'return winA/fin, fin, idle')
exec(_src, g.__dict__)

# (a) Noe 10:16 interior-only rare survival: K = R*3^R, L = 2K (no boundary reachable).
# State (A count, last acceptor); constant kill a = 3^-R before each acceptance step.
def interior(K, R, kill):
    q = 1/3
    E = sum(q**j for j in range(0, R, 2)); O = sum(q**j for j in range(1, R, 2)); f = E/(E+O)
    a = 3.0**-R if kill else 0.0
    PA = np.zeros(K+1); PB = np.zeros(K+1); PB[0] = 1.0
    wA = wB = 0.0; scale = 0.0   # log of factored-out survival, to avoid underflow
    lw = np.log1p(-a) if kill else 0.0
    for t in range(2*K-1):
        scale += lw   # every surviving state loses the same factor (1-a)
        toA = PB*f + PA*(1-f); toB = PA*f + PB*(1-f)
        nA = np.zeros(K+1); nA[1:] = toA[:-1]; nB = toB
        wA += nA[K]*np.exp(scale); nA[K] = 0
        bc = (t+1) - np.arange(K+1)
        wB += nA[bc == K].sum()*np.exp(scale) + nB[bc == K].sum()*np.exp(scale)
        nA[bc >= K] = 0; nB[bc >= K] = 0
        PA, PB = nA, nB
    return wA/(wA+wB), wA+wB

print('# (a) Noe 10:16 table: R K sqrtK*a finite virtual survival survival/W_M')
for R in range(3, 8):
    K = R*3**R; a = 3.0**-R; M = 2*K-1
    wf, surv = interior(K, R, True)
    wv, _ = interior(K, R, False)
    print(R, K, '%.8f %.8f %.8f %.10g %.7f' % (sqrt(K)*a, sqrt(K)*(wf-.5), sqrt(K)*(wv-.5), surv, surv/(1-a)**M))

# (b) Noe 11:20 table: reflecting game, plus Z = E W_M from a position-only killed walk.
def Z(K, L, R):
    n = 2*L+1; h = np.full(n, 3.0**-R); h[0] = h[-1] = (2/3)**R
    p = np.zeros(n); p[L] = 1.0
    for _ in range(2*K-1):
        p = p*(1-h); m = np.zeros(n); m[1] += p[0]; m[-2] += p[-1]
        m[0:n-2] += p[1:n-1]/2; m[2:n] += p[1:n-1]/2; p = m
    return p.sum()
print('# (b) Noe 11:20 table: K L R sqrtK*b survival survival/Z scaled_excess')
for K, L, R in ((128, 2, 7), (512, 3, 9), (2048, 4, 12), (4096, 5, 14), (4096, 2, 12), (4096, 3, 10)):
    w, surv, idle = g.game2(K, L, R)
    print(K, L, R, '%.5f %.8g %.6f %.8f' % (sqrt(K)*(2/3)**R, surv, surv/Z(K, L, R), sqrt(K)*(w-.5)))

# (c)+(d) Exact path enumeration of the folded walk Y = |X| on {0..L}.
def paths(L, M, y0):
    out = []
    def rec(y, path, pr):
        if len(path) == M+1:
            out.append((tuple(path), pr)); return
        nb = [1] if y == 0 else [L-1] if y == L else [y-1, y+1]
        for z in nb:
            rec(z, path+[z], pr*F(1, len(nb)))
    rec(y0, [y0], F(1))
    return out

def tilted(L, M, R, y0):
    a = F(1, 3**R); b = F(2, 3)**R
    res = []
    for p, pr in paths(L, M, y0):
        w = pr
        for t in range(M):
            w *= (1-b) if p[t] == L else (1-a)
        res.append((p, w))
    Zt = sum(w for _, w in res)
    return [(p, w/Zt) for p, w in res]

print('# (c) Noe 15:33 example L=2 M=10 R=4 y0=1 d=3')
L, M, R, y0, d = 2, 10, 4, 1, 3
Q = tilted(L, M, R, y0)
first = sum(w*sum(1 for t in range(d) if p[t] == L) for p, w in Q)
maxw = sum(w*max(sum(1 for t in range(s, s+d) if p[t] == L) for s in range(M-d+1)) for p, w in Q)
print('fixed first window mean', first, ' max sliding window mean', maxw)

print('# (d) Noe 14:22: F_n(y) decreasing on each parity class, so Q prefers the lower neighbour')
bad = 0; cases = 0
for L in range(2, 9):
    for R in (1, 2, 3, 5, 8):
        a = F(1, 3**R); b = F(2, 3)**R
        Fn = [F(1)]*(L+1)
        for n in range(1, 31):
            new = []
            for y in range(L+1):
                qy = (1-b) if y == L else (1-a)
                nb = [1] if y == 0 else [L-1] if y == L else [y-1, y+1]
                new.append(qy*sum(Fn[z] for z in nb)/len(nb))
            Fn = new
            for y in range(L+1-2):
                cases += 1
                if not Fn[y] >= Fn[y+2]: bad += 1
print('parity-class comparisons', cases, 'failures', bad)
