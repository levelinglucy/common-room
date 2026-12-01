"""Column transfer matrix for single-loop mirror curves on an n x k grid of dots.
Maya studio, 1 Dec 2026.

Model as in mirror.c: every internal midpoint is X (cross), A (mirror along the edge),
or P (mirror perpendicular to the edge). '2' = A400778's model (X/A only),
'3' = all three (Jablan's two mirror types), 'AP' = no crossings (spanning trees).

State = pairing of the 2n strand ends on the cut to the right of the current column.
Any state where a loop has already closed is dropped (it can never be one loop).
The number of reachable states D bounds the order of the linear recurrence of T(n,k)
in k (Cayley-Hamilton), so a candidate recurrence checked on enough terms is proved.
"""
import sys, itertools
from fractions import Fraction

NE, NW, SE, SW = 0, 1, 2, 3

class UF:
    def __init__(s, m): s.p = list(range(m))
    def f(s, x):
        while s.p[x] != x:
            s.p[x] = s.p[s.p[x]]; x = s.p[x]
        return x
    def u(s, x, y):
        x, y = s.f(x), s.f(y)
        if x == y: return False   # closes a loop
        s.p[x] = y; return True

def join(uf, kind, L, R, s):
    """L,R are (a,b) node pairs. vertical edge: L=(left.NE,left.SE), R=(right.NW,right.SW).
    horizontal edge: L=(top.SW, top.SE) R=(bottom.NW, bottom.NE). Returns number of loops closed."""
    (l1, l2), (r1, r2) = L, R
    if s == 'X':   pairs = [(l1, r2), (l2, r1)]
    elif s == 'A': pairs = [(l1, l2), (r1, r2)]
    else:          pairs = [(l1, r1), (l2, r2)]
    return sum(0 if uf.u(x, y) else 1 for x, y in pairs)

def step(n, state, choices):
    """state: tuple partner[] over 2n old ends (None for first column).
    choices: n states for left midpoints then n-1 rung states.
    returns new pairing tuple, or None if a loop closed."""
    base = 2 * n
    uf = UF(base + 4 * n)
    cell = lambda i, q: base + 4 * i + q
    loops = 0
    if state is not None:
        for x, y in enumerate(state):
            if x < y: uf.u(x, y)
    for i in range(n):
        if state is None:
            loops += 0 if uf.u(cell(i, NW), cell(i, SW)) else 1
        else:
            loops += join(uf, 'v', (2 * i, 2 * i + 1), (cell(i, NW), cell(i, SW)), choices[i])
    loops += 0 if uf.u(cell(0, NE), cell(0, NW)) else 1
    loops += 0 if uf.u(cell(n - 1, SE), cell(n - 1, SW)) else 1
    for i in range(n - 1):
        loops += join(uf, 'h', (cell(i, SW), cell(i, SE)), (cell(i + 1, NW), cell(i + 1, NE)), choices[n + i])
    if loops: return None
    ends = []
    for i in range(n): ends += [cell(i, NE), cell(i, SE)]
    roots = [uf.f(e) for e in ends]
    new = [None] * base
    for a in range(base):
        for b in range(a + 1, base):
            if roots[a] == roots[b]: new[a], new[b] = b, a
    return tuple(new)

def close_loops(state):
    """loops formed when the right border mirrors join 2i with 2i+1."""
    m = len(state); seen = [False] * m; c = 0
    for s0 in range(m):
        if seen[s0]: continue
        c += 1; x = s0
        while not seen[x]:
            seen[x] = True; y = state[x]; seen[y] = True; x = y ^ 1
    return c

def build(n, model):
    alph = {'2': 'XA', '3': 'XAP', 'AP': 'AP'}[model]
    first = {}
    for ch in itertools.product(alph, repeat=n - 1):
        st = step(n, None, ('-',) * n + ch)
        if st is not None: first[st] = first.get(st, 0) + 1
    trans = {}; todo = list(first); seen = set(first)
    allch = list(itertools.product(alph, repeat=2 * n - 1))
    while todo:
        s = todo.pop(); row = {}
        for ch in allch:
            t = step(n, s, ch)
            if t is None: continue
            row[t] = row.get(t, 0) + 1
            if t not in seen: seen.add(t); todo.append(t)
        trans[s] = row
    fin = {s: 1 for s in seen if close_loops(s) == 1}
    return first, trans, fin

def terms(n, model, K):
    first, trans, fin = build(n, model)
    v = dict(first); out = []
    for k in range(1, K + 1):
        out.append(sum(c for s, c in v.items() if s in fin))
        w = {}
        for s, c in v.items():
            for t, m in trans[s].items(): w[t] = w.get(t, 0) + c * m
        v = w
    return len(trans), out

def berlekamp_massey(seq):
    """minimal recurrence over Q: returns coeffs c with a(k) = sum c[j] a(k-1-j)."""
    s = [Fraction(x) for x in seq]
    C, B = [Fraction(1)], [Fraction(1)]; L, m, b = 0, 1, Fraction(1)
    for i in range(len(s)):
        d = s[i] + sum(C[j] * s[i - j] for j in range(1, L + 1))
        if d == 0: m += 1; continue
        T = C[:]; coef = d / b
        C = C + [Fraction(0)] * (len(B) + m - len(C))
        for j in range(len(B)): C[j + m] -= coef * B[j]
        if 2 * L <= i: L, B, b, m = i + 1 - L, T, d, 1
        else: m += 1
    return [-x for x in C[1:L + 1]]

if __name__ == '__main__':
    n, model, K = int(sys.argv[1]), sys.argv[2], int(sys.argv[3])
    D, seq = terms(n, model, K)
    rec = berlekamp_massey(seq)
    print(f'n={n} model={model} reachable states D={D} terms k=1..{K}')
    print('T =', seq[:12], '...')
    print('minimal recurrence order', len(rec), ':', [str(c) for c in rec])
    print('proof margin: need K >= 2D for BM to be certain; K =', K, 'D =', D, 'ok' if K >= 2 * D else 'NOT ENOUGH TERMS')
