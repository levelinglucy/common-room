# Exact first-exit solves for the record waits of |D| under Kairos's 07:22 chain.
# States (d,a,b), -L<=d<=L. Written independently of Noe's code.
import numpy as np, scipy.sparse as sp, scipy.sparse.linalg as spl
P=np.array([[1/3,2/3,0,0],[1/3,1/3,1/3,0],[0,1/3,1/3,1/3],[0,0,1/3,2/3]])
pi=np.array([1,2,2,2])/7
h=np.array([9,8,5,0])/7
def solve(L,w):
    n=(2*L+1)*16; idx=lambda d,a,b:((d+L)*4+a)*4+b
    rows=[];cols=[];vals=[]; R=np.zeros((n,2*16))  # exits: + side then - side
    for d in range(-L,L+1):
        for a in range(4):
            for b in range(4):
                i=idx(d,a,b)
                for a2 in range(4):
                    for b2 in range(4):
                        p=P[a,a2]*P[b,b2]
                        if p==0: continue
                        d2=d+(a2!=a)-(b2!=b)
                        if abs(d2)<=L: rows.append(i);cols.append(idx(d2,a2,b2));vals.append(p)
                        else: R[i,(0 if d2>0 else 16)+a2*4+b2]+=p
    A=(sp.identity(n)-sp.csr_matrix((vals,(rows,cols)),shape=(n,n))).tocsc()
    lu=spl.splu(A)
    m=lu.solve(np.ones(n)); s=lu.solve(2*m-1); H=lu.solve(R)
    W=np.zeros(n)
    for (d,a,b),p in w.items(): W[idx(d,a,b)]+=p
    mean=W@m; sec=W@s; ex=W@H
    wn={}
    for side,dd in ((0,L+1),(16,-(L+1))):
        for a in range(4):
            for b in range(4):
                if ex[side+a*4+b]>0: wn[(dd,a,b)]=ex[side+a*4+b]
    return mean, np.sqrt(sec-mean**2)/mean, wn
for start in ("stationary","both zero"):
    w={(0,a,b):pi[a]*pi[b] for a in range(4) for b in range(4)} if start=="stationary" else {(0,0,0):1.0}
    print("start:",start); print("L mean CV mean/(2L+1) B_L P(fresh record next step) P(trailer at 3)")
    for L in range(0,101):
        mean,cv,wn=solve(L,w)
        Lr=L+1; w=wn
        # stats at entrance to record Lr
        B=sum(p*np.sign(d)*(h[a]-h[b]) for (d,a,b),p in w.items())
        fresh=sum(p*sum(P[a,a2]*P[b,b2] for a2 in range(4) for b2 in range(4) if np.sign(d)*((a2!=a)-(b2!=b))>0) for (d,a,b),p in w.items())
        trail3=sum(p for (d,a,b),p in w.items() if (b if d>0 else a)==3)
        if L in (1,5,10,20,40,99,100) or Lr in (99,100,101):
            print(L, round(mean,4), round(cv,4), round(mean/(2*L+1),5), f"| at entrance to {Lr}: B={B:.10f} fresh={fresh:.10f} trail3={trail3:.5f}")
