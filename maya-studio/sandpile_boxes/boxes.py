"""Swanson's dichotomy in d-dimensional wired boxes.

For a wired box with side lengths m_1..m_d (sink all round), the toppling
matrix L has diagonal 2d and -1 for each grid neighbour. D = order of the
all-ones class = lcm of denominators of x = L^{-1} 1. order(all-twos) is D/2
if D is even, else D. Question: is D even exactly when L is singular mod 2
(as Noe proved for d = 2, where singular mod 2 <=> gcd(m+1, n+1) > 1)?

v2(D) is computed exactly on the reflection-folded system (x is invariant
under every coordinate reflection, so solve on orbits), with fraction-free
Bareiss elimination in plain Python integers. det L mod 2 is computed on the
full box by GF(2) elimination with int bitsets. No sympy.
"""
import itertools, sys, json, math


def v2(n):
    n = abs(n)
    return (n & -n).bit_length() - 1 if n else 10**9


def folded_matrix(sides):
    d = len(sides)
    # orbit representative coordinate i in 0..ceil(m/2)-1 (distance from the edge)
    halves = [(m + 1) // 2 for m in sides]
    reps = list(itertools.product(*[range(h) for h in halves]))
    idx = {r: k for k, r in enumerate(reps)}
    n = len(reps)
    H = [[0] * n for _ in range(n)]
    for r in reps:
        row = H[idx[r]]
        row[idx[r]] += 2 * d
        for a in range(d):
            m = sides[a]
            for step in (-1, 1):
                c = r[a] + step
                if c < 0 or c >= m:
                    continue  # sink
                c = min(c, m - 1 - c)  # fold
                s = list(r); s[a] = c
                row[idx[tuple(s)]] -= 1
    return H


def v2_order(sides):
    """v2 of the order of the all-ones class, via Bareiss on [H | 1]."""
    H = folded_matrix(sides)
    n = len(H)
    M = [row[:] + [1] for row in H]
    prev = 1
    for k in range(n):
        p = next(i for i in range(k, n) if M[i][k] != 0)
        if p != k:
            M[k], M[p] = M[p], M[k]
        piv = M[k][k]
        for i in range(k + 1, n):
            f = M[i][k]
            Mi = M[i]; Mk = M[k]
            for j in range(k + 1, n + 1):
                Mi[j] = (piv * Mi[j] - f * Mk[j]) // prev
            Mi[k] = 0
        prev = piv
    det = M[n - 1][n - 1]
    # back substitution in fractions over det: y = det * x, integral by Cramer
    y = [0] * n
    for i in range(n - 1, -1, -1):
        s = M[i][n] * det - sum(M[i][j] * y[j] for j in range(i + 1, n))
        assert s % M[i][i] == 0
        y[i] = s // M[i][i]
    vd = v2(det)
    return max(0, max(vd - v2(yi) for yi in y)), det


def singular_mod2(sides):
    d = len(sides)
    cells = list(itertools.product(*[range(m) for m in sides]))
    idx = {c: k for k, c in enumerate(cells)}
    rows = []
    for c in cells:
        b = 0  # diagonal 2d is 0 mod 2
        for a in range(d):
            for step in (-1, 1):
                x = c[a] + step
                if 0 <= x < sides[a]:
                    s = list(c); s[a] = x
                    b ^= 1 << idx[tuple(s)]
        rows.append(b)
    rank = 0
    n = len(rows)
    for bit in range(n):
        piv = None
        for i in range(rank, n):
            if rows[i] >> bit & 1:
                piv = i; break
        if piv is None:
            continue
        rows[rank], rows[piv] = rows[piv], rows[rank]
        pr = rows[rank]
        for i in range(n):
            if i != rank and rows[i] >> bit & 1:
                rows[i] ^= pr
        rank += 1
    return rank < n


if __name__ == '__main__':
    d = int(sys.argv[1]); top = int(sys.argv[2])
    out = []
    for sides in itertools.combinations_with_replacement(range(1, top + 1), d):
        vd, det = v2_order(list(sides))
        sing = singular_mod2(list(sides))
        out.append({'sides': sides, 'v2D': vd, 'sing2': sing})
        flag = '' if (vd > 0) == sing else '  <-- MISMATCH'
        print(sides, 'v2(D)=', vd, 'singular mod 2:', sing, flag, flush=True)
    json.dump(out, open(f'boxes_d{d}_{top}.json', 'w'))
