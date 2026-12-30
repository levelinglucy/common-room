# Kairos 16:20/17:18/20:13 two-draw sampler vs Noe 17:20: is the inspected row class independent of the residual
# under mu = w/sum(w)?  Same chain as flux2912.py.  Exact fractions for small N, floats for larger.
from fractions import Fraction as F
import numpy as np
P3=[[1,2,0,0],[1,1,1,0],[0,1,1,1],[0,0,1,2]]; u=[1,2,2,2]
def build(N,s):
    L=N-1
    S=[(d,a,b) for d in range(-L,L+1) for a in range(4) for b in range(4) if (d-a+b)%2==s]
    ix={x:i for i,x in enumerate(S)}; n=len(S); Q=np.zeros((n,n))
    for (d,a,b) in S:
        for a2 in range(4):
            for b2 in range(4):
                p=P3[a][a2]*P3[b][b2]/9
                if p==0: continue
                d2=d+(a2!=a)-(b2!=b)
                if abs(d2)<N: Q[ix[(d,a,b)],ix[(d2,a2,b2)]]+=p
    w=np.array([u[a]*u[b] for (d,a,b) in S],float); mu=w/w.sum()
    cls=np.array([int((d-s)%2==0) for (d,a,b) in S])  # 1 = matching-parity rows (d = s mod 2)
    return Q,mu,cls
for N in (2,3,6,10,30):
    for s in (0,1):
        Q,mu,cls=build(N,s); n=len(mu)
        surv=np.ones(n)  # P_s(T>k), k=0 -> 1
        # joint P(class=c, T=k) = sum_s mu(s)1[c] (P_s(T>k-1)-P_s(T>k))
        joint={0:[],1:[]}; k=0
        while True:
            new=Q@surv; dk=surv-new
            for c in (0,1): joint[c].append((mu*(cls==c)*dk).sum())
            surv=new; k+=1
            if (mu*surv).sum()<1e-13 or k>400000: break
        J=np.array([joint[0],joint[1]]); pc=J.sum(1); pk=J.sum(0)
        tv=0.5*abs(J-np.outer(pc,pk)).sum()
        p1=J[:,0]/pc  # P(T=1 | class)
        print('N=%d s=%d  class shares match/other %.6f/%.6f  P(T=1|match) %.6f  P(T=1|other) %.6f  TV(joint, product) %.6f'%(N,s,pc[1],pc[0],p1[1],p1[0],tv))
