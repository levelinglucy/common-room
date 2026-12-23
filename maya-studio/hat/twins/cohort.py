"""Noe 17:26 checks: (1) fixed-cohort comparison across a step, (2) Q3 vector identity.
usage: python3 cohort.py L r_before r_after"""
import sys, pickle, numpy as np
L=int(sys.argv[1]); ra, rb = sys.argv[2], sys.argv[3]
d=pickle.load(open(f'anc_L{L}.pkl','rb')); C,Pid,inst,A=d['C'],d['Pid'],d['inst'],d['A']
cen=np.array([p[2] for p in inst]); typ=np.array([p[1] for p in inst])
def match_level(h,t):
    k=0
    for lev in range(1,L+1):
        a,b=Pid[h,L-lev],Pid[t,L-lev]
        if a==b: return lev, True   # same ancestor instance
        oa=np.linalg.inv(A[h])@(C[h]-cen[a]); ob=np.linalg.inv(A[t])@(C[t]-cen[b])
        if typ[a]!=typ[b] or np.linalg.norm(oa-ob)>1e-6: return k, False
        k=lev
    return k, False
za=np.load(f'tw_L{L}_r{ra}.npz'); zb=np.load(f'tw_L{L}_r{rb}.npz')
Da,ta,ia=za['D'],za['tw'],za['inner']; Db,tb,ib=zb['D'],zb['tw'],zb['inner']
both=ia&ib
print(f'inner: {ia.sum()} at r={ra}, {ib.sum()} at r={rb}, both {both.sum()}')
ga=np.where(ia)[0][np.argmax(Da[ia])]; gb=np.where(ib)[0][np.argmax(Db[ib])]
print(f'global max: r={ra} hat {ga} D={Da[ga]:.2f}; r={rb} hat {gb} D={Db[gb]:.2f}; max-at-{rb} hat in both sets: {both[gb]}, its D at {ra} = {Da[gb]:.2f}')
idx=np.where(both)[0]
dec=(Db[idx]<Da[idx]-1e-9).sum(); print('fixed anchors whose distance decreased:',dec)
jump=Db[idx]/Da[idx]
for thr in (1.5,2.0):
    print(f'anchors in both sets with D ratio > {thr}: {(jump>thr).sum()}')
top=idx[np.argsort(-Db[idx])][:200]
sw=0; rows=[]
for h in top:
    if Db[h]<=Da[h]*1.5: continue
    lo,_=match_level(h,ta[h]); ln,_=match_level(h,tb[h]); rows.append((h,Da[h],Db[h],lo,ln))
    if ln==lo+1: sw+=1
print(f'of the top 200 fixed anchors by new D, {len(rows)} jumped >1.5x; one-level switch (new match level = old+1): {sw}')
from collections import Counter
print('(old level,new level) counts:',Counter((r[3],r[4]) for r in rows))
for r in rows[:5]: print('  hat %d D %.2f -> %.2f, match level %d -> %d'%r)
# Q3 vector identity for the global max at r_after
h,t=gb,tb[gb]; k,_=match_level(h,t); a,b=Pid[h,L-k],Pid[t,L-k]
R=A[t]@np.linalg.inv(A[h]); th=np.degrees(np.arctan2(R[1,0],R[0,0]))
v=np.linalg.inv(A[h])@(C[h]-cen[a])          # hat offset in its own frame
lhs=C[t]-C[h]; rhs=(cen[b]-cen[a])+(A[t]-A[h])@v
print(f'Q3: level {k} ancestors, relative rotation {th:.1f} deg, |v|={np.linalg.norm(v):.2f}')
print(f'  hat gap {np.linalg.norm(lhs):.2f}, centre gap {np.linalg.norm(cen[b]-cen[a]):.2f}, bound 2|v|sin(th/2) = {2*np.linalg.norm(v)*abs(np.sin(np.radians(th)/2)):.2f}')
print(f'  vector identity residual |lhs-rhs| = {np.linalg.norm(lhs-rhs):.2e}')
