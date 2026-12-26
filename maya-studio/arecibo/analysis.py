"""Reproduce every number in results.md. python3 analysis.py > analysis.out"""
import sys, re, math, difflib, collections
sys.path.insert(0, '.')
from lengthlies import *
T = load('truth.txt'); O = load('oregon_page_bits.txt')
A = load('summary_copy_1677.txt'); B = load('answer_copy_1684.txt'); W = 23
print('truth', len(T), 'ones', T.count('1'), '| Oregon page == truth:', O == T)
for n, s in (('summary', A), ('answer', B)):
    ops = [(o, i1, i2, j1, j2) for o, i1, i2, j1, j2 in difflib.SequenceMatcher(None, T, s, autojunk=False).get_opcodes() if o != 'equal']
    print(n, len(s), 'ones', s.count('1'), 'edits vs truth:', ops)
print('\n1. blind width (top 3 of 2..120, score = 1 - mismatch/expected)')
for n, s in (('truth', T), ('summary', A), ('answer', B)):
    print(' ', n, [(w, round(v, 3)) for v, w in width_scores(s)[:3]])
print('\n2. vertical mismatches at lag 23 / lag 46')
for n, s in (('truth', T), ('summary', A), ('answer', B)):
    print(' ', n, mism(s, 23), mism(s, 46))
print('\n3. greedy repair at lag 23 (min gain 1)')
print('  best single edit on the TRUE message:', best_edit(T, 23, (23,)))
for n, s in (('summary', A), ('answer', B)):
    r, e = repair(s, 23)
    print(' ', n, '->', len(r), 'equals truth:', r == T, 'edits made:', len(e))
print('\n4. how visible is one zero indel in the true message?')
base = mism(T, 23)
runlen = [0] * len(T)
for m in re.finditer('0+', T):
    for i in range(m.start(), m.end()): runlen[i] = m.end() - m.start()
dels = [(mism(T[:p] + T[p+1:], 23) - base, p) for p in range(len(T)) if T[p] == '0']
ins = [(mism(T[:p] + '0' + T[p:], 23) - base, p) for p in range(len(T) + 1)]
for n, lst in (('delete a 0', dels), ('insert a 0', ins)):
    inv = sum(d <= 0 for d, _ in lst)
    print(' ', n, len(lst), 'positions; no rise in mismatches:', inv, round(inv / len(lst), 3))
for lo, hi in ((1, 4), (4, 8), (8, 23), (23, 999)):
    sel = [d for d, p in dels if lo <= runlen[p] < hi]
    print('  delete inside zero-run length', lo, '-', hi - 1, ':', len(sel), 'positions, invisible', round(sum(d <= 0 for d in sel) / len(sel), 3))
o1 = set(T[:p] + '0' + T[p:] for d, p in ins if d <= 0)
o2 = set(T[:p] + T[p+1:] for d, p in dels if d <= 0)
print('  distinct one-insert / one-delete pictures that score as well as the truth:', len(o1), len(o2))
print('\n5. the seven real errors (truth coordinates)')
D = dict((p, d) for d, p in dels); I = dict((p, d) for d, p in ins)
for k, p in (('del', 390), ('del', 391), ('ins', 90), ('ins', 221), ('ins', 917), ('ins', 1409), ('ins', 1443)):
    d = D[p] if k == 'del' else I[p]
    rl = runlen[p] if T[p] == '0' else runlen[p - 1]
    print('  %s at %4d row %2d col %2d  mismatch change %d  zero-run %d' % (k, p, p // W, p % W, d, rl))
z = sum(1 for i in range(len(T)) if T[i] == '0'); zl = sum(1 for i in range(len(T)) if T[i] == '0' and runlen[i] >= 8)
print('  zeros', z, 'in runs >= 8:', zl, round(zl / z, 3))
print('\n6. residue: length mod 23 ->', len(A) % W, len(B) % W)
