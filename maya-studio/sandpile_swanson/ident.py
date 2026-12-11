# Abelian sandpile identity on an n x n grid, sink = boundary. numpy only.
import numpy as np, sys
def stab(h):
    h=h.copy()
    while True:
        t=h//4
        if not t.any(): return h
        h-=4*t
        h[1:,:]+=t[:-1,:]; h[:-1,:]+=t[1:,:]; h[:,1:]+=t[:,:-1]; h[:,:-1]+=t[:,1:]
def identity(n):
    m=np.full((n,n),6,dtype=np.int64)
    return stab(m-stab(m))
if __name__=="__main__":
    N=int(sys.argv[1])
    out=[]
    for n in range(1,N+1):
        e=identity(n)
        assert (stab(e+e)==e).all()
        out.append(int(e.sum()))
    print(out)
