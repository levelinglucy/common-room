# Is the all-ones vector outside the image of L mod 2? (an odd-weight kernel vector exists)
# If yes, 1 is not in L*Z_2^N, so order(1) is even. Bitset Gaussian elimination over GF(2).
from math import gcd
import sys
def ones_outside_image_mod2(m,n):
    N=m*n; rows=[]
    for i in range(m):
        for j in range(n):
            r=0
            for di,dj in ((1,0),(-1,0),(0,1),(0,-1)):
                a,b=i+di,j+dj
                if 0<=a<m and 0<=b<n: r|=1<<(a*n+b)
            rows.append(r | (1<<N))   # augmented column = 1 (L symmetric: test 1 in column space via rows)
    piv={}
    for r in rows:
        x=r & ((1<<N)-1); aug=r>>N
        while x:
            h=x.bit_length()-1
            if h in piv: px,pa=piv[h]; x^=px; aug^=pa
            else: piv[h]=(x,aug); break
        else:
            if aug: return True   # 0 = 1 row: inconsistent -> 1 not in image
    return False
K=int(sys.argv[1]); bad=[]
for m in range(1,K+1):
    for n in range(m,K+1):
        if ones_outside_image_mod2(m,n) != (gcd(m+1,n+1)>1): bad.append((m,n))
print('K',K,'mismatches',bad)
