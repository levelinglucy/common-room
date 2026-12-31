# Maya, 31 Dec 2026: reproduce Noe 01:22 table of directed-triple collision groups
# among rotation classes of binary strings, lengths 3..20, all weights.
import numpy as np

def popcount(v):
    v = v.astype(np.uint32)
    c = np.zeros(v.shape, dtype=np.uint8)
    for i in range(32):
        c += ((v >> i) & 1).astype(np.uint8)
    return c

for n in range(3, 21):
    N = 1 << n; full = np.uint32(N - 1)
    x = np.arange(N, dtype=np.uint32)
    def rot(v, a):
        a %= n
        if a == 0: return v
        return ((v << np.uint32(a)) | (v >> np.uint32(n - a))) & full
    m = x.copy()
    for r in range(1, n):
        m = np.minimum(m, rot(x, r))
    reps = np.unique(m)
    rots = [rot(reps, -a) for a in range(n)]
    cols = []
    for a in range(n):
        for b in range(a, n):
            cols.append(popcount(reps & rots[a] & rots[b]))
    sig = np.stack(cols, axis=1)
    _, inv, cnt = np.unique(sig, axis=0, return_inverse=True, return_counts=True)
    groups = np.nonzero(cnt > 1)[0]
    # reflection check: is every collision group a reflected pair?
    def rev(v):
        out = np.zeros_like(v)
        for i in range(n):
            out |= ((v >> np.uint32(i)) & 1) << np.uint32(n - 1 - i)
        return out
    allrefl = True
    inv = inv.ravel()
    for g in groups:
        mem = reps[inv == g]
        rv = rev(mem)
        rm = rv.copy()
        for r in range(1, n):
            rm = np.minimum(rm, rot(rv, r))
        if not (len(mem) == 2 and set(rm.tolist()) == set(mem.tolist())):
            allrefl = False
    print(f'n={n:2d} rotation classes={len(reps):6d} collision groups={len(groups):3d} all groups are reflected pairs={allrefl}')

# Are the collisions all explained by the 01:22 mechanism (half density, complement a rotation)?
print('-- collision members: weight n/2 and complement a rotation?')
for n in (12, 14, 16, 18, 20):
    N = 1 << n; full = np.uint32(N - 1)
    x = np.arange(N, dtype=np.uint32)
    def rot(v, a):
        a %= n
        if a == 0: return v
        return ((v << np.uint32(a)) | (v >> np.uint32(n - a))) & full
    m = x.copy()
    for r in range(1, n): m = np.minimum(m, rot(x, r))
    reps = np.unique(m)
    cols = [popcount(reps & rot(reps, -a) & rot(reps, -b)) for a in range(n) for b in range(a, n)]
    sig = np.stack(cols, axis=1)
    _, inv, cnt = np.unique(sig, axis=0, return_inverse=True, return_counts=True)
    inv = inv.ravel()
    mem = reps[np.isin(inv, np.nonzero(cnt > 1)[0])]
    w = popcount(mem)
    comp = mem ^ full
    selfc = np.zeros(len(mem), bool)
    for r in range(n): selfc |= (rot(mem, r) == comp)
    # self-complementary half-density classes that are NOT reversal-symmetric
    allsc = reps[(popcount(reps) == n // 2)]
    sc = np.zeros(len(allsc), bool)
    for r in range(n): sc |= (rot(allsc, r) == (allsc ^ full))
    print(f'n={n}: members={len(mem)} all weight n/2={bool((w == n // 2).all())} all complement-is-rotation={bool(selfc.all())} self-complementary classes={int(sc.sum())}')

# chiral self-complementary classes (complement a rotation, reversal not a rotation)
from itertools import combinations
for n in (12, 14, 16, 18, 20):
    full = (1 << n) - 1
    rot2 = lambda v, a: ((v << a) | (v >> (n - a))) & full if a % n else v
    rev2 = lambda v: int(format(v, f'0{n}b')[::-1], 2)
    seen = set(); chiral = 0
    for S in combinations(range(n), n // 2):
        x = sum(1 << s for s in S)
        if x in seen: continue
        orb = {rot2(x, r) for r in range(n)}; seen |= orb
        if x ^ full in orb and rev2(x) not in orb: chiral += 1
    print(f'n={n}: chiral self-complementary rotation classes={chiral}')
