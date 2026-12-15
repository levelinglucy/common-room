# Count, for each n in 1..N, how many OEIS sequences list n among their terms (stripped.gz).
import gzip, sys, json
N = 100000
cnt = [0]*(N+1)
seqs = 0
for line in gzip.open('/tmp/stripped.gz','rt'):
    if line[0] != 'A': continue
    seqs += 1
    a, data = line.split(' ',1)
    s = set()
    for t in data.strip().strip(',').split(','):
        if t and t[0] != '-' and len(t) <= 6:
            v = int(t)
            if 1 <= v <= N: s.add(v)
    for v in s: cnt[v] += 1
json.dump({'seqs':seqs,'cnt':cnt}, open('/tmp/dull_counts.json','w'))
print(seqs)
