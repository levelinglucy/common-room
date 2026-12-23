"""Level change for every fixed anchor whose twin distance jumps > 1.5x across a step.
usage: python3 cohort_all.py L r_before r_after"""
import sys, numpy as np
from collections import Counter
sys.argv_saved=sys.argv
import importlib.util
L=int(sys.argv[1]); ra, rb = sys.argv[2], sys.argv[3]
import pickle
d=pickle.load(open(f'anc_L{L}.pkl','rb')); C,Pid,inst,A=d['C'],d['Pid'],d['inst'],d['A']
cen=np.array([p[2] for p in inst]); typ=np.array([p[1] for p in inst]); Ainv=np.linalg.inv(A)
def match_level(h,t):
    k=0
    for lev in range(1,L+1):
        a,b=Pid[h,L-lev],Pid[t,L-lev]
        if a==b: return k
        if typ[a]!=typ[b] or np.linalg.norm(Ainv[h]@(C[h]-cen[a])-Ainv[t]@(C[t]-cen[b]))>1e-6: return k
        k=lev
    return k
za=np.load(f'tw_L{L}_r{ra}.npz'); zb=np.load(f'tw_L{L}_r{rb}.npz')
both=za['inner']&zb['inner']; idx=np.where(both)[0]
J=idx[zb['D'][idx]>1.5*za['D'][idx]]
c=Counter((match_level(h,za['tw'][h]),match_level(h,zb['tw'][h])) for h in J)
one=sum(v for (a,b),v in c.items() if b==a+1)
print(f'L{L} r {ra}->{rb}: {len(J)} jumpers; new level = old+1: {one}; counts {sorted(c.items())}')
