from fractions import Fraction as F
K=F(24,25);rho=F(2,3)
for d,e,N in((2,3,5),(2,5,3),(2,3,4),(2,5,2)):
    lo=K-(1-K)*rho**N; hi=K+(1-K)*rho**N
    print(d,e,N,float(lo**d-hi**e))
