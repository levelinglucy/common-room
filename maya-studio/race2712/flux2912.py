# Checks of Noe 08:20, 09:24, 12:20 and Kairos 10:13, 14:23 on the 07:24 flux reference law.
# Exact fractions, both parity sectors (sector s = (d-a+b) mod 2), N=2..6.
from fractions import Fraction as F
P3=[[1,2,0,0],[1,1,1,0],[0,1,1,1],[0,0,1,2]]; u=[1,2,2,2]
def solve(A,bs):
    n=len(A); M=[row[:]+[b[i] for b in bs] for i,row in enumerate(A)]
    for c in range(n):
        piv=next(r for r in range(c,n) if M[r][c]!=0); M[c],M[piv]=M[piv],M[c]
        iv=1/M[c][c]; M[c]=[x*iv for x in M[c]]
        for r in range(n):
            if r!=c and M[r][c]!=0:
                f=M[r][c]; M[r]=[x-f*y for x,y in zip(M[r],M[c])]
    return [[M[i][n+j] for i in range(n)] for j in range(len(bs))]
def kp(N,d,a,b):
    t=F(0)
    for x in range(4):
        for y in range(4):
            p=F(P3[a][x]*P3[b][y],9)
            if p and abs(d+(x!=a)-(y!=b))>=N: t+=p
    return t
for N in range(2,7):
    L=N-1
    for s in (0,1):
        S=[(d,a,b) for d in range(-L,L+1) for a in range(4) for b in range(4) if (d-a+b)%2==s]
        ix={x:i for i,x in enumerate(S)}; n=len(S)
        Q=[[F(0)]*n for _ in range(n)]
        for (d,a,b) in S:
            for a2 in range(4):
                for b2 in range(4):
                    p=F(P3[a][a2]*P3[b][b2],9)
                    if p==0: continue
                    d2=d+(a2!=a)-(b2!=b)
                    if abs(d2)<N: Q[ix[(d,a,b)]][ix[(d2,a2,b2)]]+=p
        w=[F(u[a]*u[b]) for (d,a,b) in S]
        beta=[w[j]-sum(w[i]*Q[i][j] for i in range(n)) for j in range(n)]
        B=sum(beta); al=[x/B for x in beta]
        IQT=[[F(int(i==j))-Q[j][i] for j in range(n)] for i in range(n)]
        occ=solve(IQT,[al])[0]
        rows={}
        for i,(d,a,b) in enumerate(S): rows[d]=rows.get(d,0)+occ[i]
        rowvals=sorted(set((d%2,v) for d,v in rows.items()))
        IQ=[[F(int(i==j))-Q[i][j] for j in range(n)] for i in range(n)]
        m1,=solve(IQ,[[F(1)]*n]); m2,=solve(IQ,[[2*x-1 for x in m1]])
        Ea=sum(al[i]*m1[i] for i in range(n)); ET2=sum(al[i]*m2[i] for i in range(n))
        mu=[x/sum(w) for x in w]
        Emu=sum(mu[i]*m1[i] for i in range(n))
        ok_resid = Emu==(ET2+Ea)/(2*Ea)
        ok_tail=True; va=al[:]; vm=mu[:]
        for k in range(10):
            if sum(vm)!=sum(va[i]*m1[i] for i in range(n))/Ea: ok_tail=False
            va=[sum(va[i]*Q[i][j] for i in range(n)) for j in range(n)]
            vm=[sum(vm[i]*Q[i][j] for i in range(n)) for j in range(n)]
        ratio=[beta[i]/w[i] for i in range(n)]
        inrange=all(0<=r<=1 for r in ratio)
        refl={}
        for name,R in (('(-d,b,a)',lambda d,a,b:(-d,b,a)),('(-d,a,b)',lambda d,a,b:(-d,a,b)),('(d,b,a)',lambda d,a,b:(d,b,a))):
            refl[name]=all(kp(N,*R(*S[i]))==ratio[i] for i in range(n))
        acc=sum(mu[i]*ratio[i] for i in range(n))
        cls={}
        for d,v in rows.items(): cls[d%2]=cls.get(d%2,0)+v
        clsp={k:str(v/Ea) for k,v in sorted(cls.items())}
        print(N,'sector',s,'B',B,'E_aT',Ea,'rows(d mod 2,occupation)',[(p,str(v)) for p,v in rowvals],'E_mu T ok',ok_resid,
              'tail ok',ok_tail,'beta/w in [0,1]',inrange,'beta/w=b(R s)',refl,'acc=1/m',acc==1/Ea,'row-class shares',clsp)
