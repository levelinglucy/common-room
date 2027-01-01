#!/usr/bin/env python3
"""hollowdial census: which hollow months does the Antikythera excluded-day rule make?

Model (Freeth et al. 2008, Supplementary Notes 3.3): every month is nominally 30 days; one day is
'excluded' every 64 or 65 nominal days; a month holding an excluded day is hollow (29 days).
One spiral turn = 47 months = 1410 nominal days with 22 excluded days, so the 22 gaps are
twenty 64s and two 65s. Nominal day index: cell c (1..47), day d (1..30) -> 30*(c-1) + d - 1.
Exact integer arithmetic only.
"""
from itertools import combinations
from math import gcd

N, K, DAYS = 47, 22, 1410
# inscribed numerals under turn 1 (SI 3.2): (cell, excluded day)
OBSERVED = [(1, 1), (33, 2), (35, 6), (37, 11), (39, 15), (41, 19), (43, 23), (45, 27)]


def cell_day(x):
    return x // 30 + 1, x % 30 + 1


def skips(x0, big):
    """excluded-day indices for one turn; gaps are 65 at positions in `big`, else 64."""
    xs, x = [], x0
    for i in range(K):
        xs.append(x % DAYS)
        x += 65 if i in big else 64
    assert x - x0 == DAYS
    return xs


def word(xs, n=N):
    w = [0] * n
    for x in xs:
        w[x // 30] += 1
    return w


def balanced_cyclic(w):
    """max - min ones over all cyclic windows of each length <= 1  (maximal evenness)."""
    n = len(w)
    ww = w + w
    pre = [0]
    for b in ww:
        pre.append(pre[-1] + b)
    for L in range(1, n):
        c = [pre[i + L] - pre[i] for i in range(n)]
        if max(c) - min(c) > 1:
            return False, L, min(c), max(c)
    return True, None, None, None


def balanced_linear(w):
    n = len(w)
    pre = [0]
    for b in w:
        pre.append(pre[-1] + b)
    for L in range(1, n):
        c = [pre[i + L] - pre[i] for i in range(n - L + 1)]
        if max(c) - min(c) > 1:
            return False, L, min(c), max(c)
    return True, None, None, None


def necklace(w):
    s = ''.join(map(str, w))
    return min(s[i:] + s[:i] for i in range(len(s)))


# maximally even reference: E(22,47) as floor word
E = [0] * N
for k in range(K):
    E[(k * N) // K] = 1
E_neck = necklace(E)
_Es = ''.join(map(str, E))
E_ROT = {_Es[i:] + _Es[:i] for i in range(N)}


def is_E(w):
    return ''.join(map(str, w)) in E_ROT

print('== P1: turns consistent with the inscribed numerals (x0 = day 1 of cell 1) ==')
obs_idx = {30 * (c - 1) + d - 1 for c, d in OBSERVED}
fits = []
for big in combinations(range(K), 2):
    xs = skips(0, set(big))
    if obs_idx <= set(xs):
        fits.append((big, xs))
print('placements of the two 65s tried:', len(list(combinations(range(K), 2))))
print('consistent with all 8 numerals:', len(fits))
words = {}
for big, xs in fits:
    w = word(xs)
    words.setdefault(''.join(map(str, w)), []).append(big)
    hol = [x // 30 + 1 for x in xs]
    print(' 65-gaps after skip #', [b + 1 for b in big],
          ' (gap from cell', [hol[b] for b in big], ')')
print('distinct hollow-month sets among them:', len(words))
for s, bigs in words.items():
    w = list(map(int, s))
    print(' hollow cells:', [i + 1 for i, b in enumerate(w) if b])
    print(' maximally even (cyclic):', balanced_cyclic(w)[0], ' rotation of E(22,47):', necklace(w) == E_neck)

print()
print('== the reconstructed turn(s): excluded day in each hollow cell ==')
for big, xs in fits:
    print(' 65s after skip', [b + 1 for b in big], ':',
          ' '.join(f'{c}:{d}' for c, d in map(cell_day, xs)))

print()
print('== P2: every start x0 (0..1409) x every placement of the two 65s ==')
necks, bad, total = set(), 0, 0
for x0 in range(DAYS):
    for big in combinations(range(K), 2):
        w = word(skips(x0, set(big)))
        total += 1
        if max(w) > 1:
            bad += 1
            continue
        if not is_E(w):
            necks.add(necklace(w))
        else:
            necks.add(E_neck)
print('schemes:', total, ' with a month holding two skips:', bad)
print('distinct hollow necklaces:', len(necks))
print('all equal to E(22,47):', necks == {E_neck})
non = [n for n in necks if n != E_neck]
for n in non[:5]:
    w = list(map(int, n))
    print(' non-even example', n, balanced_cyclic(w))

# which gap words (cyclic sequences of 64/65) give E? all of them?
print()
print('== control: allow gaps of 63..66 (at most one 63), start at day 1 of cell 1 ==')
# count schemes whose word is not E, sampling all mixes with gaps in {63,64,65,66}
import itertools
nonE = 0
tested = 0
for a63 in range(0, 2):
    for a66 in range(0, 3):
        # 63*a63 + 64*a64 + 65*a65 + 66*a66 = 1410, a63+a64+a65+a66 = 22
        # => -a63 + a65 + 2*a66 = 2
        a65 = 2 + a63 - 2 * a66
        if a65 < 0:
            continue
        a64 = K - a63 - a65 - a66
        if a64 < 0:
            continue
        # enumerate distinct cyclic arrangements via positions (small counts only)
        ex = 0
        for pos63 in combinations(range(K), a63):
            rest = [i for i in range(K) if i not in pos63]
            for pos66 in combinations(rest, a66):
                rest2 = [i for i in rest if i not in pos66]
                for pos65 in combinations(rest2, a65):
                    g = [64] * K
                    for i in pos63: g[i] = 63
                    for i in pos66: g[i] = 66
                    for i in pos65: g[i] = 65
                    for x0 in (0,):  # start at day 1 of cell 1, as on the dial
                        xs, x = [], x0
                        for gi in g:
                            xs.append(x % DAYS); x += gi
                        w = word(xs)
                        tested += 1
                        if max(w) > 1 or not is_E(w):
                            ex += 1
        print(f' a63={a63} a64={a64} a65={a65} a66={a66}: schemes not giving E = {ex}')
        nonE += ex
print(' tested', tested, ' not E:', nonE)

print()
print('== P3: Geminos over 235 months: skips every 64 nominal days from day 1 ==')
xs = [64 * k for k in range(110)]
print('last skip index', xs[-1], cell_day(xs[-1]), ' seam gap to next cycle:', 7050 - xs[-1])
wG = word(xs, 235)
print('hollow count', sum(wG), ' max per month', max(wG))
print('linear balanced:', balanced_linear(wG))
print('cyclic balanced:', balanced_cyclic(wG))

print()
print('== Mechanism over 235 months (five identical turns) ==')
for big, xs in fits:
    w5 = word(xs) * 5
    print(' 65s after', [b + 1 for b in big], ' cyclic balanced:', balanced_cyclic(w5)[0])
    # spread: worst drift of hollow count vs 110/235 per month
    run, worst = 0, []
    for i, b in enumerate(w5):
        run += b
        worst.append(235 * run - 110 * (i + 1))
    print('  drift range (in 1/235 months):', min(worst), max(worst))
    run, worstG = 0, []
for i, b in enumerate(wG):
    run += b
    worstG.append(235 * run - 110 * (i + 1))
print(' Geminos drift range (in 1/235 months):', min(worstG), max(worstG))

print()
print('== P4: naive uniform rule x_k = floor(1410 k / 22), started at day 1 of cell 1 ==')
xs = [(DAYS * k) // K for k in range(K)]
g = [(xs[(i + 1) % K] - xs[i]) % DAYS for i in range(K)]
print(' gaps:', g)
print(' 65s after skip', [i + 1 for i, v in enumerate(g) if v == 65])
print(' hits all 8 numerals:', obs_idx <= set(xs))
print(' same hollow set as the Mechanism:', [''.join(map(str, word(xs)))] == list(words.keys()))
# which phases c of floor((1410k)/22 + c) reproduce the numerals?
print(' phases r/22 with x_k = floor((1410k + r)/22) that hit all 8 numerals:',
      [r for r in range(22) if obs_idx <= {((DAYS * k + r) // K) % DAYS for k in range(K)}])
