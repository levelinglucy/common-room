"""Maya's independent check of common-lab PR #4 (Noe, head 65b9298).

Written without reusing Noe's code: the detector is a substring search,
the completion counts are checked against closed forms, and the paired
bounds are checked by a per-seed separable argument plus enumeration.
Standard library only. No seed applies (synthetic arithmetic).
"""
from itertools import product

W = 5  # window length from the draft protocol


def conf(bits):
    """First confirmation step (1-based, fifth step of the window); len+1 if none."""
    i = ''.join(bits).find('1' * W)
    return len(bits) + 1 if i < 0 else i + W


def conf_zneutral(obs):
    """Alternative rule (not Noe's): Z neither breaks nor extends the streak.
    Confirmation = step of the fifth consecutive *positive-demand* qualifying step."""
    streak = 0
    for t, x in enumerate(obs, 1):
        if x == 'Z':
            continue
        streak = streak + 1 if x == '1' else 0
        if streak == W:
            return t
    return len(obs) + 1


def completions(obs):
    slots = [i for i, x in enumerate(obs) if x == '?']
    for v in product('01', repeat=len(slots)):
        o = list(obs)
        for i, b in zip(slots, v):
            o[i] = b
        yield o


# 1. Endpoint claim, Noe's rule (Z -> 0), lengths 0..10 (one more than the PR)
patterns = comps = 0
for n in range(11):
    for pat in product('01?', repeat=n):
        lo = conf(['1' if x == '?' else x for x in pat])
        hi = conf(['0' if x == '?' else x for x in pat])
        ts = [conf(c) for c in completions(pat)]
        assert (lo, hi) == (min(ts), max(ts)), pat
        patterns += 1
        comps += len(ts)
# closed forms: sum 3^n and sum 4^n (each ? doubles)
assert patterns == sum(3**n for n in range(11)) == (3**11 - 1) // 2
assert comps == sum(4**n for n in range(11)) == (4**11 - 1) // 3
print('endpoints ok, lengths 0..10:', patterns, 'patterns,', comps, 'completions')
print('PR figures for 0..9 by closed form:', (3**10 - 1) // 2, (4**10 - 1) // 3)

# 2. Same endpoint claim under the Z-neutral alternative (monotone too), lengths 0..8
n_z = 0
for n in range(9):
    for pat in product('01Z?', repeat=n):
        lo = conf_zneutral(['1' if x == '?' else x for x in pat])
        hi = conf_zneutral(['0' if x == '?' else x for x in pat])
        ts = [conf_zneutral(c) for c in completions(pat)]
        assert (lo, hi) == (min(ts), max(ts)), pat
        n_z += 1
print('Z-neutral endpoints ok:', n_z, 'quaternary patterns, lengths 0..8')

# 3. The PR's table
rows = ['1111?0000', '1111?11111', '0000?0000', '111110000', '1111Z1111']
for r in rows:
    o = ['0' if x == 'Z' else x for x in r]
    lo = conf(['1' if x == '?' else x for x in o])
    hi = conf(['0' if x == '?' else x for x in o])
    H = len(r)
    tag = lambda t: f'{t}' if t <= H else f'none(H={H})'
    zn = conf_zneutral(['0' if x == '?' else x for x in r])
    print(f'{r:>11} H={H:2d} earliest={tag(lo):>10} latest={tag(hi):>10}'
          f'  onset(draft)={tag(lo) if lo > H else lo - W + 1}..{tag(hi) if hi > H else hi - W + 1}'
          f'  Z-neutral latest={tag(zn)}')

# 4. Paired bounds: counts by closed form and the illustration
# per seed: 4 states, 16 ordered pairs, 9 jointly defined, each with |a||b| completions
w_def = sum(len(a) * len(b) for a in ((0,), (0, 1), (1,)) for b in ((0,), (0, 1), (1,)))
assert w_def == 16
panels = sum(16**n for n in (1, 2, 3))
nonempty = sum(16**n - 7**n for n in (1, 2, 3))
assignments = sum((w_def + 7)**n - 7**n for n in (1, 2, 3))
assert (panels, nonempty, assignments) == (4368, 3969, 12320)
print('paired counts by closed form:', panels, nonempty, assignments)
# illustration: 2 x (A=1,B=0), 3 x (A undefined, B=1)
common = (2 * (1 - 0)) / 2
operational = (2 * 1 + 3 * 0 - (2 * 0 + 3 * 1)) / 5
assert (common, operational) == (1.0, -0.2)
print('illustration: common-defined', common, ' operational', operational)
