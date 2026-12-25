# Check Noe 17:19 (ternary sign theorem) and 18:24 (c=2/5 slice) by brute-force word sums.
import sympy as sp, itertools
from fractions import Fraction as Fr
a,b=sp.symbols('a b'); c=1-a-b; p=[a,b,c]
u=a*b+b*c+c*a; v=a*b*c
C2e=sum(p[i]*p[j]*p[k] for i,j,k in itertools.product(range(3),repeat=3) if i!=j and j!=k)
C3e=sum(p[i]*p[j]*p[k]*p[l] for i,j,k,l in itertools.product(range(3),repeat=4) if i!=j and j!=k and k!=l)
print('C2=u+3v:',sp.expand(C2e-(u+3*v))==0,' C3=2(u^2+v):',sp.expand(C3e-2*(u**2+v))==0)
x,U,t=sp.symbols('x U t')
F=lambda U,V:4*(U**2+V)**2-(U+3*V)**3
print('two-equal:',sp.factor(F(2*x-3*x**2,x**2*(1-2*x))))
print('T=0 line:',sp.factor(F(U,U/3-sp.Rational(2,27))))
T=sum((q-sp.Rational(1,3))**3 for q in p)
print('T=3v-u+2/9:',sp.expand(T-(3*v-u+sp.Rational(2,9)))==0)
P=sp.expand(F(t+sp.Rational(6,25),2*t/5)); print('slice quartic:',P)
print('real roots:',[r.evalf(8) for r in sp.real_roots(sp.Poly(P,t))])
def brute(pp):
  c2=sum(pp[i]*pp[j]*pp[k] for i,j,k in itertools.product(range(3),repeat=3) if i!=j and j!=k)
  c3=sum(pp[i]*pp[j]*pp[k]*pp[l] for i,j,k,l in itertools.product(range(3),repeat=4) if i!=j and j!=k and k!=l)
  return c3**2-c2**3
for aa in [Fr(1,100),Fr(3,20),Fr(3,10),Fr(9,20),Fr(59,100)]:
  print(aa, brute([aa,Fr(3,5)-aa,Fr(2,5)]))
# census on 240ths
for N in (120,240):
  tot=neg=0
  for i in range(1,N):
    for j in range(i,N):
      k=N-i-j
      if k<j: continue
      if i==j==k: continue
      q=[Fr(i,N),Fr(j,N),Fr(k,N)]; uu=q[0]*q[1]+q[1]*q[2]+q[0]*q[2]; vv=q[0]*q[1]*q[2]
      tot+=1; neg+=F(uu,vv)<0
  print(N,tot,neg)
