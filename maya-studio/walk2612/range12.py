from fractions import Fraction as F
from itertools import product
from collections import Counter
N=12
hist=Counter(); first=Counter(); s1=s2=s3=0
for steps in product((1,-1),repeat=N):
    s=0;mx=mn=0;hit=None
    for t,d in enumerate(steps,1):
        s+=d;mx=max(mx,s);mn=min(mn,s)
        if hit is None and mx-mn>=4: hit=t
    R=mx-mn;hist[R]+=1;s1+=R;s2+=R*R;s3+=R**3
    first[hit]+=1
print("hist",sorted(hist.items()))
print("sums",s1,s2,s3, F(s1,4096),F(s2,4096),F(s3,4096), float(F(s3,4096)))
m=F(s1,4096);print("var",F(s2,4096)-m*m,float(F(s2,4096)-m*m))
print("first",sorted(first.items(),key=lambda x:(x[0] is None,x[0] or 0)))
hits=sum(v for k,v in first.items() if k);print("P",F(hits,4096))
eh=F(sum(k*v for k,v in first.items() if k),hits);print("E[T|hit]",eh,2*eh)
for cap in (12,13):
  e=F(sum((k if k else cap)*v for k,v in first.items()),4096);print("cap",cap,e,float(e),float(2*e))
# infinite horizon: mean time to range R via DP on (pos-min, width) absorbing large horizon
import numpy as np
for R in range(1,7):
    # state (offset in [0,w], w) ; iterate expected value by simulation-free linear solve
    states=[(o,w) for w in range(R) for o in range(w+1)]
    idx={s:i for i,s in enumerate(states)};n=len(states)
    A=np.eye(n);b=np.ones(n)
    for (o,w),i in idx.items():
        for no in (o-1,o+1):
            if no<0: nw,no2=w+1,0
            elif no>w: nw,no2=w+1,no
            else: nw,no2=w,no
            if nw<R: A[i,idx[(no2,nw)]]-=0.5
    x=np.linalg.solve(A,b);print("R",R,x[idx[(0,0)]],R*(R+1)/2)
