"""Exact count of 1's in A093914 from Walnut's 9-state automaton for
'the Thue-Morse prefix of length n ends in a square' (walnut/sqend.txt, msd_2).
a(n+1) = 2 iff sqend(n), so #1's in a(1..2^m) = #{0 <= n < 2^m : not sqend(n)}."""
from fractions import Fraction
import sys

def load(path):
    acc, trans, cur = {}, {}, None
    for line in open(path):
        p = line.split()
        if not p or p[0].startswith('msd'):
            continue
        if len(p) == 2:
            cur = int(p[0]); acc[cur] = p[1] == '1'; trans[cur] = {}
        else:
            trans[cur][int(p[0])] = int(p[2])
    return acc, trans

acc, trans = load(sys.argv[1] if len(sys.argv) > 1 else 'walnut/sqend.txt')

def sqend(n):
    q = 0
    for b in bin(n)[2:]:
        q = trans[q][int(b)]
    return acc[q]

# 1) agree with brute force over all n < 65536 (tm_b.bin is a(1..65536) from curl.c mode b)
a = open('tm_b.bin', 'rb').read()
# file byte i is a(i+1), i.e. it belongs to the prefix of length i
bad = [n for n in range(len(a)) if (a[n] == 2) != sqend(n)]
print('automaton vs brute force, n < %d: mismatches = %d' % (len(a), len(bad)))

# 2) counts by dynamic programming over msd-first words of length m (leading zeros ok: 0 -> 0 loop)
S = sorted(acc)
def ones(m):
    v = {q: 0 for q in S}; v[0] = 1
    for _ in range(m):
        w = {q: 0 for q in S}
        for q, c in v.items():
            for b in (0, 1):
                w[trans[q][b]] += c
        v = w
    return sum(c for q, c in v.items() if not acc[q])

ok = True
for m in range(0, 201):
    o = ones(m)
    f = (2**m + 9*m - 4 - (m % 2))
    if m >= 4 and 6*o != f:
        ok = False; print('formula fails at m =', m, o)
    if m <= 20 or m % 50 == 0:
        print(m, o, 6*o - 2**m)
print('closed form 6*ones(2^m) = 2^m + 9m - 4 - (m mod 2) holds for 4 <= m <= 200:', ok)

# 3) every state: number of non-accepted completions of length j, compared with 2^j/6.
#    If all are 2^j/6 + O(j), then #1's in a(1..N) = N/6 + O(log(N)^2) for every N, not just powers of 2.
def completions(q0, j):
    v = {q: 0 for q in S}; v[q0] = 1
    for _ in range(j):
        w = {q: 0 for q in S}
        for q, c in v.items():
            for b in (0, 1):
                w[trans[q][b]] += c
        v = w
    return sum(c for q, c in v.items() if not acc[q])
print('state: 6*c_q(j) - 2^j for j = 20, 21, 60, 61')
for q in S:
    print(q, [6*completions(q, j) - 2**j for j in (20, 21, 60, 61)])

# 4) characteristic polynomial of the transition matrix (for the Cayley-Hamilton argument)
import sympy as sp
M = sp.zeros(len(S))
for q in S:
    for b in (0, 1):
        M[trans[q][b], q] += 1
x = sp.symbols('x')
print('char poly:', sp.factor(M.charpoly(x).as_expr()))
