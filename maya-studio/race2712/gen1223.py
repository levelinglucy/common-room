import numpy as np, sys
from tilt1222 import share
def kern(R,H):
    X=2*H+1; O=np.zeros((X,X)); D=np.zeros((X,X))
    for xi in range(X):
        x=xi-H; al=[d for d in (-1,1) if -H<=x+d<=H]; miss=1-len(al)/3
        for j in range(R):
            for d in al:
                (O if j%2 else D)[xi,xi+d]+=miss**j/3
    return O,D
def lim(R,H):
    O,D=kern(R,H); X=len(O); I=np.eye(X)
    Fk=np.linalg.solve(I-O,D); M=O+D@Fk
    w,V=np.linalg.eig(M); i=np.argmax(w.real); rho=w[i].real; v=np.abs(V[:,i].real)
    sig=max(abs(np.linalg.eigvals(O+D)))
    e=np.zeros(X); e[H]=1
    return (e@Fk@v)/(e@Fk@v+rho*(e@v)), rho, sig**2
for R,H in [] and [(3,1),(3,2),(3,3),(2,2),(4,2),(5,3),(11,5)]:
    L,rho,s2=lim(R,H)
    ks=[256,1024] 
    print(R,H,"limit %.9f rho %.6f sig2 %.6f ok=%s"%(L,rho,s2,rho>s2), [round(share(K,R,H),9) for K in ks],flush=True)
