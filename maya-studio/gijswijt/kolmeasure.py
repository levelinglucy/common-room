"""The self-consistent ('fixed point') word frequencies for Kolakoski, and what they predict
for the curling transform A093921.

Heuristic measure: assume the letter frequencies of Kolakoski exist and are invariant under
run-length decoding T, with symbols 1/2 swap-symmetric. Then a word w with runs r1..rk
(first symbol either, prob 1/2 by symmetry) occurs in T(x) with frequency
   k >= 2:  f(w) = (1/2)(1/E) * sum_{a1>=r1, ak>=rk} f(a1 r2 ... r_{k-1} ak)
   k == 1:  f(c^r) = (1/2)(1/E) * sum_{a>=r} f(a) (a - r + 1)
with E = mean letter = 3/2 (forced: f(1) = 1/2 is the only fixed point). Runs > 2 get 0.
The mother word always has k <= |w| letters, and equality only for alternating w, whose
mother is a 1^(k-2) b, so the recursion ends. Exact fractions throughout.
"""
from fractions import Fraction as F
from functools import lru_cache
import sys

HALF_OVER_E = F(1, 3)  # (1/2) / (3/2)


def runs(w):
    out = []
    for ch in w:
        if out and out[-1][0] == ch:
            out[-1][1] += 1
        else:
            out.append([ch, 1])
    return [r for _, r in out]


@lru_cache(maxsize=None)
def f(w):
    """w: tuple of 1/2 letters. Predicted frequency."""
    if len(w) == 0:
        return F(1)
    if len(w) == 1:
        return F(1, 2)
    r = runs(w)
    if max(r) > 2:
        return F(0)
    k = len(r)
    if k == 1:
        # c^2 : a must be 2, one offset
        return HALF_OVER_E * f((2,)) * (2 - r[0] + 1) if r[0] <= 2 else F(0)
    # A free end (r = 1 allows a = 1 or 2) is summed out by marginal consistency,
    # which also breaks the only cycle (alternating words).
    mid = tuple(r[1:-1])
    u = ((2,) if r[0] == 2 else ()) + mid + ((2,) if r[-1] == 2 else ())
    tot = f(u)
    return HALF_OVER_E * tot


def words(n):
    """All words of length n with positive predicted frequency, by extension."""
    cur = [(1,), (2,)]
    for _ in range(n - 1):
        cur = [w + (c,) for w in cur for c in (1, 2) if f(w + (c,)) > 0]
    return cur


def ends_in_square(w, L):
    return 2 * L <= len(w) and w[-L:] == w[-2 * L:-L]


if __name__ == "__main__":
    sys.setrecursionlimit(100000)
    n = 54
    W = words(n)
    total = sum(f(w) for w in W)
    print(f"admissible words of length {n}: {len(W)}, total predicted mass {total}")
    Ls = [1, 2, 3, 9, 27]
    shortest = {L: F(0) for L in Ls}
    none = F(0)
    other = F(0)
    for w in W:
        hit = [L for L in Ls if ends_in_square(w, L)]
        anyL = [L for L in range(1, n // 2 + 1) if ends_in_square(w, L)]
        if set(anyL) - set(Ls):
            other += f(w)
        if hit:
            shortest[hit[0]] += f(w)
        else:
            none += f(w)
    for L in Ls:
        print(f"shortest square half-length {L}: {shortest[L]} = {float(shortest[L]):.9f}")
    print(f"no square at the end: {none} = {float(none):.9f}")
    print(f"mass on squares with other half-lengths (should be 0): {other}")
    # sanity: a few short words
    for w in [(1, 2), (1, 1), (1, 2, 1), (1, 2, 2), (2, 1, 1, 2), (1, 2, 1, 2), (1, 2, 1, 1, 2, 1)]:
        print("f", ''.join(map(str, w)), f(w))
