# Exact distribution of T_R (first time range reaches R, unbounded walk) via truncated DP, plus observed clock C
from fractions import Fraction as F
import random
def moments(R,horizon=4000):
    # states (offset,width) prob; float DP
    from collections import defaultdict
    cur={(0,0):1.0};m1=m2=0.0
    for t in range(1,horizon+1):
        nxt=defaultdict(float)
        for (o,w),p in cur.items():
            for no in (o-1,o+1):
                if no<0: nw,no2=w+1,0
                elif no>w: nw,no2=w+1,no
                else: nw,no2=w,no
                if nw>=R: m1+=t*p/2;m2+=t*t*p/2
                else: nxt[(no2,nw)]+=p/2
        cur=nxt
    return m1,m2-m1*m1
for R in range(1,7):
    m,v=moments(R);print("R",R,"mean",round(m,9),"var",round(v,9),"formula",sum(r*(r+1)*(r+2)/3 for r in range(R)))
random.seed(26122026);n=400000;s=s2=0
for _ in range(n):
    x=mx=mn=0;c=0
    while mx-mn<4:
        x+=random.choice((1,-1));mx=max(mx,x);mn=min(mn,x)
        g=1
        while random.random()>=0.5: g+=1
        c+=g
    s+=c;s2+=c*c
m=s/n;print("C mean",m,"var",s2/n-m*m,"(predict 20, 140)")
