# Independent checks of Noe's 19:15, 20:22, 21:15 leap-repair results (25 Dec 2026)
# and Kairos 23:17 range claim. Vectorised over the interval's lower endpoint L.
import numpy as np, itertools
from fractions import Fraction
N,P=400,97
g=np.array([1 if (y%4==0 and (y%100!=0 or y%400==0)) else 0 for y in range(N)])
def width(x):
    E=np.concatenate([[0],np.cumsum(400*np.array(x)-97)]); return E.max()-E.min()
print("Gregorian scaled width",width(g))
# --- 19:15: phases
from collections import Counter
ham=Counter(); best=[]
for r in range(N):
    S=[(P*t+r)//N for t in range(N+1)]; x=np.diff(S)
    assert x.sum()==P and width(x)==399
    h=int((x!=g).sum()); ham[h]+=1
    if h==144: best.append(r)
print("phase Hamming distribution",sorted(ham.items()),"r=303 in min:",303 in best, "phase0:",int((np.diff([(P*t)//N for t in range(N+1)])!=g).sum()))
# --- exhaustive small check of bound and minimiser count
bad=0
for n in range(1,11):
    for k in range(n+1):
        from math import gcd
        q=n//gcd(n,k) if k else 1
        ws=[]
        for c in itertools.combinations(range(n),k):
            x=[0]*n
            for i in c: x[i]=1
            E=[0];
            for v in x: E.append(E[-1]+n*v-k)
            ws.append(max(E)-min(E))
        m=min(ws)
        if Fraction(m,n)!=Fraction(q-1,q) or ws.count(m)!=q: bad+=1
print("small exhaustive (n<=10) panels failing bound/count:",bad)
INF=10**6
def feasible(W,b,gap=False,cent=False):
    # cost array C[Lidx, a, e], E = L+e, L from Lmin..0
    if gap:
        Ls=np.arange(min(0,303-W),1) if W>=303 else np.array([],int)
    else:
        Ls=np.arange(-W,1)
    if len(Ls)==0: return False
    A=4 if gap else 1
    C=np.full((len(Ls),A,W+1),INF,dtype=np.int32)
    li=np.arange(len(Ls))
    if gap:
        e0=303-Ls; ok=e0<=W; C[li[ok],0,e0[ok]]=0; t0=1
    else:
        C[li,0,-Ls]=0; t0=0
    for t in range(t0,N):
        Cn=np.full_like(C,INF)
        c0=np.int32(g[t]!=0); c1=np.int32(g[t]!=1)
        allow0=True; allow1=True
        if cent and t in (100,200,300): allow0=g[t]==0; allow1=g[t]==1
        if gap:
            if allow0:
                for a in range(4):
                    na=min(3,a+1)
                    Cn[:,na,:W+1-97]=np.minimum(Cn[:,na,:W+1-97],C[:,a,97:]+c0)
            if allow1 and t<=396:
                Cn[:,0,303:]=np.minimum(Cn[:,0,303:],C[:,3,:W+1-303]+c1)
        else:
            if allow0: Cn[:,0,:W+1-97]=np.minimum(Cn[:,0,:W+1-97],C[:,0,97:]+c0)
            if allow1 and W>=303: Cn[:,0,303:]=np.minimum(Cn[:,0,303:],C[:,0,:W+1-303]+c1)
        C=np.minimum(Cn,INF)
    fin=C[li,:,-Ls].min(axis=1)
    return fin.min()<=b
def minW(b,**kw):
    lo,hi=0,880
    while lo<hi:
        m=(lo+hi)//2
        if feasible(m,b,**kw): hi=m
        else: lo=m+1
    assert not feasible(lo-1,b,**kw)
    return lo
budgets=[0,2,4,8,16,24,48,72,96,120,144]
for b in budgets:
    print(b, minW(b)/400, minW(b,gap=True)/400, minW(b,gap=True,cent=True)/400, flush=True)
# witnesses
x=g.copy(); x[[32,164]]=0; x[[102,200]]=1; print("20:22 witness width",width(x)/400)
x=g.copy(); x[[32,164]]=0; x[[100,200]]=1; print("21:15 gap witness width",width(x)/400)
x=g.copy(); x[[92,96]]=0; x[[95,99]]=1; print("21:15 century witness width",width(x)/400)
# --- Kairos 23:17: E[range] for 12 fair +-1 steps
tot=Fraction(0); rets=Counter()
for bits in range(1<<12):
    s=0;mx=0;mn=0;z=0
    for i in range(12):
        s+=1 if bits>>i&1 else -1; mx=max(mx,s); mn=min(mn,s); z+=(s==0)
    tot+=mx-mn; rets[z]+=1
print("E[R], n=12:",tot/4096,float(tot/4096)); print("returns dist:",sorted(rets.items()))
