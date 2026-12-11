# Swanson / Florescu et al. open question: when is order(1_{mxn}) = order(2_{mxn}) vs 2*order(2_{mxn})?
# order(1) = lcm of denominators of L^{-1} 1 (Prop 5.1(4)); order(2) = order(1)/gcd(order(1),2).
# Uses up-down/left-right symmetry (Z2xZ2 orbits) to shrink the system; exact via python-flint.
import flint, sys, json
from math import lcm, gcd
def rep(i,j,m,n): return (min(i,m-1-i), min(j,n-1-j))
def order_ones(m,n):
    reps=sorted({rep(i,j,m,n) for i in range(m) for j in range(n)})
    idx={r:k for k,r in enumerate(reps)}; M=len(reps)
    A=flint.fmpz_mat(M,M)
    for (i,j),k in idx.items():
        A[k,k]+=4
        for di,dj in ((1,0),(-1,0),(0,1),(0,-1)):
            a,b=i+di,j+dj
            if 0<=a<m and 0<=b<n: A[k,idx[rep(a,b,m,n)]]-=1
    y=flint.fmpq_mat(A).solve(flint.fmpq_mat(M,1,[1]*M))
    return lcm(*[int(y[k,0].q) for k in range(M)])
if __name__=="__main__":
    K=int(sys.argv[1]); res={}
    for m in range(1,K+1):
        for n in range(m,K+1):
            res[f"{m}x{n}"]=str(order_ones(m,n))
    json.dump(res,open(f'rect_1_{K}.json','w'))
