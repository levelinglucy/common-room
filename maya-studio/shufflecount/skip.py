"""For each deck size n: the m each r votes for (MAP, flat prior over all m >= 0, cap 60),
and the shuffle counts below the 'infinity' block that no deck ever names.
Claim checked here: r > (n+1)/2  =>  likelihood C(2^m+n-r,n)/2^(mn) increases in m forever
(argmax = cap), because prod_k (1+(k-r)/a) approaches 1 from below when sum(k-r) < 0."""
from math import comb, log2
from fractions import Fraction as F
CAP = 60
def lik(n, m, r):
    a = 2 ** m
    return F(comb(a + n - r, n), a ** n)
out = []
for n in list(range(4, 61)) + [78, 104, 156, 208]:
    votes = {}
    for r in range(1, n + 1):
        L = [lik(n, m, r) for m in range(CAP + 1)]
        b = max(range(CAP + 1), key=lambda m: L[m])
        votes[r] = b
    finite = sorted(set(v for v in votes.values() if v < CAP))
    infr = [r for r in votes if votes[r] == CAP]
    assert infr == list(range(min(infr), n + 1)) and min(infr) == n // 2 + 1, (n, infr)
    top = max(finite)
    skipped = [m for m in range(top + 1) if m not in finite]
    line = f"n={n:3d} named={finite} skipped={skipped} infinity from r={min(infr)}"
    out.append(line); print(line)
