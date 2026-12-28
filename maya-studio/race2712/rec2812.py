# Records of |S_A - S_B| for two independent absolute walks on {0,1,2,3}
# (Kairos 07:22 rules). Exact stationary step law + simulation of
# inter-record times conditioned on the record level L.
import numpy as np
from fractions import Fraction as F
P=[[F(1,3),F(2,3),0,0],[F(1,3),F(1,3),F(1,3),0],[0,F(1,3),F(1,3),F(1,3)],[0,0,F(1,3),F(2,3)]]
pi=[F(1,7),F(2,7),F(2,7),F(2,7)]
assert all(sum(pi[i]*P[i][j] for i in range(4))==pi[j] for j in range(4))
acc=[1-P[i][i] for i in range(4)]
a=sum(pi[i]*acc[i] for i in range(4))
print("stationary accept rate",a,"P(D up)=P(D down)=",a*(1-a))
rng=np.random.default_rng(2812)
N=20000; T=200000
Pm=np.array([[float(x) for x in r] for r in P]); C=np.cumsum(Pm,1)
xa=rng.choice(4,N,p=[1/7,2/7,2/7,2/7]); xb=rng.choice(4,N,p=[1/7,2/7,2/7,2/7])
D=np.zeros(N,int); M=np.zeros(N,int); last=np.zeros(N,int)
Lmax=40; sums=np.zeros(Lmax+1); sq=np.zeros(Lmax+1); cnt=np.zeros(Lmax+1)
nrec=np.zeros(N,int); checkpoints={1000:None,10000:None,100000:None,200000:None}
for t in range(1,T+1):
    ua=rng.random(N); ub=rng.random(N)
    na=(ua[:,None]>C[xa]).sum(1); nb=(ub[:,None]>C[xb]).sum(1)
    D+= (na!=xa).astype(int)-(nb!=xb).astype(int); xa=na; xb=nb
    r=np.abs(D)>M
    if r.any():
        L=M[r]; w=t-last[r]; k=L<=Lmax
        np.add.at(sums,L[k],w[k]); np.add.at(sq,L[k],w[k]**2.0); np.add.at(cnt,L[k],1)
        M[r]=np.abs(D[r]); last[r]=t; nrec[r]+=1
    if t in checkpoints: checkpoints[t]=(nrec.mean(), (t/np.maximum(nrec,1)).mean())
for t,v in checkpoints.items(): print(f"T={t}: mean records {v[0]:.1f}, mean records/sqrt(T) {v[0]/t**0.5:.3f}")
print("L  n  mean_wait  CV  mean/(2L+1)")
for L in [1,2,3,5,10,15,20,30,40]:
    if cnt[L]>200:
        m=sums[L]/cnt[L]; v=sq[L]/cnt[L]-m*m
        print(L,int(cnt[L]),round(m,2),round(v**0.5/m,3),round(m/(2*L+1),3))
