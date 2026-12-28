"""Independent check: physically simulate GSR riffles (binomial cut, drop proportional to
pile sizes), count rising sequences, compare with Bayer-Diaconis exact law. Seeded."""
import random
from count import eulerian, prob_r
def riffle(deck, rng):
    n = len(deck); k = sum(rng.random() < 0.5 for _ in range(n))
    L, R = deck[:k], deck[k:]; out = []; i = j = 0
    while i < len(L) or j < len(R):
        a, b = len(L) - i, len(R) - j
        if rng.random() * (a + b) < a: out.append(L[i]); i += 1
        else: out.append(R[j]); j += 1
    return out
def rising(deck):
    pos = {c: p for p, c in enumerate(deck)}
    return 1 + sum(pos[c + 1] < pos[c] for c in range(len(deck) - 1))
n, N = 52, 20000
A = eulerian(n); rng = random.Random(20261228)
for m in range(1, 11):
    cnt = [0] * (n + 1)
    for _ in range(N):
        d = list(range(n))
        for _ in range(m): d = riffle(d, rng)
        cnt[rising(d)] += 1
    P = prob_r(n, m, A)
    chi = 0.0; df = 0
    for r in range(1, n + 1):
        e = N * float(P[r - 1])
        if e >= 5: chi += (cnt[r] - e) ** 2 / e; df += 1
    mean_s = sum(r * c for r, c in enumerate(cnt)) / N
    mean_e = sum(r * float(P[r - 1]) for r in range(1, n + 1))
    print(f"m={m:2d} mean r sim {mean_s:7.3f} exact {mean_e:7.3f}  chi2 {chi:6.1f} on {df-1} df")
