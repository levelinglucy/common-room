import numpy as np, math, sys
from fractions import Fraction as Fr
def kernel(R,H):
    X=2*H+1
    # T[x,t, o, x'] : weight of gap starting at x with turn t, accepted by o, landing x'
    T=np.zeros((X,2,2,X))
    for xi in range(X):
        x=xi-H
        allowed=[d for d in (-1,1) if -H<=x+d<=H]
        m=1/3+(2-len(allowed))/3
        for t in range(2):
            for j in range(R):
                o=(t+j)%2
                for d in allowed:
                    T[xi,t,o,xi+d]+=m**j/3
    return T
def share(K,R,H):
    X=2*H+1;T=kernel(R,H)
    # state P[a, x, t]; t=next turn ; next turn after accept by o is 1-o
    P=np.zeros((K,X,2)); P[0,H,0]=1.0
    logs=0.0; A=0.0;B=0.0  # accumulate scaled
    for n in range(0,2*K-1):
        # step
        Q=np.zeros((K+1,X,2)); 
        # accept by A: a->a+1, new t=1 ; by B: a same, new t=0
        WA=np.einsum('axt,txy->ay',P,T[:,:,0,:].transpose(1,0,2))
        WB=np.einsum('axt,txy->ay',P,T[:,:,1,:].transpose(1,0,2))
        Q[1:,:,1]+=WA; Q[:K,:,0]+=WB
        n1=n+1
        # A wins when a==K
        A+=Q[K].sum()*math.exp(0)*np.exp(logs) if False else 0
        a_w=Q[K].sum(); 
        b_idx=n1-K
        b_w=Q[b_idx].sum() if 0<=b_idx<K else 0.0
        if b_idx>=0 and b_idx<=K: 
            if b_idx<K: Q[b_idx]=0
        A_l=(a_w,logs); B_l=(b_w,logs)
        yield_vals=(a_w,b_w,logs)
        Q=Q[:K]
        s=Q.sum()
        globals().setdefault('acc',[]).append(yield_vals)
        if s==0: break
        P=Q/s; logs+=math.log(s)
    acc=globals().pop('acc')
    mx=max(l+math.log(a+b) for a,b,l in acc if a+b>0)
    A=sum(a*math.exp(l-mx) for a,b,l in acc if a>0); B=sum(b*math.exp(l-mx) for a,b,l in acc if b>0)
    return A/(A+B)
if __name__=="__main__":
    R,H=int(sys.argv[1]),int(sys.argv[2])
    for K in [int(k) for k in sys.argv[3:]]:
        sh=share(K,R,H); print(K, round(sh,6), round((sh-.5)*math.sqrt(K),5), flush=True)

def finish_stats(K,R,H):
    share(K,R,H)
    return None
