"""Audioactive chemistry from one rule. Plain Python, no tables typed in.

Rule: a string LR (no run straddling the cut) splits as L|R forever iff the
last digit of L (which never changes under look-and-say) never equals the
first digit of D^k(R) for any k >= 0. The first digit of D^k(R) is tracked
exactly from a prefix of R: after each step the last run of the prefix's
derivative may be incomplete, so the final two digits are dropped.
"""
from itertools import groupby, product
from functools import lru_cache
import sys

K = 60      # steps of the first-digit check
CAP = 120   # prefix length kept

def D(s):
    return ''.join(str(len(list(g))) + c for c, g in groupby(s))

def first_digits(R):
    out = [R[0]]
    p = R[:CAP]
    exact = len(R) <= CAP   # whole string known
    for _ in range(K):
        q = D(p)
        if not exact:
            q = q[:-2]
        if not q:
            return None   # ran out of known prefix
        if len(q) > CAP:
            q = q[:CAP]; exact = False
        p = q
        out.append(p[0])
    return out

@lru_cache(maxsize=None)
def can_split(a, R):
    fd = first_digits(R)
    if fd is None:
        raise RuntimeError('prefix exhausted ' + R)
    return a not in fd

@lru_cache(maxsize=None)
def pieces(s):
    """finest splitting of s"""
    cuts = [0]
    for i in range(1, len(s)):
        if s[i-1] != s[i] and can_split(s[i-1], s[i:i+CAP]):
            cuts.append(i)
    cuts.append(len(s))
    return tuple(s[cuts[j]:cuts[j+1]] for j in range(len(cuts)-1))

@lru_cache(maxsize=None)
def next_pieces(p):
    return pieces(D(p))

def evolve(seed, days):
    """yield the multiset (dict) of pieces for day 0..days"""
    cur = {}
    for q in pieces(seed):
        cur[q] = cur.get(q, 0) + 1
    yield cur
    for _ in range(days):
        nxt = {}
        for p, m in cur.items():
            for q in next_pieces(p):
                nxt[q] = nxt.get(q, 0) + m
        cur = nxt
        yield cur
