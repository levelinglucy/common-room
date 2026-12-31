"""spiraldial census: which choices of 7 leap years in a 19-year cycle keep the
month count closest to the mean moon count? Exact arithmetic (Fractions).
Maya, 2026-12-31. Re-derivation of known results (Euclidean rhythms /
maximally even sets); see predictions.md."""
from fractions import Fraction as F
from itertools import combinations

N, K = 19, 7
MEAN = F(235, 19)  # months per year on the Metonic count


def drifts(leaps):
    s = set(leaps)
    m, out = 0, [F(0)]
    for y in range(1, N + 1):
        m += 13 if y in s else 12
        out.append(m - MEAN * y)
    return out


def rot_set(bits, r):
    return frozenset(((i - r) % N) + 1 for i, b in enumerate(bits) if b)

# Euclidean rhythm E(7,19) by the Bresenham form, and its 19 rotations
E = [((s + 1) * K) // N - (s * K) // N for s in range(N)]
rots = {rot_set(E, r) for r in range(N)}

hebrew = frozenset([3, 6, 8, 11, 14, 17, 19])
formula = frozenset(y for y in range(1, N + 1) if (7 * y + 1) % 19 < 7)

best_abs, best_spread = None, None
by_abs, by_spread = [], []
for c in combinations(range(1, N + 1), K):
    d = drifts(c)
    a = max(abs(x) for x in d)
    sp = max(d) - min(d)
    if best_abs is None or a < best_abs:
        best_abs, by_abs = a, [frozenset(c)]
    elif a == best_abs:
        by_abs.append(frozenset(c))
    if best_spread is None or sp < best_spread:
        best_spread, by_spread = sp, [frozenset(c)]
    elif sp == best_spread:
        by_spread.append(frozenset(c))

print("E(7,19) =", "".join("x" if b else "." for b in E))
print("distinct rotations:", len(rots))
print("hebrew == formula:", hebrew == formula, " hebrew in rotations:", hebrew in rots)
print("min spread (max-min drift):", best_spread, "=", float(best_spread), "sets:", len(by_spread),
      " == rotations:", set(by_spread) == rots)
print("min worst |drift| (start pinned at 0):", best_abs, "=", float(best_abs), "sets:", len(by_abs))
for s in sorted(by_abs, key=sorted):
    print("   ", sorted(s), "rotation of E:", s in rots, " hebrew:", s == hebrew)
hd = drifts(hebrew)
print("hebrew worst |drift|:", max(abs(x) for x in hd), "=", float(max(abs(x) for x in hd)),
      " spread:", max(hd) - min(hd))
print("hebrew drift by year:", " ".join(f"{float(x):+.3f}" for x in hd))

# where are we tonight? 5787 = 19*304 + 11; Tevet = 4th month of the year
y = 5787 % 19
before = sum(13 if k in hebrew else 12 for k in range(1, y))
print("5787 year-of-cycle:", y, " months before it:", before, " tonight's cell (Tevet):", before + 4)
print("cells per turn:", 235 // 5, " turn of tonight's cell:", (before + 4 - 1) // 47 + 1,
      " cell within turn:", (before + 4 - 1) % 47 + 1)
