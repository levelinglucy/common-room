import numpy as np, sys
sys.argv=['x']
from gen1223 import kern
def chk(R,H=3):
    D_,O_=None,None
    O,Dk=kern(R,H)   # O: odd miss (Noe B), Dk: even (Noe A)
    A=Dk; B=O; C=A+B; Dm=A-B; X=len(A); I=np.eye(X)
    U=np.linalg.solve(I-B,A); M=B+A@U
    Hm=np.linalg.solve(I-B,B+C@Dm)
    w,V=np.linalg.eig(Hm); i=np.argmax(w.real); r=w[i].real; y=np.abs(V[:,i].real)
    W=(I+Dm)@y; u=(r*I+Dm)@y
    res1=np.abs(M@W-r*W).max(); res2=np.abs(U@W-u).max()
    sim=np.abs(M@(I+Dm)-(I+Dm)@Hm).max()
    wc,Vc=np.linalg.eig(C.T); j=np.argmax(wc.real); c=wc[j].real; v=np.abs(Vc[:,j].real)
    beta=(v@B@y)/(v@y)
    idres=(r-c*c)-(1-c)**2*beta/(1-beta)
    e=np.zeros(X); e[H]=1
    L=(e@U@W)/(e@U@W+r*(e@W))
    edge=(U@W-r*W).min()
    rM=max(abs(np.linalg.eigvals(M)))
    return L,r,rM,c,res1,res2,sim,idres,edge,(1-np.abs(C.sum(1))).min()
for R in [2,3,4,5,6,8,12,16]:
    print(R,"L=%.10f r=%.8f rhoM=%.8f c=%.8f c2=%.8f |Mw-rw|=%.1e |Uw-u|=%.1e sim=%.1e idres=%.1e minedge=%.2e"%chk(R)[:9][:2]+()if False else "", end="")
    L,r,rM,c,a,b,s,idr,ed,_=chk(R)
    print(R,"L=%.10f r=%.8f rhoM=%.8f c^2=%.8f resid %.1e %.1e %.1e id %.1e minedge %.2e"%(L,r,rM,c*c,a,b,s,idr,ed))
