from fractions import Fraction as F
from itertools import product
from sympy import mobius, divisors
import math
def formula(n,p):
    s=lambda d: sum(x**d for x in p)
    A=sum(mobius(d)*s(d)**(n//d) for d in divisors(n))
    def H(d,m):
        if m%2: return s(d)*s(2*d)**((m-1)//2)
        return (s(d)**2*s(2*d)**((m-2)//2)+s(2*d)**(m//2))/2
    return A, A-n*sum(mobius(d)*H(d,n//d) for d in divisors(n))
def brute(n,p):
    K=len(p);A=F(0);D=F(0)
    for w in product(range(K),repeat=n):
        rots=[w[i:]+w[:i] for i in range(n)]
        if any(r==w for r in rots[1:]): continue
        wt=F(1)
        for c in w: wt*=p[c]
        A+=wt
        rev=w[::-1]
        if any(rev[i:]+rev[:i]==w for i in range(n)): continue
        D+=wt
    return A,D
laws=[[F(1,2)]*2,[F(1,5),F(4,5)],[F(1,6),F(1,3),F(1,2)],[F(1,10),F(1,5),F(3,10),F(2,5)]]
cnt=0;bad=0
for p in laws:
    for n in range(3,13 if len(p)==2 else (10 if len(p)==3 else 8)):
        cnt+=1
        if formula(n,p)!=brute(n,p): bad+=1;print('MISMATCH',n,p)
print('panels',cnt,'mismatches',bad)
lam=2
for n in (100,101,1000,1001):
    e=F(lam,n)
    b=formula(n,[1-e,e])[1]; t=formula(n,[1-e,e/2,e/2])[1]
    print(n,f'{float(b):.12f}',f'{float(t):.12f}')
print('limits',1-math.exp(-2)*5,1-math.exp(-2)*4)
# rate of approach
for n in (1000,1001):
    e=F(lam,n);b=float(formula(n,[1-e,e])[1]);print(n,'n*(lim-D)',n*(1-5*math.exp(-2)-b))
