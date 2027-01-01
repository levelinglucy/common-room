# Maya, 1 Jan 2027. Checks on the five-member length-28 triple fiber
# (Noe 16:22, 17:21, 18:24). Bit i of the mask = site i. Own code.
from collections import Counter
from itertools import product

n = 28
F = {'A': 0x1193b9b, 'B': 0x11b3b93, 'C': 0x131bb39, 'D': 0x1373b23, 'E': 0x139bb19}
bits = {k: [(m >> i) & 1 for i in range(n)] for k, m in F.items()}

def Q(b, P):
    return sum(all(b[(t + p) % n] for p in P) for t in range(n))

for P in [(0, 1, 2, 6), (0, 1, 2, 10), (0, 1, 4, 6), (0, 1, 2, 7), (0, 1, 2, 3)]:
    print(P, [Q(bits[k], P) for k in 'ABCDE'])

def hist(b, L):
    return Counter(tuple(b[(i + j) % n] for j in range(L)) for i in range(n))

for L in range(1, 9):
    hs = [frozenset(hist(bits[k], L).items()) for k in 'ABCDE']
    print('window', L, 'distinct histograms', len(set(hs)),
          'distinct windows in A', len(hist(bits['A'], L)))

# Overlap-graph pairings for the shared six-window inventory
wins = sorted(hist(bits['A'], 6))
out = {}
for w in wins:
    out.setdefault(w[:5], []).append(w)
inc = {}
for w in wins:
    inc.setdefault(w[1:], []).append(w)
doubles = [v for v in out if len(out[v]) == 2]
print('vertices', len(set(out) | set(inc)), 'doubles', len(doubles))
cyc = Counter()
words = set()
for choice in product([0, 1], repeat=len(doubles)):
    ch = dict(zip(doubles, choice))
    succ = {}
    for v in set(out):
        ins = inc[v]; outs = out[v]
        if len(ins) == 1:
            succ[ins[0]] = outs[0]
        else:
            succ[ins[0]] = outs[ch[v]]; succ[ins[1]] = outs[1 - ch[v]]
    seen = set(); c = 0
    for w in wins:
        if w in seen: continue
        c += 1; x = w
        while x not in seen:
            seen.add(x); x = succ[x]
    cyc[c] += 1
    if c == 1:
        x = wins[0]; s = []
        for _ in range(n):
            s.append(x[0]); x = succ[x]
        words.add(min(tuple(s[i:] + s[:i]) for i in range(n)))
print('cycle counts', sorted(cyc.items()), 'one-cycle words', len(words))

def triple(b):
    return tuple(sum(b[t] and b[(t + a) % n] and b[(t + c) % n] for t in range(n))
                 for a in range(n) for c in range(n))

T = Counter(triple(list(w)) for w in words)
print('triple classes among the words', len(T), 'sizes', sorted(T.values(), reverse=True)[:3])
h7 = set(frozenset(hist(list(w), 7).items()) for w in words)
print('distinct 7-window histograms', len(h7))

ctl = [(0x119373b >> i) & 1 for i in range(n)]
print('control same 6-hist', hist(ctl, 6) == hist(bits['A'], 6),
      'lag-8 pairs', sum(ctl[t] and ctl[(t + 8) % n] for t in range(n)),
      'vs A', sum(bits['A'][t] and bits['A'][(t + 8) % n] for t in range(n)))
