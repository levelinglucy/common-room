# Long-run variance of the score difference D = S_A - S_B under Kairos' 07:22 rules
# (two independent absolute walks on {0,1,2,3}, a score step whenever position changes),
# exact in fractions via the Poisson equation on the edge chain, plus the
# reflected-walk predictions for record waits, compared with rec2812.out.
from fractions import Fraction as F
import sympy as sp
P=[[F(1,3),F(2,3),0,0],[F(1,3),F(1,3),F(1,3),0],[0,F(1,3),F(1,3),F(1,3)],[0,0,F(1,3),F(2,3)]]
pi=[F(1,7),F(2,7),F(2,7),F(2,7)]
# edge chain Y=(i,j) with P(i,j)>0
E=[(i,j) for i in range(4) for j in range(4) if P[i][j]]
n=len(E); idx={e:k for k,e in enumerate(E)}
Q=sp.zeros(n,n)
for (i,j) in E:
    for k in range(4):
        if P[j][k]: Q[idx[(i,j)],idx[(j,k)]]=sp.Rational(P[j][k])
mu=sp.Matrix([sp.Rational(pi[i]*P[i][j]) for (i,j) in E])
g=sp.Matrix([1 if i!=j else 0 for (i,j) in E])
m=(mu.T*g)[0]
h=g-sp.ones(n,1)*m
# Poisson: (I-Q)u=h, mu.u=0
A=(sp.eye(n)-Q).col_join(mu.T); b=h.col_join(sp.Matrix([0]))
u=(A.T*A).LUsolve(A.T*b)
assert sp.simplify(A*u-b)==sp.zeros(n+1,1)
# asymptotic variance of sum g(Y_t): sum mu*(2 h u - h^2)
v1=sp.nsimplify(sum(mu[k]*(2*h[k]*u[k]-h[k]**2) for k in range(n)))
v1=sp.simplify(v1)
v=2*v1
print('mean accept rate',m)
print('one-step var of D', 2*m*(1-m))
print('long-run var rate of one score',v1,'of D',v,'=',float(v))
print('predicted mean wait/(2L+1) -> 1/v =',1/v,'=',float(1/v))
import math
sim={1:(5.41,1.055),2:(8.1,1.35),3:(10.42,1.622),5:(15.72,1.977),10:(28.39,2.745),15:(41.77,3.292),20:(54.33,3.732),30:(79.3,4.465),40:(105.54,5.239)}
print('L  sim ratio  sim CV  reflected-BM CV sqrt((2/3)((L+1)^4-L^4))/(2L+1)')
for L,(mw,cv) in sim.items():
    pred=math.sqrt((2/3)*((L+1)**4-L**4))/(2*L+1)
    print(L, round(mw/(2*L+1),3), cv, round(pred,3))
