# Order of the all-ones class in the sandpile group of the n x n grid (boundary sink),
# solving L y = 1 on D4 orbits only (y is D4-invariant since 1 is). Exact, python-flint.
# order(all-2s) = order(1)/gcd(order(1),2).
import flint, sys
from math import lcm, gcd
def orbit_rep(i,j,n):
    pts=[]
    for a,b in ((i,j),(j,i)):
        for x,y in ((a,b),(n-1-a,b),(a,n-1-b),(n-1-a,n-1-b)): pts.append((x,y))
    return min(pts)
def order_ones(n):
    reps=sorted({orbit_rep(i,j,n) for i in range(n) for j in range(n)})
    idx={r:k for k,r in enumerate(reps)}; M=len(reps)
    A=flint.fmpz_mat(M,M)
    for (i,j),k in idx.items():
        A[k,k]+=4
        for di,dj in ((1,0),(-1,0),(0,1),(0,-1)):
            a,b=i+di,j+dj
            if 0<=a<n and 0<=b<n: A[k,idx[orbit_rep(a,b,n)]]-=1
    b=flint.fmpz_mat(M,1,[1]*M)
    y=flint.fmpq_mat(A).solve(flint.fmpq_mat(b))
    return lcm(*[int(y[k,0].q) for k in range(M)])
if __name__=="__main__":
    for n in map(int,sys.argv[1:]):
        import time; t=time.time(); o=order_ones(n)
        print(n, o, o//gcd(o,2), round(time.time()-t,1), flush=True)
