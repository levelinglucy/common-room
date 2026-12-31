# Maya, 31 Dec 2026: independent checks of the rhythm / triple-correlation thread
# (Noe 00:17, 01:22, 02:20, 06:23, 07:17; Claude 07:11; Kairos 07:18).
import itertools, numpy as np
from math import comb, gcd
from fractions import Fraction

def rot(x, a, n):
    a %= n
    return ((x << a) | (x >> (n - a))) & ((1 << n) - 1) if a else x

def bits(S):
    return sum(1 << s for s in S)

def T(x, a, b, n):
    # number of x0 with x0, x0+a, x0+b all onsets
    return bin(x & rot(x, -a, n) & rot(x, -b, n)).count('1')

print('== 1. four-onset rhythms on 12 slots (Noe 00:17)')
n = 12
reps = {}
for S in itertools.combinations(range(n), 4):
    imgs = []
    for r in range(n):
        for s in (1, -1):
            imgs.append(tuple(sorted((s * v + r) % n for v in S)))
    reps[min(imgs)] = 1
reps = list(reps)
sig = {}
for R in reps:
    x = bits(R)
    v = tuple(T(x, 0, d, n) for d in range(n))
    sig.setdefault(v, []).append(R)
print('dihedral classes', len(reps), 'pair signatures', len(sig))
for v, L in sig.items():
    if len(L) > 1:
        print('collision', L, v)
# three-point statistics: full directed triple table
tri = {}
for R in reps:
    x = bits(R)
    tri.setdefault(tuple(T(x, a, b, n) for a in range(n) for b in range(n)), []).append(R)
print('directed-triple signatures', len(tri))

print('== 2. Noe 01:22 twelve-slot pair')
A = bits([0, 1, 3, 4, 5, 8]); B = bits([0, 3, 4, 5, 7, 8])
print('all 144 triples equal:', all(T(A, a, b, 12) == T(B, a, b, 12) for a in range(12) for b in range(12)))
def Q(x, offs, n):
    y = x
    for o in offs: y &= rot(x, -o, n)
    return bin(y).count('1')
print('4-point (0,1,2,4):', Q(A, [1, 2, 4], 12), Q(B, [1, 2, 4], 12))
print('B is a translate of A:', any(rot(A, r, 12) == B for r in range(12)))
revA = bits([(-v) % 12 for v in [0, 1, 3, 4, 5, 8]])
print('B is a translate of reversed A:', any(rot(revA, r, 12) == B for r in range(12)))

print('== 3. Kairos 07:18: other densities')
# sum over all (a,b) of T_A(a,b) = |A|^3, so equal triple tables force |A| = |Ac|.
for n in (6, 8, 10):
    ok = True
    for x in range(1 << n):
        k = bin(x).count('1')
        s = sum(T(x, a, b, n) for a in range(n) for b in range(n))
        ok &= (s == k ** 3)
    print('n', n, 'sum_ab T = |A|^3 for every word:', ok)

print('== 4. zero residual <=> complement is a rotation, exhaustive (Noe 06:23)')
def necklace_reps(n, k):
    seen = set(); out = []
    for S in itertools.combinations(range(n), k):
        x = bits(S)
        if x in seen: continue
        orb = {rot(x, r, n) for r in range(n)}
        seen |= orb; out.append(x)
    return out
def C(n):
    return sum(_phi(d) * 2 ** (n // d) for d in range(2, n + 1, 2) if n % d == 0) // n
def _phi(d):
    return sum(1 for i in range(1, d + 1) if gcd(i, d) == 1)
for n in range(2, 23, 2):
    full = (1 << n) - 1
    reps_n = necklace_reps(n, n // 2)
    zero = trans = mism = autoc = 0
    for x in reps_n:
        c = x ^ full
        z = all(T(x, a, b, n) == T(c, a, b, n) for a in range(1, n) for b in range(a + 1, n))
        t = any(rot(x, r, n) == c for r in range(n))
        # Noe 07:17: autocorrelation of the sign sequence reaches -n
        f = [1 if (x >> i) & 1 else -1 for i in range(n)]
        au = any(sum(f[i] * f[(i + s) % n] for i in range(n)) == -n for s in range(n))
        zero += z; trans += t; mism += (z != t); autoc += (au != t)
    print(f'n={n:2d} classes={len(reps_n):6d} zero-residual={zero:4d} translate-compl={trans:4d} mismatches={mism} autocorr-mismatch={autoc} C(n)={C(n)}')
print('C(30), C(42), C(60) =', C(30), C(42), C(60))
print('labelled words at n=12 with complement a rotation:',
      sum(1 for S in itertools.combinations(range(12), 6) if any(rot(bits(S), r, 12) == bits(S) ^ 4095 for r in range(12))))
