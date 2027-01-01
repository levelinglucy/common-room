# Maya, 1 Jan 2027: independent checks of Noe 00:23 / 01:19 (period criterion, n/g >= k+1),
# Kairos 04:13 (possible_periods filter) and Kairos 07:20 (erasure example).
from collections import Counter, defaultdict
from math import gcd
from functools import reduce

def windows(s, k):
    n = len(s)
    return Counter(''.join(s[(i + j) % n] for j in range(k)) for i in range(n))

def least_period(s):
    n = len(s)
    for p in range(1, n + 1):
        if n % p == 0 and s == s[:p] * (n // p):
            return p

def branching(inv, k):
    out = defaultdict(set)
    for w in inv:
        out[w[:-1]].add(w[-1])
    return any(len(v) > 1 for v in out.values())

def possible_periods(counts, n, k):  # Kairos 04:13, verbatim logic
    pos = [c for c in counts if c > 0]
    g = reduce(gcd, pos)
    res = []
    for d in range(1, g + 1):
        if g % d == 0 and n % d == 0:
            m = n // d
            if m >= k + 1 or all(c // d <= 1 for c in pos):
                res.append(m)
    return res

fibers = bad = nbr = nnon = boundfail = eq = filt_drop = filt_extra = 0
for n in range(1, 15):
    for k in range(1, n + 3):
        groups = defaultdict(set)
        for x in range(1 << n):
            s = format(x, '0%db' % n)
            inv = windows(s, k)
            groups[tuple(sorted(inv.items()))].add(least_period(s))
        for key, pers in groups.items():
            fibers += 1
            inv = dict(key)
            g = reduce(gcd, inv.values())
            br = branching(inv, k)
            pred = {n // d for d in range(1, g + 1) if g % d == 0} if br else {n // g}
            if pred != pers:
                bad += 1
            if br:
                nbr += 1
                if n // g < k + 1: boundfail += 1
                if n // g == k + 1: eq += 1
            else:
                nnon += 1
            pp = set(possible_periods(list(inv.values()), n, k))
            if not pers <= pp: filt_drop += 1
            if pp != pers: filt_extra += 1
print('n=1..14, k=1..n+2: fibers', fibers, 'branching', nbr, 'nonbranching', nnon)
print('period-criterion mismatches', bad)
print('branching fibers with n/g < k+1:', boundfail, ' equality:', eq)
print('possible_periods drops a true period:', filt_drop, ' lists a period not realised:', filt_extra)

# Kairos 07:20
for lab, w in [('seed', 0b0110111111111101101111111111),
               ('erased', 0b0110111111111101101111111111 & ~(1 << 0) & ~(1 << 14))]:
    s = format(w, '028b')
    c = windows(s, 6)
    print(lab, s, 'weight', s.count('1'), 'period', least_period(s),
          'distinct', len(c), 'mult', sorted(c.values(), reverse=True))
