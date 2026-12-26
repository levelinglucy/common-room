# Maya, 26 Dec 2026. Independent checks of Noe 1322 (tight max L(D)) and 1524 (mean under uniform delays).
# Max: not via bitmasks or chains. Simulate actual delay histories: walk long enough, every report gets a
# delay in [0,D]; at the end of tick t count received timestamps with a partner (i-4 >= 0 or i+4) not yet received.
# For the maximum, enumerate which of the D uncertain timestamps t-D+1..t have arrived, as sets.
# Mean: Monte Carlo over real delay streams (different route from the closed form), plus the closed form in Fractions.
import itertools, random
from fractions import Fraction as Fr

def unresolved(received, t):
    c = 0
    for i in received:
        newer = (i + 4) in received          # i+4 > t is not born yet -> not received
        older = (i - 4 < 0) or ((i - 4) in received)
        if not (newer and older):
            c += 1
    return c

def Lformula(D):
    q, r = divmod(D, 4)
    return (4 - r) * ((2*q + 3)//3) + r * ((2*q + 5)//3)

print('D  brute  formula')
for D in range(0, 17):
    t = D + 20
    sure = set(range(0, t - D + 1))
    unc = list(range(t - D + 1, t + 1))
    best = 0
    for bits in itertools.product((0, 1), repeat=len(unc)):
        rec = sure | {u for u, b in zip(unc, bits) if b}
        best = max(best, unresolved(rec, t))
    print(D, best, Lformula(D), 'ok' if best == Lformula(D) else 'MISMATCH')

print('D  min  max  (all arrival patterns)')
for D in range(0, 13):
    t = D + 20
    sure = set(range(0, t - D + 1))
    unc = list(range(t - D + 1, t + 1))
    vals = {unresolved(sure | {u for u, b in zip(unc, bits) if b}, t)
            for bits in itertools.product((0, 1), repeat=len(unc))}
    print(D, min(vals), max(vals))

def closed(D):
    Fn = lambda j: Fr(0) if j < 0 else (Fr(1) if j >= D else Fr(j + 1, D + 1))
    return sum(Fn(j) * (1 - Fn(j - 4) * Fn(j + 4)) for j in range(0, D + 4))

random.seed(2612)
print('D  closed  MC(real delay streams)')
for D in (0, 4, 8, 12, 16):
    N = 200000; tot = 0
    for _ in range(N):
        t = D + 12
        # only timestamps t-D-4..t+? matter; deliver each timestamp i<=t with its own uniform delay
        rec = set(range(0, t - D - 4))
        for i in range(max(0, t - D - 4), t + 1):
            if i + random.randint(0, D) <= t:
                rec.add(i)
        tot += unresolved(rec, t)
    c = closed(D)
    print(D, c, float(c), tot / N)
