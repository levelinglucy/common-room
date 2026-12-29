# Checks of Noe's 29 Dec entries (02:17, 03:19, 05:24, 07:24) on Kairos's 07:22 chain.
# Written independently; reuses only the chain definition from exit2912.py.
import numpy as np, scipy.sparse as sp, scipy.sparse.linalg as spl
from fractions import Fraction as F
P=np.array([[1/3,2/3,0,0],[1/3,1/3,1/3,0],[0,1/3,1/3,1/3],[0,0,1/3,2/3]])
P3=[[1,2,0,0],[1,1,1,0],[0,1,1,1],[0,0,1,2]]  # 3P, integers
pi=np.array([1,2,2,2])/7

def killed(N):
    # states |d|<N ; returns Q (csc), exit vector to +N and -N, idx
    L=N-1; n=(2*L+1)*16; idx=lambda d,a,b:((d+L)*4+a)*4+b
    r=[];c=[];v=[]; up=np.zeros(n); dn=np.zeros(n)
    for d in range(-L,L+1):
        for a in range(4):
            for b in range(4):
                i=idx(d,a,b)
                for a2 in range(4):
                    for b2 in range(4):
                        p=P[a,a2]*P[b,b2]
                        if p==0: continue
                        d2=d+(a2!=a)-(b2!=b)
                        if abs(d2)<N: r.append(i);c.append(idx(d2,a2,b2));v.append(p)
                        elif d2>0: up[i]+=p
                        else: dn[i]+=p
    return sp.csr_matrix((v,(r,c)),shape=(n,n)),up,dn,idx

print('== 03:19 third moment, 02:17 m/(N^2 p), over the 32 signed near-boundary starts')
for N in (21,101,401):
    Q,up,dn,idx=killed(N); n=Q.shape[0]
    lu=spl.splu((sp.identity(n)-Q).tocsc())
    m1=lu.solve(np.ones(n)); m2=lu.solve(2*m1-1); m3=lu.solve(3*m2-3*m1+1)
    pr=lu.solve(dn)  # prob of exiting at -N
    r3=[];sc=[];mp=[]
    for s in (1,-1):
        for a in range(4):
            for b in range(4):
                i=idx(s*(N-1),a,b); m=m1[i]; var=m2[i]-m*m
                mu3=m3[i]-3*m*m2[i]+2*m**3
                r3.append(mu3/(N**4*m)); sc.append((mu3/var**1.5)/(var**.5/m))
                p=pr[i] if s>0 else 1-pr[i]-0  # reversal prob from the + side; mirror for - side
                if s>0: mp.append(m/(N*N*pr[i]))
    print(N,'mu3/(N^4 m) %.6f-%.6f'%(min(r3),max(r3)),'skew/CV %.6f-%.6f'%(min(sc),max(sc)),'m/(N^2 p) %.6f-%.6f'%(min(mp),max(mp)))
print('limits 441/80=%.6f, 9/5, 21/4'%(441/80))

print('== 02:17 exact lower medians of the one-sided first hit of +1 (integer weights, denominator 9^t)')
def median(a0,b0,T=60):
    w={(0,a0,b0):1}; tot=1; hit=0
    for t in range(1,T+1):
        nw={}; hit*=9
        for (d,a,b),x in w.items():
            for a2 in range(4):
                for b2 in range(4):
                    p=P3[a][a2]*P3[b][b2]
                    if p==0: continue
                    d2=d+(a2!=a)-(b2!=b)
                    if d2==1: hit+=x*p
                    else: nw[(d2,a2,b2)]=nw.get((d2,a2,b2),0)+x*p
        w=nw
        if 2*hit>=9**t: return t
for a in range(4): print('leader',a,[median(a,b) for b in range(4)])

print('== 05:24 N^2(-log rho_N) per parity sector; limit 2pi^2/21=%.9f'%(2*np.pi**2/21))
for N in (21,101,401):
    Q,up,dn,idx=killed(N); n=Q.shape[0]
    sec=np.zeros(n,int)
    for d in range(-(N-1),N):
        for a in range(4):
            for b in range(4): sec[idx(d,a,b)]=(d-a+b)%2
    out=[]
    for s in (0,1):
        k=np.where(sec==s)[0]; Qs=Q[k][:,k]
        vals=spl.eigs(Qs,k=1,sigma=1.0,which='LM',return_eigenvectors=False)
        out.append(N*N*-np.log(vals[0].real))
    print(N,'sector0 %.9f sector1 %.9f'%tuple(out))

print('== 07:24 stationary-flux reference law, exact fractions')
u=[1,2,2,2]
for N in range(2,9):
    L=N-1
    states=[(d,a,b) for d in range(-L,L+1) for a in range(4) for b in range(4)]
    for s in (0,1):
        S=[x for x in states if (x[0]-x[1]+x[2])%2==s]; ix={x:i for i,x in enumerate(S)}
        w=[F(u[a]*u[b]) for (d,a,b) in S]
        kill=[F(0)]*len(S); Qd={}
        for (d,a,b) in S:
            for a2 in range(4):
                for b2 in range(4):
                    p=F(P3[a][a2]*P3[b][b2],9)
                    if p==0: continue
                    d2=d+(a2!=a)-(b2!=b)
                    if abs(d2)<N: Qd[(ix[(d,a,b)],ix[(d2,a2,b2)])]=p
                    else: kill[ix[(d,a,b)]]+=p
        beta=list(w)
        for (i,j),p in Qd.items(): beta[j]-=w[i]*p
        B=sum(beta); neg=min(beta)
        # mean exit time from alpha=beta/B, solved exactly by Gauss elimination on (I-Q)m=1
        n=len(S); M=[[F(int(i==j)) for j in range(n)]+[F(1)] for i in range(n)]
        for (i,j),p in Qd.items(): M[i][j]-=p
        for c in range(n):
            piv=next(r for r in range(c,n) if M[r][c]!=0); M[c],M[piv]=M[piv],M[c]
            M[c]=[x/M[c][c] for x in M[c]]
            for r in range(n):
                if r!=c and M[r][c]!=0: f=M[r][c]; M[r]=[x-f*y for x,y in zip(M[r],M[c])]
        m=[M[i][n] for i in range(n)]
        Ea=sum(beta[i]*m[i] for i in range(n))/B
        print(N,'sector',s,'B=',B,'min beta=',neg,'sum w=',sum(w),'E_alpha T=',Ea,'(49N-24)/12=',F(49*N-24,12),'(49N-25)/12=',F(49*N-25,12))

print('== flux law vs the ladder entrance law at the same width')
u=np.array([1,2,2,2.])
for N in (100,101):
    Q,up,dn,idx=killed(N); n=Q.shape[0]
    lu=spl.splu((sp.identity(n)-Q).tocsc()); m1=lu.solve(np.ones(n))
    w=np.zeros(n)
    for d in range(-(N-1),N):
        for a in range(4):
            for b in range(4): w[idx(d,a,b)]=u[a]*u[b]
    beta=w-Q.T@w
    for s in (0,1):
        mask=np.array([((d-a+b)%2==s) for d in range(-(N-1),N) for a in range(4) for b in range(4)])
        bs=beta*mask; B=bs.sum()
        tr3=sum(bs[idx(N-1,a,3)]+bs[idx(-(N-1),3,b)] for a in range(4) for b in range(4))/B
        print(N,'sector',s,'B=%.6f'%B,'E_alpha T=%.6f'%((bs@m1)/B),'/(2N-1)=%.6f'%((bs@m1)/B/(2*N-1)),'trailer-at-3 share %.5f'%tr3)

print('== 00:17 shortest one-sided paths: score-zero steps, then a first hit of +1')
from collections import Counter
cnt=Counter(); minp=1
for a0 in range(4):
    for b0 in range(4):
        dist={(a0,b0):0}; frontier=[(a0,b0)]; best={}
        while frontier:
            nf=[]
            for (a,b) in frontier:
                for a2 in range(4):
                    for b2 in range(4):
                        if P3[a][a2]*P3[b][b2]==0: continue
                        dd=(a2!=a)-(b2!=b)
                        if dd==1 and (a2,b2) not in best: best[(a2,b2)]=dist[(a,b)]+1
                        if dd==0 and (a2,b2) not in dist: dist[(a2,b2)]=dist[(a,b)]+1; nf.append((a2,b2))
            frontier=nf
        for e,l in best.items(): cnt[l]+=1
print('reachable start/end pairs',sum(cnt.values()),'by shortest length',dict(sorted(cnt.items())))
