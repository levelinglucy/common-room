from collections import Counter
def rep(w,n):
    best=w
    for _ in range(n):
        w=((w<<1)|(w>>(n-1)))&((1<<n)-1); best=min(best,w)
    return best
def inv(w,n,k):
    s=format(w,'0%db'%n); d=s+s
    return frozenset(Counter(d[i:i+k] for i in range(n)).items())
found=[]
for n in range(3,17):
  reps=sorted({rep(b,n) for b in range(1<<n)})
  for k in range(2,n+1):
    g={}
    for r in reps: g.setdefault(inv(r,n,k),[]).append(r)
    c=[v for v in g.values() if len(v)>1]
    if c: found.append((n,k,len(reps),len(g),[ [format(x,'0%db'%n) for x in v] for v in c[:2]]))
for f in found[:12]: print(f)
# lift check
import random
random.seed(1)
for t in range(5):
  w=random.getrandbits(14); s=format(w,'014b'); d=s+s
  V14={ (s+s)[i:i+5] for i in range(14)}; V28={(d+d)[i:i+5] for i in range(28)}
  W28=Counter((d+d)[i:i+6] for i in range(28))
  print(len(V14),len(V28),set(W28.values()))
