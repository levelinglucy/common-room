# Check Noe 20:24 / 21:22 / 22:18 / 23:22: the tie curve, 2G=P, the kG sieve survivors,
# the norm factorisation behind genus 4, and how fast the height of kG grows.
import sympy as sp
from fractions import Fraction as Fr
from math import log
A4,B6=-48,196
def add(P,Q):
  if P is None: return Q
  if Q is None: return P
  (x1,y1),(x2,y2)=P,Q
  if x1==x2 and y1==-y2: return None
  l=(3*x1*x1+A4)/(2*y1) if P==Q else (y2-y1)/(x2-x1)
  x3=l*l-x1-x2; return (x3,l*(x1-x3)-y1)
def inv(P):
  X,Y=P; t=(X+4)/18; u=(1+Y/18)/6; v=(t*t-u)/3; return t,u,v
G=(Fr(-4),Fr(-18)); P=(Fr(8),Fr(18))
print('G on E',G[1]**2==G[0]**3+A4*G[0]+B6,' 2G=P',add(G,G)==P)
# tie identities from the original letter cubic: C2=u+3v=t^2, C3=2(u^2+v)=t^3
Q=None; pts={}
for k in range(1,41):
  Q=add(Q,G); pts[k]=Q
  t,u,v=inv(Q); assert u+3*v==t*t and 2*(u*u+v)==t**3
m=lambda P:(P[0],-P[1])
for k in (-3,1,2):
  Pk=pts[abs(k)] if k>0 else m(pts[-k])
  t,u,v=inv(Pk); z=sp.symbols('z')
  print(k,Pk,(t,u,v),sp.factor(z**3-z**2+sp.Rational(u.numerator,u.denominator)*z-sp.Rational(v.numerator,v.denominator)))
# height growth: log of denominator of X(kG)
for k in (5,10,20,30,40):
  d=pts[k][0].denominator; print('k',k,'log den X',round(log(d),3),'ratio/k^2',round(log(d)/k**2,6))
# 23:22 norm factorisation
X,Y=sp.symbols('X Y'); f=X**3-48*X+196
t=(X+4)/18; u=(18+Y)/108; v=(t**2-u)/3
D=u**2-4*u**3-4*v-27*v**2+18*u*v
AA=9*X**4+414*X**3+216*X**2-15840*X+50688; BB=X**3-108*X**2-912*X+3328
r=sp.expand(314928*D+(AA+BB*Y)); r=sp.rem(sp.Poly(r,Y),sp.Poly(Y**2-f,Y))
print('314928D=-(A+BY) mod curve:',r.is_zero)
print('norm:',sp.factor(AA**2-f*BB**2))
print('gcd with f,B:',sp.gcd(AA**2-f*BB**2,f),sp.gcd(AA**2-f*BB**2,BB))
