from fractions import Fraction as F
def Cs(p,n):
    v=list(p);out=[F(1)]
    for i in range(n):
        v=[(sum(v)-v[j])*p[j] for j in range(len(p))];out.append(sum(v))
    return out
def surv(C,d,k):
    q,r=divmod(k,d);return C[q]**(d-r)*C[q+1]**r
for num in range(1,40):
    eps=F(num,240)  # up to 39/240 < 1/6
    p=[F(1,3)-eps,F(1,3)-eps,F(1,3)+2*eps];C=Cs(p,60)
    rev=[k for k in range(120) if surv(C,2,k)<surv(C,3,k)]
    print(num, float(eps), rev)
