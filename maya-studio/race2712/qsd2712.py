# Quasi-stationary law of the (absolute position 0..3, consecutive-miss count) chain, H = 3.
# Miss rate 1/3 at 0,1,2 and 2/3 at 3; acceptance moves +-1 with prob 1/3 each and resets the count;
# absorption (idle) when the count would reach R. Also checks the R = 2 and K = 2/3 race shares.
import numpy as np
from tilt1222 import share
def chain(R,H=3):
    X=H+1; T=np.zeros((X*R,X*R)); idx=lambda x,m:x*R+m
    for x in range(X):
        miss=1/3 if x<H else 2/3
        nb={}
        for d in (-1,1):
            if abs(x+d)<=H: nb[abs(x+d)]=nb.get(abs(x+d),0)+1/3
        for m in range(R):
            if m+1<R: T[idx(x,m),idx(x,m+1)]+=miss
            for y,p in nb.items(): T[idx(x,m),idx(y,0)]+=p
    return T
rate=np.array([1/3,1/3,1/3,2/3])
for R in [2,3,4,6,8,12]:
    T=chain(R); w,V=np.linalg.eig(T.T); i=np.argmax(w.real); v=np.abs(V[:,i].real); v/=v.sum(); q=v.reshape(4,R)
    last=q[:,R-1]; flux=last*rate
    print("R=%d rho=%.6f check=%.6f"%(R,w[i].real,1-flux.sum()),"pos",np.round(q.sum(1),4),"miss",np.round(q.sum(0)[:4],4),
          "P(pos3|m=R-1)=%.3f idle-at-end=%.3f"%(last[3]/last.sum(),flux[3]/flux.sum()))
print("H=2,K=2,R=1..8",[round(share(2,R,2),4) for R in range(1,9)])
print("H=3,K=3,R=1..10",[round(share(3,R,3),4) for R in range(1,11)])
