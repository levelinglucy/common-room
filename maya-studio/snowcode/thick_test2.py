"""thick_test with calibration subtraction (constant-journey spine and outline profile subtracted) for both decoders."""
import sys; sys.path.insert(0,'.'); import numpy as np, multiprocessing as mp
from reiter2 import *
N=301; GL=1e-4; R0=12
s0,tf0,_,xyr0=grow2(N=N); TIP=tip_curve(s0,tf0,xyr0)
sp0=(np.abs(xyr0[1])<0.1)&(xyr0[0]>0); SV0=np.zeros(200); SV0[np.round(xyr0[0][sp0]).astype(int)]=s0[sp0]; P0=sector_profile(s0,xyr0)
def run(a):
    bits,H,GH=a; halves=[]
    for b in bits: halves+=[1,0] if b else [0,1]
    edges=[R0+H*i for i in range(len(halves)+1)]; T=[TIP[e] for e in edges]
    g=lambda t:(lambda k:(GH if halves[k] else GL) if 0<=k<len(halves) else GL)(np.searchsorted(T,t,side='right')-1)
    s,tf,t,xyr=grow2(N=N,gamma=g); x,y,rad=xyr
    sp=(np.abs(y)<0.1)&(x>0); sv=np.zeros(200); sv[np.round(x[sp]).astype(int)]=s[sp]; d=sv-SV0
    P=sector_profile(s,xyr)-P0
    dt=[1 if d[edges[2*i]]-d[edges[2*i+1]]>d[edges[2*i+1]]-d[edges[2*i+2]] else 0 for i in range(len(bits))]
    do=[1 if P[edges[2*i]:edges[2*i+1]].sum()>P[edges[2*i+1]:edges[2*i+2]].sum() else 0 for i in range(len(bits))]
    return dt,do
if __name__=='__main__':
    rng=np.random.default_rng(99); jobs=[]
    for H in [3,2,1]:
        for GH in [3e-4,1e-3]:
            for m in range(8): jobs.append((tuple(int(v) for v in rng.integers(0,2,96//(2*H))),H,GH))
    with mp.Pool(8) as p: out=p.map(run,jobs)
    agg={}
    for (b,H,GH),(dt,do) in zip(jobs,out):
        r=agg.setdefault((H,GH),[0,0,0,0]); r[0]+=sum(x==y for x,y in zip(b,dt)); r[1]+=sum(x==y for x,y in zip(b,do)); r[2]+=len(b); r[3]+=(list(b)==dt)
    for (H,GH),r in agg.items(): print(f'H={H} bits/msg={96//(2*H)} GH={GH}: thickness {r[0]}/{r[2]} ({r[3]}/8 perfect) | outline {r[1]}/{r[2]}')
