import mpmath as mp
mp.mp.dps=60
def Cs(p,n):
    # chain of n+1 letters no adjacent equal: DP on last letter
    v=[x for x in p]; out=[mp.mpf(1)]
    for i in range(n):
        v=[sum(v[j] for j in range(len(p)) if j!=i2)*p[i2] for i2 in range(len(p))]
        out.append(sum(v))
    return out
def moments(p,d,Kmax,C):
    M=W=mp.mpf(0)
    for k in range(Kmax):
        q,r=divmod(k,d); s=C[q]**(d-r)*C[q+1]**r
        M+=s; W+=k*s
    return M, M+2*W-M*M
# near-vertex
print("near vertex")
for u in ([1],[1,2],[1,2,7]):
  for h in (mp.mpf('1e-4'),mp.mpf('1e-6')):
    p=[1-h]+[h*x/sum(u) for x in u]
    C=Cs(p,2000)
    row=[]
    for d in range(1,6):
        M1,V1=moments(p,d,2000,C);M2,V2=moments(p,d+1,2000,C)
        cm=2**d-1; cv=(2*d+3)*2**d-4*d-3
        row.append((d, mp.nstr((M1-M2)/h**d/cm,8), mp.nstr((V1-V2)/h**d/cv,8)))
    print(u,mp.nstr(h,2),row)
# ratio as weighted mean of 2j-1
from fractions import Fraction as F
for d in range(1,9):
    wm=F(sum((2*d+2*r-1)*2**(d-r) for r in range(1,d+1)),sum(2**(d-r) for r in range(1,d+1)))
    print(d, wm==F((2*d+3)*2**d-4*d-3,2**d-1), wm)
