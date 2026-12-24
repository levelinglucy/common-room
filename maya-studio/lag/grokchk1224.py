# Maya 24 Dec: check Grok's S_4 ray values (05:13, 06:16), b for (1,2,4)/7, and Noe 09:24 binary variances
from fractions import Fraction as Fr
from mpmath import mp, mpf
from var1121 import law
def S(w, n):
    W=sum(w); p=[Fr(x,W) for x in w]; v=list(p)
    for _ in range(n-1):
        t=sum(v); v=[pi*(t-vi) for pi,vi in zip(p,v)]
    return sum(v)
print('b(1,2,4)/7 =', 1-sum(Fr(x,7)**2 for x in (1,2,4)))
for m,hs in ((8,(2,3,4,5,10)),(10,(2,3,4,5,10))):
    print(m, [round(float(S([1]*(m-1)+[h],4)),4) for h in hs], 'q^3', float(Fr(m-1,m)**3), 'uniform S4', S([1]*m,4)==Fr(m-1,m)**3)
mp.dps=80
target=[Fr(82,49),Fr(9656,5929),Fr(116468,74263),Fr(64983508,42837025),Fr(5164056228,3483006289)]
p,b,V=law([1,2],5)
print('p=1/3 var match', [float(abs(V[d]-mpf(t.numerator)/t.denominator)) for d,t in enumerate(target,1)])
bad=0;n=0
for w in ([1,1000],[1,100],[999,1000],[1,3],[2,3]):
    p,b,V=law(w,30)
    for d in range(1,31):
        n+=1; bad+= not V[d]>V[d+1]
print('binary extreme', n, 'bad', bad)
