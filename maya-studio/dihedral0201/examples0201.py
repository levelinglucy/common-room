# Collisions of the dihedral window multiset past first separation.
from itertools import product
from collections import defaultdict
def dl(w):
    k=len(w); c=[]
    for i in range(k):
        r=w[i:]+w[:i]; c.append(r); c.append(r[::-1])
    return min(c)
def rl(w): return min(w[i:]+w[:i] for i in range(len(w)))
def bracelet(w): return min(rl(w), rl(w[::-1]))
def wins(w,k):
    ww=w+w; return [ww[i:i+k] for i in range(len(w))]
for n,ks in [(4,[3]),(8,[6]),(12,[9]),(16,[8,10,12])]:
    reps=sorted(set(bracelet(''.join(p)) for p in product('01',repeat=n)))
    for k in ks:
        g=defaultdict(list)
        for w in reps: g[tuple(sorted(dl(x) for x in wins(w,k)))].append(w)
        col=[v for v in g.values() if len(v)>1]
        print(n,k,len(col),col[:6])
