# Independent route: A065072(r) from Kasteleyn's product for domino tilings of the 2r x 2r square,
# T = prod_{j,k=1..r} (4cos^2(j pi/(2r+1)) + 4cos^2(k pi/(2r+1))) = 2^r * A065072(r)^2.
# Exact: P(x) = prod_j (x - 4cos^2(j pi/(2r+1))) has integer coefficients (built in arb, rounded, checked),
# and prod_{j,k}(a_j + a_k) = (-1)^{r*r} Res(P(x), P(-x)).
import flint
from flint import arb, fmpz_poly, ctx
from math import isqrt
def P(r):
    ctx.prec = 64 + 8*r*r//1 if r<40 else 64+400*r
    N=2*r+1
    coeffs=[arb(1)]
    for j in range(1,r+1):
        a=4*arb.cos_pi(arb(j)/N)**2
        new=[arb(0)]*(len(coeffs)+1)
        for i,c in enumerate(coeffs):
            new[i+1]+=c; new[i]-=a*c
        coeffs=new
    ints=[]
    for c in coeffs:
        m=c.mid().unique_fmpz() if False else None
        lo=int(c.mid().floor().unique_fmpz()); 
        # nearest integer, check radius small
        z=int((c.mid()+arb(0.5)).floor().unique_fmpz())
        assert abs(float((c - z).mid()))<1e-6 and float(c.rad())<1e-3, (r,c)
        ints.append(z)
    return fmpz_poly(ints)
def a065072(r):
    if r==0: return 1
    p=P(r); q=fmpz_poly([c*(-1)**i for i,c in enumerate(p.coeffs())])
    T=int(p.resultant(q))*(-1)**(r*r)
    assert T>0 and T % 2**r==0
    s=T//2**r; a=isqrt(s); assert a*a==s
    return a
if __name__=="__main__":
    d={}
    for l in open('b065072.txt'):
        if l.strip() and l[0].isdigit(): k,v=l.split(); d[int(k)]=int(v)
    bad=[k for k in d if k<=70 and a065072(k)!=d[k]]
    print('checked',len([k for k in d if k<=70]),'bad',bad)
