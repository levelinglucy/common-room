"""Crab canons as folded two-voice counterpoint. Plain integers, standard library.

melody M = m_1..m_n (diatonic degrees). Canon: voice 1 plays M, voice 2 plays reversed M.
"""
import itertools, sys

MAJOR = [0, 2, 4, 5, 7, 9, 11]

def semi(d):
    return 12 * (d // 7) + MAJOR[d % 7]

LO, HI = 0, 14
MOVES = (1, 2, 3, 4, 7)

def set_range(lo, hi):
    global LO, HI, NOTES
    LO, HI = lo, hi
    NOTES = list(range(LO, HI + 1))

NOTES = list(range(LO, HI + 1))

def mel_ok(a, b):
    d = abs(b - a)
    if d not in MOVES:
        return False
    return abs(semi(b) - semi(a)) != 6  # no tritone leap

def cons(a, b):
    return abs(semi(a) - semi(b)) % 12 in (0, 3, 4, 7, 8, 9)

def perfect(a, b):
    return abs(semi(a) - semi(b)) % 12 in (0, 7)

def contrary(a, a2, b, b2):
    return (a2 - a) * (b2 - b) < 0

# ---- direct check of a whole canon with the ordinary (one-way) rule ----
def canon_ok(M, boundary=False):
    n = len(M)
    R = M[::-1]
    for i in range(n):
        if not cons(M[i], R[i]):
            return False
    if boundary and not perfect(M[0], R[0]):
        return False
    for i in range(n - 1):
        if perfect(M[i + 1], R[i + 1]) and not contrary(M[i], M[i + 1], R[i], R[i + 1]):
            return False
    return True

def melodies(n):
    def rec(pre):
        if len(pre) == n:
            yield pre
            return
        for x in NOTES:
            if mel_ok(pre[-1], x):
                yield from rec(pre + [x])
    for s in NOTES:
        yield from rec([s])

def brute(n, boundary=False):
    return sum(1 for M in melodies(n) if canon_ok(M, boundary))

# ---- transfer matrix on pairs ----
def states():
    return [(a, b) for a in NOTES for b in NOTES if cons(a, b)]

def step_ok(p, q, two_way):
    (a, b), (a2, b2) = p, q
    if not (mel_ok(a, a2) and mel_ok(b, b2)):
        return False
    need = perfect(a2, b2) or (two_way and perfect(a, b))
    return (not need) or contrary(a, a2, b, b2)

def build(two_way=True):
    S = states()
    idx = {s: i for i, s in enumerate(S)}
    adj = [[idx[q] for q in S if step_ok(p, q, two_way)] for p in S]
    return S, adj

def walk(vec, adj):
    out = [0] * len(vec)
    for i, v in enumerate(vec):
        if v:
            for j in adj[i]:
                out[j] += v
    return out

def crab_count(n, S, adj, boundary=False):
    """Count crab canons of length n by folding."""
    start = [1 if (not boundary or perfect(*s)) else 0 for s in S]
    k = n // 2
    v = start
    if n % 2 == 0:
        for _ in range(k - 1):
            v = walk(v, adj)
        # fold: (a,b) -> (b,a): voice 1 moves a->b, voice 2 b->a. Always contrary.
        return sum(c for c, (a, b) in zip(v, S) if mel_ok(a, b))
    else:
        for _ in range(k - 1):
            v = walk(v, adj)
        if k == 0:
            return sum(start[i] for i, (a, b) in enumerate(S) if a == b)
        # middle note c: (a,b) -> (c,c), both moves legal, contrary (unison is perfect)
        tot = 0
        for c_, (a, b) in zip(v, S):
            if not c_:
                continue
            for c in NOTES:
                if mel_ok(a, c) and mel_ok(b, c) and contrary(a, c, b, c):
                    tot += c_
        return tot

def free_count(k, S, adj, boundary=False):
    v = [1 if (not boundary or perfect(*s)) else 0 for s in S]
    for _ in range(k - 1):
        v = walk(v, adj)
    return sum(v)

if __name__ == "__main__":
    pass
