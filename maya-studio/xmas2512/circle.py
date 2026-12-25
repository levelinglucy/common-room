from fractions import Fraction as F
import sympy as sp
n=8
# hitting time h[j] to 0 for lazy walk, step -1,0,+1 each 1/3
h=sp.symbols('h1:%d'%n)
H=[0]+list(h)
eqs=[sp.Eq(H[j],1+sp.Rational(1,3)*(H[(j-1)%n]+H[j]+H[(j+1)%n])) for j in range(1,n)]
sol=sp.solve(eqs,h)
hv=[0]+[sol[x] for x in h]
print('hit from 1..7',hv[1:])
# return time counting all steps from start, return after at least one nonzero step
# from 0: hold w.p.1/3 (count step, still at 0, not yet left), else move to +-1
# E0 = 1 + 1/3 E0 + 2/3 h1
E0=sp.solve(sp.Eq(sp.Symbol('E'),1+sp.Rational(1,3)*sp.Symbol('E')+sp.Rational(2,3)*hv[1]),sp.Symbol('E'))[0]
print('E counting holds before leaving',E0)
print('E counting from first nonzero step',1+hv[1])
print('Kac plain first return (hold counts)',1+sp.Rational(1,3)*0+sp.Rational(2,3)*hv[1])
# simulate
import random
random.seed(1)
tot=0;N=200000
for _ in range(N):
    x=0;t=0;left=False
    while True:
        s=random.choice((-1,0,1));t+=1;x=(x+s)%n
        if x!=0:left=True
        elif left:break
    tot+=t
print('sim',tot/N)
