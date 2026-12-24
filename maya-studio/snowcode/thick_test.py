"""Decode the journey from the ice THICKNESS along one arm's spine (Reiter's s>1 = stored water),
vs from the outline (sector mass). Manchester code, half-band H cells, clock from a constant run."""
import sys; sys.path.insert(0,'.'); import numpy as np, multiprocessing as mp
from reiter2 import *
N=301; GL=1e-4; R0=12
def cal():
    s,tf,t,xyr=grow2(N=N); return tip_curve(s,tf,xyr)
def run(a):
    bits,H,GH,tip=a; halves=[]
    for b in bits: halves+=[1,0] if b else [0,1]
    edges=[R0+H*i for i in range(len(halves)+1)]; T=[tip[e] for e in edges]
    def g(t):
        k=np.searchsorted(T,t,side='right')-1
        return (GH if halves[k] else GL) if 0<=k<len(halves) else GL
    s,tf,t,xyr=grow2(N=N,gamma=g); x,y,rad=xyr
    spine=(np.abs(y)<0.1)&(x>0); xs=np.round(x[spine]).astype(int); sv=np.zeros(200); sv[xs]=s[spine]
    P=sector_profile(s,xyr)
    dt,do=[],[]
    for i in range(len(bits)):
        e0,e1,e2=edges[2*i:2*i+3]
        d1=sv[e0]-sv[e1]; d2=sv[e1]-sv[e2]   # thickness drop across each half
        dt.append(1 if d1>d2 else 0)
        do.append(1 if P[e0:e1].sum()>P[e1:e2].sum() else 0)
    tp=tip_curve(s,tf,xyr); drift=int(np.searchsorted(tp[:200],T[-1]))-edges[-1]
    return dt,do,drift,(sv>=1).sum()
if __name__=='__main__':
    tip=cal(); rng=np.random.default_rng(2412); jobs=[]
    for H in [6,4,3,2]:
        for GH in [3e-4,1e-3,3e-3]:
            for m in range(8): jobs.append((tuple(int(v) for v in rng.integers(0,2,96//(2*H))),H,GH,tip))
    with mp.Pool(8) as p: out=p.map(run,jobs)
    agg={}
    for (b,H,GH,_),(dt,do,dr,_) in zip(jobs,out):
        r=agg.setdefault((H,GH),[0,0,0,0,0,[]]); n=len(b)
        r[0]+=sum(x==y for x,y in zip(b,dt)); r[1]+=sum(x==y for x,y in zip(b,do)); r[2]+=n
        r[3]+=(list(b)==dt); r[4]+=1; r[5].append(dr)
    for (H,GH),r in agg.items():
        print(f'H={H} bits/msg={96//(2*H)} GH={GH}: thickness {r[0]}/{r[2]} ({r[3]}/{r[4]} msgs perfect) | outline {r[1]}/{r[2]} | end-clock drift cells {min(r[5])}..{max(r[5])}')
