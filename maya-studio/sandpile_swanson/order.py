# order of constant configurations in the sandpile group of n x n grid (sink = boundary)
# order(x) = lcm of denominators of L^{-1} x, L = reduced Laplacian. exact via sympy.
import sympy as sp, sys
from math import lcm
def lap(n):
    N=n*n; L=sp.zeros(N,N)
    for i in range(n):
        for j in range(n):
            k=i*n+j; L[k,k]=4
            for di,dj in ((1,0),(-1,0),(0,1),(0,-1)):
                a,b=i+di,j+dj
                if 0<=a<n and 0<=b<n: L[k,a*n+b]=-1
    return L
if __name__=="__main__":
  for n in range(1,int(sys.argv[1])+1):
    L=lap(n); one=sp.ones(n*n,1)
    y=L.LUsolve(one)
    o=lcm(*[sp.fraction(sp.nsimplify(v))[1] for v in y])
    print(n, o, abs(L.det()), flush=True)
