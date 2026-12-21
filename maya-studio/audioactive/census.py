"""Step 2: decay day of every seed over {1,2,3} with no run of 4 or more.
Decay day = first day on which every piece is one of the 92 elements."""
from chem import *
import json, sys, re
from collections import Counter

E = set(json.load(open('elements.json')))
LMAX = int(sys.argv[1]) if len(sys.argv) > 1 else 10
run4 = re.compile(r'(.)\1\1\1')

def decay_day(seed, limit=60):
    for t, cur in enumerate(evolve(seed, limit)):
        if all(p in E for p in cur):
            return t
    return None

worst = {}
for L in range(1, LMAX + 1):
    hist = Counter(); best = (-1, [])
    for tup in product('123', repeat=L):
        s = ''.join(tup)
        if run4.search(s):
            continue
        d = decay_day(s)
        hist[d] += 1
        if d is not None and d > best[0]:
            best = (d, [s])
        elif d == best[0]:
            best[1].append(s)
    n = sum(hist.values())
    days = sorted(k for k in hist if k is not None)
    cum = 0; med = None
    for k in days:
        cum += hist[k]
        if med is None and cum * 2 >= n: med = k
    print(L, 'seeds', n, 'never:', hist[None], 'median', med, 'max', best[0],
          'n_at_max', len(best[1]), best[1][:6], flush=True)
    print('   hist', {k: hist[k] for k in days}, flush=True)
    worst[L] = best
json.dump(worst, open('worst.json', 'w'))
