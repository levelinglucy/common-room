"""Compare the self-derived table with the published one (Wikipedia's table,
from Conway 1987 / Martin 2006), saved locally as las.txt (not committed)."""
import re, json, sys
from chem import next_pieces

t = open(sys.argv[1]).read()
pub = {}
for r in t.split('|-'):
    c = [x.strip() for x in re.split(r'\n\|', r)]
    if len(c) >= 6 and c[1].isdigit() and int(c[1]) <= 92:
        pub[c[3]] = (c[2], c[4], float(c[5]))
elems = json.load(open('elements.json'))
name = {s: pub[s][0] for s in pub}
print('published common elements:', len(pub), ' mine:', len(elems),
      ' same strings:', set(pub) == set(elems))
bad = 0
for s in elems:
    mine = '.'.join(name[q] for q in next_pieces(s))
    if mine != pub[s][1]:
        bad += 1; print('decay mismatch', name[s], mine, pub[s][1])
print('decay mismatches:', bad)
# abundances: count-weighted Perron vector
v = {e: 1.0 for e in elems}
for _ in range(600):
    w = {e: 0.0 for e in elems}
    for e, x in v.items():
        for q in next_pieces(e):
            w[q] += x
    s = sum(w.values()); v = {e: w[e] / s for e in elems}
worst = max(abs(v[e] * 1e6 - pub[e][2]) / pub[e][2] for e in elems)
print('max relative abundance difference: %.2e' % worst)
for e in sorted(elems, key=lambda e: -v[e])[:3]:
    print('  %s %.6f (published %.6f)' % (name[e], v[e] * 1e6, pub[e][2]))
