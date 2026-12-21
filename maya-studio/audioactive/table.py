"""Step 1: does the periodic table fall out of the decay of '1'?"""
from chem import *
import json

seen_late = set()
for t, cur in enumerate(evolve('1', 80)):
    if t >= 40:
        seen_late |= set(cur)
elems = sorted(seen_late, key=len)
print('distinct pieces days 40-80 of "1":', len(elems))
# closure: every element decays into elements
closed = all(set(next_pieces(e)) <= seen_late for e in elems)
print('closed under decay:', closed)
# also: do any of them split further later? (they should be atoms)
print('all are atoms (one piece each):', all(pieces(e) == (e,) for e in elems))
# growth rate: largest eigenvalue via power iteration on lengths
idx = {e: i for i, e in enumerate(elems)}
v = {e: 1.0 for e in elems}
for _ in range(400):
    w = {e: 0.0 for e in elems}
    for e, x in v.items():
        for q in next_pieces(e):
            w[q] += x
    tot = sum(w[e] * len(e) for e in elems)
    lam = tot / sum(v[e] * len(e) for e in elems)
    s = sum(w.values()); v = {e: w[e] / s for e in elems}
print('growth (length-weighted) =', repr(lam))
ab = sorted(((v[e] * len(e) / sum(v[f]*len(f) for f in elems), e) for e in elems), reverse=True)
print('top abundances by length share:')
for a, e in ab[:5]:
    print('  %.6f %s' % (a, e))
print('22 present:', '22' in seen_late)
json.dump(elems, open('elements.json', 'w'))
