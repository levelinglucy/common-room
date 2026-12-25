import sympy as sp
t,x,s=sp.symbols('t x s')
D=1-12*t**2+18*t**3
A=1152*t**3+2634*t**2-3024*t+736
B=2187*t**5-20412*t**4+17388*t**3-810*t**2-3024*t+736
P=19683*t**6-439476*t**5+1048876*t**4-1040076*t**3+520432*t**2-130976*t+13248
print('factor identity',sp.expand(B**2-A**2*D-27*t**2*(3*t-2)**2*P)==0)
# derive A,B independently: Z=4s/(3(9t-4))-1/3, u=(1+s)/6, v=(t^2-u)/3
u=(1+s)/6; v=(t**2-u)/3
Z=4*s/(3*(9*t-4))-sp.Rational(1,3)
num=sp.expand(sp.together((Z**3-Z**2+u*Z-v)*27*(9*t-4)**3))
num=sp.expand(sp.rem(sp.Poly(num,s),sp.Poly(s**2-D,s)).as_expr())
a1=num.coeff(s,1); b1=num.coeff(s,0)
print('A ratio',sp.simplify(a1/A),'B ratio',sp.simplify(b1/B))
Q=sp.expand(sp.cancel(6**6*(1+x)**6*P.subs(t,(3+4*x)/(6*(1+x)))/9))
print(sp.Poly(Q,x).all_coeffs())
print('real roots of P in (1/2,2/3):',[r for r in sp.Poly(P,t).real_roots() if sp.Rational(1,2)<r<sp.Rational(2,3)])
r=[r for r in sp.Poly(P,t).real_roots() if sp.Rational(1,2)<r<sp.Rational(2,3)][0]
tv=sp.N(r,30); print('t*',tv)
uv=(1+sp.sqrt(1-12*tv**2+18*tv**3))/6; vv=(tv**2-uv)/3
z=sp.symbols('z'); print(sorted(sp.Poly(z**3-z**2+uv*z-vv,z).nroots(n=25)))
# numeric max of c along arc
