"""Same Reiter automaton but the journey can vary beta (edge vapour) and gamma over time."""
import numpy as np
from reiter import nbr_sum, grid
def grow2(N=301, alpha=1.0, beta=lambda t:0.4, gamma=lambda t:0.0001, steps=20000, stop_frac=0.85):
    x,y,rad=grid(N); c=N//2; R=0.48*N; edge=rad>R
    s=np.full((N,N),beta(0)); s[c,c]=1.0
    tf=np.full((N,N),-1,np.int32); tf[c,c]=0
    for t in range(1,steps+1):
        fr=s>=1; rec=fr|(nbr_sum(fr.astype(np.int8))>0)
        u=np.where(rec,0.0,s); v=np.where(rec,s+gamma(t),0.0)
        u=u+alpha/2*(nbr_sum(u)/6-u); u[edge]=beta(t); v[edge]=0
        s=u+v; nf=(s>=1)&(tf<0); tf[nf]=t
        if nf.any() and rad[nf].max()>stop_frac*R: break
    return s,tf,t,(x,y,rad)
def sector_profile(s,xyr,nb=160):
    x,y,rad=xyr; fr=s>=1; ang=np.degrees(np.arctan2(y,x))
    sec=fr&(np.abs(ang)<29.9); rr=np.round(rad[sec]).astype(int).clip(0,nb-1)
    return np.bincount(rr,minlength=nb)
def tip_curve(s,tf,xyr):
    x,y,rad=xyr; on=(np.abs(y)<0.5)&(x>0)&(s>=1); tip=np.full(200,10**9)
    for xx,tt in zip(x[on],tf[on]): tip[int(round(xx))]=tt
    return tip
