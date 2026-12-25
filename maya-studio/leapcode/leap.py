import random
from fractions import Fraction as F
def jdn_greg(y,m,d):
    a=(14-m)//12; y2=y+4800-a; m2=m+12*a-3
    return d+(153*m2+2)//5+365*y2+y2//4-y2//100+y2//400-32045
def jdn_jul(y,m,d):
    a=(14-m)//12; y2=y+4800-a; m2=m+12*a-3
    return d+(153*m2+2)//5+365*y2+y2//4-32083
days=['Mon','Tue','Wed','Thu','Fri','Sat','Sun']
j1=jdn_jul(1642,12,25); j2=jdn_greg(1643,1,4)
print("P1 JDN", j1, j2, days[j1%7])
print("   Newton death 20 Mar 1726/7 Jul vs 31 Mar 1727 Greg:", jdn_jul(1727,3,20)==jdn_greg(1727,3,31))
def ptp(pattern):
    n=len(pattern); mean=F(sum(pattern),n); D=F(0); lo=hi=F(0)
    for p in pattern:
        D+=p-mean; lo=min(lo,D); hi=max(hi,D)
    return float(hi-lo)
greg=[1 if (y%4==0 and (y%100!=0 or y%400==0)) else 0 for y in range(400)]
stur=[(n+1)*97//400 - n*97//400 for n in range(400)]
jul=[1 if y%4==0 else 0 for y in range(4)]
pers=[(n+1)*8//33 - n*8//33 for n in range(33)]
revj=[1 if (y%4==0 and (y%100!=0 or y%900 in (200,600))) else 0 for y in range(900)]
for name,p in [("Gregorian",greg),("Sturmian97/400",stur),("Julian",jul),("33-yr 8/33",pers),("Revised Julian",revj)]:
    print(f"{name:16s} leaps {sum(p)}/{len(p)} mean {365+sum(p)/len(p):.6f}  ptp {ptp(p):.4f} d")
random.seed(2512); best=9; worse=0
for t in range(20000):
    q=[1]*97+[0]*303; random.shuffle(q); v=ptp(q); best=min(best,v); worse+= v>=ptp(stur)-1e-12
print("P4 random 20000: min ptp", round(best,4), "all >= sturmian:", worse==20000)
# local search for low ptp
q=greg[:]; cur=ptp(q)
for it in range(20000):
    i,j=random.randrange(400),random.randrange(400)
    if q[i]!=q[j]:
        q[i],q[j]=q[j],q[i]; v=ptp(q)
        if v<=cur: cur=v
        else: q[i],q[j]=q[j],q[i]
print("   hill-climb from Gregorian: ptp", round(cur,4))
tropical=365.24219
print("P5 Julian drift 325->1582:", round((365.25-tropical)*(1582-325),3), "days")
# Gregorian vs tropical over 400y, and secular drift
print("   Gregorian excess per 400y vs 365.24219:", round((365.2425-tropical)*400,3),"days; vs 365.2424 (vernal-equinox yr):",round((365.2425-365.2424)*400,3))
