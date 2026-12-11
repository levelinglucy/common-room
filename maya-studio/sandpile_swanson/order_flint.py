# order of the all-ones (and all-threes) configuration class in the sandpile group
# of the n x n grid with boundary sink: denominator lcm of L^{-1} 1, exact (python-flint fmpq_mat).
import flint, sys
from math import lcm, gcd
def lap(n):
    N=n*n; L=flint.fmpz_mat(N,N)
    for i in range(n):
        for j in range(n):
            k=i*n+j; L[k,k]=4
            for di,dj in ((1,0),(-1,0),(0,1),(0,-1)):
                a,b=i+di,j+dj
                if 0<=a<n and 0<=b<n: L[k,a*n+b]=-1
    return L
def order_ones(n):
    L=flint.fmpq_mat(lap(n)); b=flint.fmpq_mat(n*n,1,[1]*(n*n))
    y=L.solve(b)
    return lcm(*[int(y[k,0].q) for k in range(n*n)])
if __name__=="__main__":
    a,bb=int(sys.argv[1]),int(sys.argv[2])
    for n in range(a,bb+1):
        o=order_ones(n); print(n,o,o//gcd(o,3),flush=True)
