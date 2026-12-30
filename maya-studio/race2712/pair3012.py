# Maya, 30 Dec 2026. Independent checks of Noe 00:19, 02:18, 04:23, 05:22, 06:19.
# Game: positions -L..L, each turn proposes one of 3 directions uniformly, legal
# ones accept (interior q=1/3 miss, boundary q=2/3). Turns alternate; after m
# misses the acceptance goes to the turn-holder if m even, else the other player.
# First to K acceptances wins. Finite R: R consecutive misses idles the game.
# State per acceptance step t: (position, A count, last acceptor). B count = t - A.
import numpy as np
from fractions import Fraction as F
from math import pi, sqrt, log, floor

def qof(L):
    q = np.full(2*L+1, 1/3); q[0] = q[-1] = 2/3
    return q

def game(K, L, R=None, virtual=False):
    n = 2*L+1; q = qof(L)
    if R is None:
        kill = np.zeros(n); flip = 1/(1+q)
    else:
        kill = np.zeros(n) if virtual else q**R
        E = np.array([sum(qq**j for j in range(0, R, 2)) for qq in q])
        O = np.array([sum(qq**j for j in range(1, R, 2)) for qq in q])
        flip = E/(E+O)
    # P[x, a, o]  o=0 last acceptor A, o=1 last acceptor B
    P = np.zeros((n, K+1, 2)); P[L, 0, 1] = 1.0
    winA = winB = idle = 0.0
    for t in range(2*K-1):
        idle += (P.sum(axis=(1, 2))*kill).sum()
        S = P*(1-kill)[:, None, None]
        f = flip[:, None]
        # new acceptor A: last B and flip, or last A and no flip
        toA = S[:, :, 1]*f + S[:, :, 0]*(1-f)
        toB = S[:, :, 0]*f + S[:, :, 1]*(1-f)
        newA = np.zeros((n, K+1)); newA[:, 1:] = toA[:, :-1]
        N = np.stack([newA, toB], axis=2)
        # absorb
        winA += N[:, K, :].sum(); N[:, K, :] = 0
        bcount = (t+1) - np.arange(K+1)
        winB += N[:, bcount == K, :].sum(); N[:, bcount >= K, :] = 0
        # move to uniform legal neighbour
        M = np.zeros_like(N)
        M[1] += N[0]; M[-2] += N[-1]
        for x in range(1, n-1):
            M[x-1] += N[x]/2; M[x+1] += N[x]/2
        P = M
    fin = winA + winB
    return winA/fin, idle, P.sum()

def CL(L):
    n = 2*L+1
    P = np.zeros((n, n)); P[0, 1] = P[-1, -2] = 1
    for x in range(1, n-1): P[x, x-1] = P[x, x+1] = .5
    a = np.full(n, .5); a[0] = a[-1] = .2
    h = np.linalg.solve(np.eye(n)+np.diag(a)@P, np.ones(n))
    pi_ = np.full(n, 1/(2*L)); pi_[0] = pi_[-1] = 1/(4*L)
    r = 2*pi_@h - 1
    return h[L+1]/(4*sqrt(pi*r)), h[L+1], r

print('# Noe 00:19 formula C_L = h(1)/(4 sqrt(pi r)) and table')
for L in (1, 2, 3, 10, 30):
    c, h1, r = CL(L)
    vals = [sqrt(K)*(game(K, L)[0]-.5) for K in (16, 256)]
    print(L, 'C_L=%.9f h1=%.9f r=%.9f' % (c, h1, r), 'K16=%.9f K256=%.9f' % tuple(vals))
print('L=1 1/(3sqrt(pi)) =', 1/(3*sqrt(pi)), ' large L 1/(2sqrt(3pi)) =', 1/(2*sqrt(3*pi)))
for L in (1, 2, 3, 4, 5, 6, 8):
    print(' C_%d = %.9f' % (L, CL(L)[0]))

print('# Noe 02:18 joint-limit table, L=floor(log K) and floor(sqrt K)')
for K in (16, 64, 256):
    for L in (floor(log(K)), floor(sqrt(K))):
        print(K, L, '%.9f' % (sqrt(K)*(game(K, L)[0]-.5)))

print('# Noe 06:19 finite vs virtual table')
for K, L, R in ((32, 5, 5), (64, 8, 6), (128, 11, 7), (256, 16, 8), (512, 22, 9)):
    w, idle, rest = game(K, L, R)
    wv = game(K, L, R, virtual=True)[0]
    print(K, L, R, 'finite=%.8f virtual=%.8f idle=%.6f' % (sqrt(K)*(w-.5), sqrt(K)*(wv-.5), idle))

print('# exact h(1) and r in fractions, C_L for L=1..12')
def exact_hr(L):
    n = 2*L+1
    a = [F(1, 5) if x in (0, n-1) else F(1, 2) for x in range(n)]
    # (I + A)h = 1, A = diag(a) P ; Gaussian elimination in fractions
    Mx = [[F(0)]*n + [F(1)] for _ in range(n)]
    for x in range(n):
        Mx[x][x] += 1
        nb = [1] if x == 0 else [n-2] if x == n-1 else [x-1, x+1]
        for y in nb: Mx[x][y] += a[x]/len(nb)
    for i in range(n):
        piv = Mx[i][i]
        Mx[i] = [v/piv for v in Mx[i]]
        for j in range(n):
            if j != i and Mx[j][i] != 0:
                c = Mx[j][i]; Mx[j] = [vj-c*vi for vj, vi in zip(Mx[j], Mx[i])]
    h = [Mx[i][n] for i in range(n)]
    pi_ = [F(1, 4*L) if x in (0, n-1) else F(1, 2*L) for x in range(n)]
    r = 2*sum(p*v for p, v in zip(pi_, h)) - 1
    return h[L+1], r
for L in range(1, 13):
    h1, r = exact_hr(L)
    print(L, 'h1=%s r=%s C_L=%.9f' % (h1, r, float(h1)/(4*sqrt(pi*float(r)))))

print('# Noe 05:22 sandwich at L=4, K=32, R=12 (exact fractions)')
def sandwich(L, K, R):
    n = 2*L+1; a = F(1, 3**R); b = F(2, 3)**R
    hh = [b if x in (0, n-1) else a for x in range(n)]
    p = [F(0)]*n; p[L] = F(1); m = [F(0)]*n; f = [F(0)]*n; z = [F(0)]*n; z[L] = F(1)
    for t in range(K):
        p2 = [F(0)]*n; m2 = [F(0)]*n; f2 = [F(0)]*n; z2 = [F(0)]*n
        for x in range(n):
            h = hh[x]
            vals = (p[x], m[x]+h*p[x], f[x]+2*h*m[x], z[x]*(1-h))
            nb = [1] if x == 0 else [n-2] if x == n-1 else [x-1, x+1]
            for y in nb:
                w = F(1, len(nb))
                p2[y] += vals[0]*w; m2[y] += vals[1]*w; f2[y] += vals[2]*w; z2[y] += vals[3]*w
        p, m, f, z = p2, m2, f2, z2
    s = K*(a+b/L)
    return s/(4+6*s), 1-sum(z), 2*s, sum(m), sum(f)+sum(m)
lo, pn, up, mu, EN2 = sandwich(4, 32, 12)
print('lower=%.10f P(N>0)=%.10f upper=%.10f' % (lo, pn, up))
print('actual idle (float DP) = %.10f' % game(32, 4, 12)[1])
print('CS check mu^2/E[N^2] = %.10f' % (mu*mu/EN2))

print('# Noe 04:23 sticky boundary: stationary law and L=12 fraction')
def sticky(L, nsteps):
    n = 2*L+1; p = F(1, 2*L-1)
    v = [F(0)]*n; v[L] = F(1); acc = F(0)
    for t in range(nsteps):
        acc += v[0]+v[-1]
        w = [F(0)]*n
        for x in range(n):
            if x in (0, n-1):
                inn = 1 if x == 0 else n-2
                w[inn] += v[x]*p; w[x] += v[x]*(1-p)
            else:
                w[x-1] += v[x]/2; w[x+1] += v[x]/2
        v = w
    return acc/nsteps
for L in (2, 5, 12):
    n = 2*L+1; p = F(1, 2*L-1)
    pi_ = [F(1, 4)] + [F(1, 4*L-2)]*(n-2) + [F(1, 4)]
    ok = sum(pi_) == 1 and pi_[0]*p == pi_[1]/2 and all(pi_[x]/2 == pi_[x+1]/2 for x in range(1, n-2))
    print(L, 'stationary law balances:', ok)
print('L=12 mean boundary fraction over 288 steps = %.10f' % sticky(12, 288))
