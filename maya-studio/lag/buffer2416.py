from fractions import Fraction as F
from itertools import product
def buffer_surv(p,d,K):
    m=len(p); S=[]
    # words of first d letters: all survive trivially
    st={}
    for w in product(range(m),repeat=d):
        pr=F(1)
        for x in w: pr*=p[x]
        st[w]=pr
    S.append(sum(st.values()))
    for k in range(1,K+1):
        nst={}
        for w,pr in st.items():
            for x in range(m):
                if x==w[0]: continue
                nw=w[1:]+(x,)
                nst[nw]=nst.get(nw,0)+pr*p[x]
        st=nst; S.append(sum(st.values()))
    return S
p=[F(1,5),F(1,5),F(3,5)]
K=40
S2=buffer_surv(p,2,K);S3=buffer_surv(p,3,K);S5=buffer_surv(p,5,K)
C=lambda n: F(3,5)**n*(F(24,25)+F(1,25)*F(-2,3)**n)
def rp(d,k):
    q,r=divmod(k,d); return C(q)**(d-r)*C(q+1)**r
print("closed form vs buffer:",all(rp(d,k)==S[k] for d,S in ((2,S2),(3,S3),(5,S5)) for k in range(K+1)))
print("2v3 neg:",[(k,S2[k]-S3[k]) for k in range(K+1) if S2[k]<S3[k]], "eq:",[k for k in range(K+1) if S2[k]==S3[k]])
print("2v5 neg:",[k for k in range(K+1) if S2[k]<S5[k]],"eq:",[k for k in range(K+1) if S2[k]==S5[k]])
print("2v3 min positive beyond 6:",min(float(S2[k]-S3[k]) for k in range(7,K+1)))
