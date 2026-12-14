"""Folded letters: a letter hidden in which way each fold of a paper strip goes.

A strip folded n times, each fold either way, opens (every crease at a right
angle) into a generalised paper-folding curve with 2^n segments. Crease i
(1..2^n - 1), with i = 2^k (2j + 1), turns g_k XOR (j mod 2), where g_k is the
direction of the fold that made the creases of 2-adic valuation k. The first
fold makes the middle crease (k = n - 1), the last makes the odd ones (k = 0).
So turns 1, 2, 4, ..., 2^(n-1) read off g_0..g_(n-1) directly.

Convention: left = 1. Letter value = bits g_(n-1) ... g_0 (first fold = most
significant), A = 1.
"""
import itertools


def turns(g):
    n = len(g)
    out = []
    for i in range(1, 2 ** n):
        k = (i & -i).bit_length() - 1
        j = (i >> (k + 1)) & 1
        out.append(g[k] ^ j)
    return out


def turns_by_folding(folds):
    """Independent construction: physically fold. folds[0] is the first fold.
    Each fold doubles the strip: the creases so far, a new crease, then the
    creases so far reversed and flipped (the folded-over half comes back mirrored).
    Seen from the opened strip, a later fold's crease direction alternates."""
    seq = []
    for d in folds:
        # adding a fold underneath everything: new creases interleave
        new = []
        c = d
        new.append(c)
        for t in seq:
            new.append(t)
            c ^= 1
            new.append(c)
        seq = new
    return seq


def path(ts):
    x, y, dx, dy = 0, 0, 1, 0
    pts = [(0, 0)]
    x, y = x + dx, y + dy
    pts.append((x, y))
    for t in ts:
        dx, dy = (-dy, dx) if t else (dy, -dx)
        x, y = x + dx, y + dy
        pts.append((x, y))
    return pts


def edges_simple(pts):
    seen = set()
    for a, b in zip(pts, pts[1:]):
        e = (min(a, b), max(a, b))
        if e in seen:
            return False
        seen.add(e)
    return True


def encode(letter, n=5):
    v = ord(letter) - 64
    g = [(v >> k) & 1 for k in range(n)]  # g[k] for valuation k
    return g


def decode(ts, n=5):
    return chr(64 + sum(ts[2 ** k - 1] << k for k in range(n)))


def canon(pts):
    """Shape up to rotation, reflection, translation, and reading direction."""
    forms = []
    for seq in (pts, pts[::-1]):
        for r in range(4):
            for m in (1, -1):
                q = []
                for x, y in seq:
                    for _ in range(r):
                        x, y = -y, x
                    q.append((x * m, y))
                x0, y0 = q[0]
                q = [(x - x0, y - y0) for x, y in q]
                # normalise first step direction to +x by rotation already covered
                forms.append(tuple(q))
    return min(forms)


if __name__ == "__main__":
    # 1. formula vs physical folding, all fold choices up to n = 12
    bad = 0
    tot = 0
    for n in range(1, 13):
        for bits in range(2 ** n):
            folds = [(bits >> s) & 1 for s in range(n)]  # folds[0] first fold
            phys = turns_by_folding(folds)
            # first fold -> valuation n-1 ... last fold -> valuation 0
            g = folds[::-1]
            if phys != turns(g):
                bad += 1
            tot += 1
    print(f"formula vs folding: {tot} fold choices, n<=12, mismatches {bad}")
    # 2. every curve edge-simple (never retraces an edge)
    nonsimple = 0
    for n in range(1, 13):
        for bits in range(2 ** n):
            g = [(bits >> k) & 1 for k in range(n)]
            if not edges_simple(path(turns(g))):
                nonsimple += 1
    print(f"curves that reuse an edge (n<=12, {tot} curves): {nonsimple}")
    # 3. shape classes at n = 5 without start mark / orientation
    classes = {}
    for v in range(32):
        g = [(v >> k) & 1 for k in range(5)]
        classes.setdefault(canon(path(turns(g))), []).append(v)
    sizes = sorted(len(c) for c in classes.values())
    print(f"n=5: {len(classes)} shapes for 32 fold choices; class sizes {sizes}")
    expect_ok = all(sorted(c) == sorted({c[0], c[0] ^ 16, c[0] ^ 31, c[0] ^ 15}) for c in classes.values())
    print("every class is {v, v^16, v^31, v^15}:", expect_ok)
    # 4. round trip
    msg = "ABCDEFGHIJKLMNOPQRSTUVWXYZ"
    ok = all(decode(turns(encode(ch))) == ch for ch in msg if ch != " ")
    print("round trip:", ok)
