# Did being named "the smallest number not in the OEIS" change what happened to a number?
# A-numbers are assigned in order, so the A-number is a clock. For each named number,
# compare with neighbours that had the same count before the naming date.
import gzip, random
LO, HI = 5000, 30000
seqs = {n: [] for n in range(LO, HI+1)}
for line in gzip.open('/tmp/stripped.gz','rt'):
    if line[0] != 'A': continue
    a, data = line.split(' ',1); an = int(a[1:])
    s = set()
    for t in data.strip().strip(',').split(','):
        if t and t[0] != '-' and 4 <= len(t) <= 5:
            v = int(t)
            if LO <= v <= HI: s.add(v)
    for v in s: seqs[v].append(an)
import json
json.dump({str(k): v for k, v in seqs.items()}, open('/tmp/dull_seqs.json','w'))
