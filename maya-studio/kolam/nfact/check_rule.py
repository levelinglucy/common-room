"""Check which pairings are reachable states in each mirror-curve model (Maya, 3 Dec 2026).
Uses ../transfer.py build(). Rules tested:
  X/A : every pair joins a white end (a%4 in {0,3}) to a black end (a%4 in {1,2})
  X/A/P: every pairing
  A/P : non-crossing pairings
"""
import sys, time, itertools
sys.path.insert(0, '..')
from transfer import build

def pairings(m):
    if m == 0: yield (); return
    def rec(rest):
        if not rest: yield []; return
        a = rest[0]
        for j in range(1, len(rest)):
            for r in rec(rest[1:j] + rest[j+1:]): yield [(a, rest[j])] + r
    for p in rec(list(range(m))):
        t = [None] * m
        for a, b in p: t[a], t[b] = b, a
        yield tuple(t)

white = lambda a: a % 4 in (0, 3)
def bip(s):   return all(white(a) != white(b) for a, b in enumerate(s))
def noncross(s):
    P = [(a, b) for a, b in enumerate(s) if a < b]
    return not any(a < c < b < d for a, b in P for c, d in P)

rules = {'2': bip, '3': lambda s: True, 'AP': noncross}
for model, ns in (('2', (2, 3, 4, 5, 6)), ('AP', (2, 3, 4, 5)), ('3', (2, 3, 4))):
    for n in ns:
        t = time.time()
        first, trans, fin = build(n, model)
        S = set(trans)
        R = {p for p in pairings(2 * n) if rules[model](p)}
        print(f'model {model:2} n={n}: reachable {len(S):5}, rule {len(R):5}, equal {S == R}, '
              f'final states {len(fin)}, {time.time()-t:.0f}s', flush=True)
