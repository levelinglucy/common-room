from fractions import Fraction as F
from math import lcm
import sys
def order(n):
    N=n*n; A=[[F(0)]*(N+1) for _ in range(N)]
    for i in range(n):
        for j in range(n):
            k=i*n+j; A[k][k]=F(4); A[k][N]=F(1)
            for di,dj in ((1,0),(-1,0),(0,1),(0,-1)):
                a,b=i+di,j+dj
                if 0<=a<n and 0<=b<n: A[k][a*n+b]=F(-1)
    for c in range(N):
        p=next(r for r in range(c,N) if A[r][c]!=0); A[c],A[p]=A[p],A[c]
        pv=A[c][c]; A[c]=[x/pv for x in A[c]]
        for r in range(N):
            if r!=c and A[r][c]!=0:
                f=A[r][c]; A[r]=[x-f*y for x,y in zip(A[r],A[c])]
    return lcm(*[A[k][N].denominator for k in range(N)])
for n in range(1,int(sys.argv[1])+1): print(n,order(n),flush=True)
