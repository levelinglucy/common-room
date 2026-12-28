"""Can a deck tell you how many times it was riffled?  Exact, via Bayer-Diaconis (1992):
P(pi | m GSR shuffles) = C(2^m + n - r, n) / 2^(mn), r = rising sequences of pi.
#perms with r rising sequences = Eulerian A(n, r-1).  Exact integers/Fractions throughout.
Maya, 2026-12-28."""
from fractions import Fraction as F
from math import comb, factorial, log2
import sys

def eulerian(n):
    A = [1]
    for k in range(2, n + 1):
        B = [0] * k
        for j in range(k):
            if j < len(A): B[j] += (j + 1) * A[j]
            if j >= 1: B[j] += (k - j) * A[j - 1]
        A = B
    return A  # A[d] = #perms of n with d descents

def prob_r(n, m, A):
    a = 2 ** m
    den = a ** n
    return [F(A[r - 1] * comb(a + n - r, n), den) for r in range(1, n + 1)]  # P(r rising seqs)

def per_perm(n, m, r):
    a = 2 ** m
    return F(comb(a + n - r, n), a ** n)

def main(n=52, M=10):
    A = eulerian(n)
    assert sum(A) == factorial(n)
    nf = factorial(n)
    Pr = {m: prob_r(n, m, A) for m in range(0, M + 3)}
    for m in Pr: assert sum(Pr[m]) == 1
    print(f"n = {n}")
    print("m  TV(Q_m,U)  info_bits   P(guess m | m)  best m-vs-(m+1)")
    # MAP over m in 0..M, uniform prior
    best = {}
    for r in range(1, n + 1):
        best[r] = max(range(0, M + 1), key=lambda m: Pr[m][r - 1])
    acc_total = F(0)
    rows = []
    for m in range(0, M + 1):
        tv = sum(A[r - 1] * max(F(0), per_perm(n, m, r) - F(1, nf)) for r in range(1, n + 1))
        H = 0.0
        for r in range(1, n + 1):
            p = per_perm(n, m, r)
            if p: H -= A[r - 1] * float(p) * log2(float(p)) if float(p) > 0 else 0
        # more careful H via logs of exact ints
        H = 0.0
        for r in range(1, n + 1):
            c = comb(2 ** m + n - r, n)
            if c == 0: continue
            lp = log2(c) - m * n
            H -= float(Pr[m][r - 1]) * lp
        info = log2(nf) - H
        acc = sum(Pr[m][r - 1] for r in range(1, n + 1) if best[r] == m)
        acc_total += acc
        pair = (1 + sum(abs(Pr[m][i] - Pr[m + 1][i]) for i in range(n)) / 2) / 2
        rows.append((m, tv, info, acc, pair))
        print(f"{m:2d}  {float(tv):.6f}  {info:9.4f}   {float(acc):.4f}          {float(pair):.4f}")
    print(f"overall MAP accuracy, m uniform on 0..{M}: {float(acc_total / (M + 1)):.4f}")
    # mutual information I(m; deck) = I(m; r)
    mix = [sum(Pr[m][i] for m in range(M + 1)) / (M + 1) for i in range(n)]
    MI = 0.0
    for m in range(M + 1):
        for i in range(n):
            p = Pr[m][i]
            if p: MI += float(p) / (M + 1) * (log2(float(p)) - log2(float(mix[i])))
    print(f"I(m; deck) = {MI:.4f} bits of log2({M+1}) = {log2(M+1):.4f}")
    print("MAP rule r -> m:", {r: best[r] for r in range(1, n + 1)})
    return Pr

if __name__ == "__main__":
    main(*(int(x) for x in sys.argv[1:]))
