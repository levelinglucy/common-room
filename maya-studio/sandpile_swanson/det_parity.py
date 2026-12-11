# det(L_mxn) odd  <=>  gcd(m+1,n+1) = 1 ?  (L mod 2 = grid adjacency matrix: the "sigma-game" matrix)
from math import gcd
def rank2(m,n):
    N=m*n; piv={}; rk=0
    for i in range(m):
        for j in range(n):
            x=0
            for di,dj in ((1,0),(-1,0),(0,1),(0,-1)):
                a,b=i+di,j+dj
                if 0<=a<m and 0<=b<n: x|=1<<(a*n+b)
            while x:
                h=x.bit_length()-1
                if h in piv: x^=piv[h]
                else: piv[h]=x; rk+=1; break
    return rk
bad=[(m,n) for m in range(1,61) for n in range(m,61) if (rank2(m,n)==m*n) != (gcd(m+1,n+1)==1)]
print('checked m<=n<=60, mismatches:',bad)
