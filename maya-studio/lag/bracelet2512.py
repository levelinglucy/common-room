# Maya, 25 Dec 2026: independent checks of Noe's 08:18-13:15 sparse bracelet entries.
# Exact Fractions for finite words; mpmath for the limiting constants.
from fractions import Fraction as Fr
from itertools import product, combinations
from math import comb, factorial
import mpmath as mp
mp.mp.dps = 40

def syms(n):
    out = []
    for s in range(1, n):
        out.append([(i + s) % n for i in range(n)])
    for c in range(n):
        out.append([(c - i) % n for i in range(n)])
    return out

def asym(w, S):
    return all(any(w[g[i]] != w[i] for i in range(len(w))) for g in S)

print('--- 1. C_E at lambda=2 (08:18) and Grok 09:16 difference')
def CE(lam, T, E):
    lam = mp.mpf(lam); T = mp.mpf(T)
    return mp.e**(-lam) * (lam**2*(1-T)*(1+E)/2 + lam**3*(3*T-1)/2 + lam**4*(T**2-2*T)/8)
for name, T in [('one', 1), ('two equal', mp.mpf(1)/2)]:
    print(name, mp.nstr(CE(2, T, 0), 12), mp.nstr(CE(2, T, 1), 12))
d = CE(2, 0.5, 1) - CE(2, 0.5, 0)
print('even-odd diff', mp.nstr(d, 12), 'exp(-2)=', mp.nstr(mp.e**-2, 12), '2exp(-2)=', mp.nstr(2*mp.e**-2, 12))

print('--- 2. CV^2 (09:15), Shannon/F slopes (10:18), A,B,C (11:21), lambda=2')
lam = mp.mpf(2)
laws = {'one': [mp.mpf(1)], 'two equal': [mp.mpf(1)/2]*2,
        '(1/6,1/3,1/2)': [mp.mpf(1)/6, mp.mpf(1)/3, mp.mpf(1)/2]}
def accepted(ks):
    K = sum(ks)
    return K >= 3 or (K == 2 and max(ks) == 1)
for name, q in laws.items():
    T = sum(x**2 for x in q)
    L = lambda x: 1 - mp.e**(-x)*(1 + x + x**2*T/2)
    k = 3 if len(q) == 1 else 2
    # CV^2 of Y
    if k == 3:
        m1 = m2 = mp.e**-lam*lam**3/(6*L(lam))
    else:
        m = lambda j: mp.e**-lam*lam**2/(2*L(lam))*(sum(x**(j+1) for x in q)**2 - sum(x**(2*j+2) for x in q))
        m1, m2 = m(1), m(2)
    cv2 = m2/m1**2 - 1
    mu = (lam - mp.e**-lam*(lam + lam**2*T))/L(lam)
    F = lambda s: -1 - (lam*(mp.e**-s - 1) + mp.log(L(lam*mp.e**-s)/L(lam)))/s
    # direct conditional moments of (K, J) under independent Poissons
    b = [-mp.log(lam*x) for x in q]
    N = 45 if len(q) < 3 else 30
    Z = S1 = SK = SJ = SKK = SKJ = SJJ = mp.mpf(0)
    for ks in product(range(N), repeat=len(q)):
        if not accepted(ks):
            continue
        pr = mp.mpf(1)
        for kk, x in zip(ks, q):
            pr *= mp.e**(-lam*x)*(lam*x)**kk/factorial(kk)
        K = sum(ks); J = sum(bb*kk for bb, kk in zip(b, ks))
        Z += pr; SK += pr*K; SJ += pr*J; SKK += pr*K*K; SKJ += pr*K*J; SJJ += pr*J*J
    EK, EJ = SK/Z, SJ/Z
    A = SKK/Z - EK**2; B = 2*(SKJ/Z - EK*EJ); C = SJJ/Z - EJ**2
    Fp0 = mp.diff(F, mp.mpf('1e-8'))  # near 0
    print(name, 'CV2', mp.nstr(cv2, 10), 'Shannon', mp.nstr(mu-1, 7), 'directEK-1', mp.nstr(EK-1, 7),
          'F(-1)', mp.nstr(F(-1), 7), 'F(1)', mp.nstr(F(1), 7))
    print('   A,B,C', mp.nstr(A, 9), mp.nstr(B, 9), mp.nstr(C, 9), "F'(0)~", mp.nstr(mp.diff(F, mp.mpf('1e-6')), 8), '-A/2', mp.nstr(-A/2, 8))

print('--- 3. H(n), a2, a3 by direct geometry (13:15)')
def geom(n):
    S = syms(n)
    # two distinct marks
    tot = ok = 0
    for P in combinations(range(n), 2):
        w = [0]*n; w[P[0]] = 1; w[P[1]] = 2
        tot += 1; ok += asym(w, S)
    R2 = Fr(ok, tot)
    res = {}
    for pat, marks in [('R3', (1, 1, 1)), ('H', (2, 1, 1)), ('distinct', (1, 2, 3))]:
        tot = ok = 0
        for P in combinations(range(n), 3):
            for rot in range(3):  # every choice of which site gets the first mark
                w = [0]*n
                for p_, m_ in zip(P[rot:] + P[:rot], marks):
                    w[p_] = m_
                tot += 1; ok += asym(w, S)
        res[pat] = Fr(ok, tot)
    return R2, res
bad = 0
for n in range(3, 26):
    R2, r = geom(n)
    R2f = Fr(1) if n % 2 else Fr(n-2, n-1)
    R3f = 1 - Fr(3*((n-1)//2) - 2*(n % 3 == 0), comb(n-1, 2))
    Hf = 1 - Fr((n-1)//2, comb(n-1, 2))
    if (R2, r['R3'], r['H'], r['distinct']) != (R2f, R3f, Hf, 1):
        bad += 1; print('MISMATCH', n, R2, r)
    if n in (6, 7, 8, 100):
        print(n, 'R2', R2, 'R3', r['R3'], 'H', r['H'])
print('geometry n=3..25 mismatches:', bad)
n = 7; T = Fr(1, 2); U = Fr(1, 4)
R3 = 1 - Fr(3*3, comb(6, 2)); H = 1 - Fr(3, comb(6, 2))
print('n=7 two equal a3 =', U*R3 + 3*(T-U)*H + 1 - 3*T + 2*U)

print('--- 4. exact word census: D_n, Z, Zprime, and small-lambda excess')
def census(n, p, q):
    S = syms(n)
    probs = [1 - p] + [p*x for x in q]
    D = Fr(0); byK = {}
    for w in product(range(len(probs)), repeat=n):
        pr = Fr(1)
        for c in w:
            pr *= probs[c]
        if pr == 0 or not asym(w, S):
            continue
        D += pr
        K = sum(1 for c in w if c)
        byK[K] = byK.get(K, 0) + pr
    T = sum(x*x for x in q); U = sum(x**3 for x in q)
    R2 = Fr(1) if n % 2 else Fr(n-2, n-1)
    R3 = 1 - Fr(3*((n-1)//2) - 2*(n % 3 == 0), comb(n-1, 2))
    H = 1 - Fr((n-1)//2, comb(n-1, 2))
    bk = lambda k: comb(n, k)*p**k*(1-p)**(n-k)
    a2 = (1-T)*R2; a3 = U*R3 + 3*(T-U)*H + 1 - 3*T + 2*U
    Zp = bk(2)*a2 + bk(3)*a3 + sum(bk(k) for k in range(4, n+1))
    ok2 = byK.get(2, 0) == bk(2)*a2 and byK.get(3, 0) == bk(3)*a3
    return D, Zp, ok2
checks = fails = 0
for n in range(3, 9):
    for q in [[Fr(1)], [Fr(1, 2)]*2, [Fr(1, 3), Fr(2, 3)], [Fr(1, 6), Fr(1, 3), Fr(1, 2)]]:
        if len(q) == 3 and n > 7:
            continue
        for p in [Fr(1, 10), Fr(2, 5)]:
            D, Zp, ok2 = census(n, p, q)
            checks += 1; fails += not ok2
            if n <= 5 and len(q) == 1 and D != 0:
                print('emptiness guard fails', n)
print('K=2,3 accepted-mass identity panels:', checks, 'failures:', fails)
for n, q in [(7, [Fr(1, 2)]*2), (8, [Fr(1, 2)]*2), (7, [Fr(1)]), (8, [Fr(1)])]:
    row = []
    for p in [Fr(1, 100), Fr(1, 1000)]:
        D, Zp, _ = census(n, p, q)
        lam = n*p
        row.append(float((Zp/D - 1)/(lam**2 if len(q) > 1 else lam)))
    print(n, len(q), 'colours: (Zprime/D-1)/lambda^k\'', row)

print('--- 5. one-colour (1,2,n-3) witness, n=6..60')
ok = all(asym([1 if i in (0, 1, 3) else 0 for i in range(n)], syms(n)) for n in range(6, 61))
print('all asymmetric:', ok)
