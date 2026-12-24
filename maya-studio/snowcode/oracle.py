import sys; sys.path.insert(0,'.'); import numpy as np, multiprocessing as mp
from reiter2 import *; from thick_test import cal, N, GL, R0
def run(a):
    bits,H,GH,tip=a; halves=[]
    for b in bits: halves+=[1,0] if b else [0,1]
    edges=[R0+H*i for i in range(len(halves)+1)]; T=[tip[e] for e in edges]
    g=lambda t:(lambda k:(GH if halves[k] else GL) if 0<=k<len(halves) else GL)(np.searchsorted(T,t,side='right')-1)
    s,tf,t,xyr=grow2(N=N,gamma=g); x,y,rad=xyr
    sp=(np.abs(y)<0.1)&(x>0); sv=np.zeros(200); sv[np.round(x[sp]).astype(int)]=s[sp]
    tp=tip_curve(s,tf,xyr); act=[int(np.searchsorted(tp[:200],TT)) for TT in T]
    P=sector_profile(s,xyr)
    dec=lambda E:[1 if sv[E[2*i]]-sv[E[2*i+1]]>sv[E[2*i+1]]-sv[E[2*i+2]] else 0 for i in range(len(bits))]
    out=[1 if P[act[2*i]:act[2*i+1]].sum()>P[act[2*i+1]:act[2*i+2]].sum() else 0 for i in range(len(bits))]
    return dec(edges),dec(act),out
if __name__=='__main__':
    tip=cal(); rng=np.random.default_rng(7); jobs=[(tuple(int(v) for v in rng.integers(0,2,12)),4,GH,tip) for GH in [1e-3,3e-3] for _ in range(8)]
    with mp.Pool(8) as p: res=p.map(run,jobs)
    for GH in [1e-3,3e-3]:
        R=[(b,r) for (b,H,g,_),r in zip(jobs,res) if g==GH]
        f=lambda k:sum(sum(x==y for x,y in zip(b,r[k])) for b,r in R)
        print(f'GH={GH} H=4: thickness/planned clock {f(0)}/96, thickness/true clock {f(1)}/96, outline/true clock {f(2)}/96')
