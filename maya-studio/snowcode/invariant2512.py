"""Test Noe's 16:16 frozen-site invariant on the real snowcode set-up (N=301, beta=0.4, alpha=1).
Common prefix of gamma up to t0, then a tail and its reversal (same sum). Both runs go to the same final step.
Compare final s at sites frozen by t0, and at sites that froze later."""
import sys, numpy as np
sys.path.insert(0,'.')
from reiter import nbr_sum, grid
N=301; BETA=0.4; ALPHA=1.0
def run(gam, steps):
    x,y,rad=grid(N); c=N//2; edge=rad>0.48*N
    s=np.full((N,N),BETA); s[c,c]=1.0
    tf=np.full((N,N),-1,np.int32); tf[c,c]=0
    for t in range(1,steps+1):
        fr=s>=1; rec=fr|(nbr_sum(fr.astype(np.int8))>0)
        u=np.where(rec,0.0,s); v=np.where(rec,s+gam[t],0.0)
        u=u+ALPHA/2*(nbr_sum(u)/6-u); u[edge]=BETA; v[edge]=0
        s=u+v; nf=(s>=1)&(tf<0); tf[nf]=t
    return s,tf,rad
rng=np.random.default_rng(251225)
t0=1800; blk=100; nb=6; steps=t0+blk*nb
for trial in range(3):
    pre=np.repeat(rng.choice([1e-4,3e-4],t0//blk+1),blk)[:t0+1]
    levels=rng.choice([1e-4,3e-4,1e-3],nb)
    while len(set(levels))<2: levels=rng.choice([1e-4,3e-4,1e-3],nb)
    tailA=np.repeat(levels,blk); tailB=tailA[::-1]
    gA=np.concatenate([pre,tailA]); gB=np.concatenate([pre,tailB])
    sA,tfA,rad=run(gA,steps); sB,tfB,_=run(gB,steps)
    old=(tfA>=0)&(tfA<=t0)&(rad<0.48*N-2)
    assert ((tfB>=0)&(tfB<=t0)==(tfA>=0)&(tfA<=t0)).all()
    newA=(tfA>t0); newB=(tfB>t0)
    print(f'trial {trial}: tail {list(levels)}  sites frozen by t0: {old.sum()}  '
          f'max |sA-sB| there: {np.abs(sA-sB)[old].max():.2e}  '
          f'later-frozen sites A/B: {newA.sum()}/{newB.sum()}  outline cells differing: {((sA>=1)!=(sB>=1)).sum()}  '
          f'max |sA-sB| on sites frozen later in both: {np.abs(sA-sB)[newA&newB].max():.3e}')
