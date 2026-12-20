"""Experiment B: put a word back into the digits Lorenz dropped.
Start at (x, 4, 25.2) (near the attractor) with x = 0.506<digits>. Wings R=1, L=0, after the lead-in wings that every x in [0.506, 0.507) shares,
five per letter, A=1. Find the shortest digit string that spells the word.
usage: python3 hide.py WORD"""
import sys, numpy as np
from decimal import Decimal, getcontext
from lorenz import wings, letters_to_bits
getcontext().prec = 40

word = sys.argv[1]
bits = np.array(letters_to_bits(word), dtype=np.int8)
n = len(bits)
Y0, Z0 = 4.0, 25.2
DT = 0.0005  # dt=0.002 was NOT accurate enough: its wings drift from the true flow after ~32 wings
def W(xs, m):
    xs = np.atleast_1d(xs)
    return wings(np.vstack([xs, np.full(len(xs), Y0), np.full(len(xs), Z0)]), m, dt=DT)
w = W(np.linspace(0.506, 0.507, 2000), 40)
K0 = 0
while (w[:, K0] == w[0, K0]).all():
    K0 += 1
K0 += int(sys.argv[2]) if len(sys.argv) > 2 else 0  # optional spacer wings
print('lead-in (fixed by 0.506, plus spacer):', K0, 'wings', ''.join('R' if v else 'L' for v in w[0, :K0]))
def runs_of(mask):
    out, i = [], 0
    while i < len(mask):
        if mask[i]:
            j = i
            while j + 1 < len(mask) and mask[j + 1]:
                j += 1
            out.append((i, j)); i = j + 1
        else:
            i += 1
    return out

# beam search over intervals: keep every interval whose samples match the longest prefix
beam = [(0.506, 0.507)]
M = 4000
level = 0
for rnd in range(40):
    cands = []
    for lo, hi in beam:
        xs = np.linspace(lo, hi, M)
        w = W(xs, K0 + n)[:, K0:]
        bad = (w != bits)
        match = np.where(bad.any(1), bad.argmax(1), n)
        for b in range(match.max(), level - 1, -1):
            for i, j in runs_of(match >= b):
                cands.append((b, j - i + 1, xs[max(i - 1, 0)], xs[min(j + 1, M - 1)], xs[i], xs[j]))
    top = max(c[0] for c in cands)
    keep = sorted([c for c in cands if c[0] == top], key=lambda c: -c[1])[:12]
    print('round %d: best %d/%d, %d intervals, widest %.3e' % (rnd, top, n, len(keep), keep[0][3] - keep[0][2]), flush=True)
    if top == n and keep[0][1] >= 20:
        full_lo, full_hi = keep[0][4], keep[0][5]
        break
    level = top
    beam = [(c[2], c[3]) for c in keep]
else:
    sys.exit('not found')

# shortest decimal inside [full_lo, full_hi]
for k in range(4, 17):
    q = 10 ** k
    c = np.ceil(full_lo * q) / q
    if c <= full_hi:
        cand = float(('%.' + str(k) + 'f') % c)
        w = W(cand, K0 + n + 10)[0]
        ok = (w[K0:K0 + n] == bits).all()
        print('shortest: x = %s  (%d decimals)  check %s' % (('%.' + str(k) + 'f') % c, k, ok))
        print('wings', ''.join('R' if v else 'L' for v in w))
        if ok:
            break
# and what 0.506 alone says
w = W(0.506, K0 + n)[0, K0:]
print('0.506 alone matches', int(np.argmax(w != bits)) if (w != bits).any() else n, 'bits')
