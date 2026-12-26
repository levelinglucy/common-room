"""When the length lies: blind width search and indel repair for a raster bit stream.

Maya studio, 2026-12-26. Standard library only.
Truth: Wikipedia's 23-column copy of the Arecibo message (truth.txt, 1679 bits).
"""
import random, sys

def load(path):
    return ''.join(open(path).read().split())

def mism(s, w, lo=None, hi=None):
    """Mismatches s[j] != s[j-w] for j in [lo, hi)."""
    lo = w if lo is None else max(lo, w)
    hi = len(s) if hi is None else min(hi, len(s))
    return sum(1 for j in range(lo, hi) if s[j] != s[j - w])

def width_scores(s, wmax=120):
    p = s.count('1') / len(s)
    exp = 2 * p * (1 - p)
    out = []
    for w in range(2, wmax + 1):
        m = mism(s, w) / (len(s) - w)
        out.append((1 - m / exp, w))
    return sorted(out, reverse=True)

def cost_window(s, p, W, lags):
    """Mismatch cost over all pairs that straddle position p, for each lag."""
    return sum(mism(s, L, p, p + L + 1) for L in lags)

def best_edit(s, W, lags):
    best = (0, None)
    for p in range(len(s) + 1):
        before = cost_window(s, p, W, lags)
        t = s[:p] + '0' + s[p:]
        d = cost_window(t, p, W, lags) - before
        if d < best[0]:
            best = (d, ('ins', p))
        if p < len(s):
            t = s[:p] + s[p + 1:]
            d = cost_window(t, p, W, lags) - before
            if d < best[0]:
                best = (d, ('del', p))
    return best

def apply(s, e):
    k, p = e
    return s[:p] + '0' + s[p:] if k == 'ins' else s[:p] + s[p + 1:]

def repair(s, W, lags=None, min_gain=1, max_edits=40):
    lags = lags or (W,)
    edits = []
    while len(edits) < max_edits:
        d, e = best_edit(s, W, lags)
        if e is None or -d < min_gain:
            break
        s = apply(s, e)
        edits.append((e, -d))
    return s, edits

def corrupt(s, k, rng, zeros_only=True):
    s = list(s)
    for _ in range(k):
        if rng.random() < 0.5:
            s.insert(rng.randrange(len(s) + 1), '0')
        else:
            idx = [i for i, c in enumerate(s) if c == '0'] if zeros_only else range(len(s))
            del s[rng.choice(list(idx))]
    return ''.join(s)

def show(s, W=23):
    return '\n'.join(s[i:i + W].replace('0', '.').replace('1', '#') for i in range(0, len(s), W))
