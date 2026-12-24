import mpmath as mp
mp.mp.dps=80
exec(open('vertex2416.py').read().split('# near-vertex')[0])
def surv(C,d,k):
    q,r=divmod(k,d); return C[q]**(d-r)*C[q+1]**r
print("near uniform variance")
for m in (2,3,4,6):
  b=mp.mpf(m-1)/m; a=mp.mpf(1)/(m-1)
  for direc in ([m-1]+[-1]*(m-1), [1,-1]+[0]*(m-2)):
    eps=mp.mpf('1e-12')
    dl=[eps*x for x in direc]; p=[mp.mpf(1)/m+x for x in dl]; H=sum(x*x for x in dl)
    C=Cs(p,700); row=[]
    for d in range(1,6):
        M1,V1=moments(p,d,700,C);M2,V2=moments(p,d+1,700,C)
        D=(1+a)**2*b**(d+1)/(m*(1-b)*(1+a*b**d)*(1+a*b**(d+1)))
        Q=D*(d*(1-a*b**d)/(1+a*b**d)+(d+1)*(1-a*b**(d+1))/(1+a*b**(d+1)))
        row.append(mp.nstr((M1-M2)/H/D,10)+"/"+mp.nstr((V1-V2)/H/Q,10))
    print(m,direc[:3],row)
print("ternary plateau d=3,e=4 (k=8,9) and d=2,e=3? (2e=6<=k<=6)")
for s in (1,-1):
    eps=mp.mpf('1e-6')*s; dl=[-eps,-eps,2*eps]; p=[mp.mpf(1)/3+x for x in dl]
    T=sum(x**3 for x in dl); C=Cs(p,30)
    print("sign",s,"C3^2-C2^3 / (-(16/81)T) =",mp.nstr((C[3]**2-C[2]**3)/(-mp.mpf(16)/81*T),8))
    for d,e in ((3,4),(2,3),(4,5),(4,6)):
        neg=[k for k in range(0,4*e) if surv(C,d,k)<surv(C,e,k)]
        print("  ",d,e,"reversed k:",neg)
