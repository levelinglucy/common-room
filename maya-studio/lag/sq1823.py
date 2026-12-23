from lag1823 import *
from mpmath import matrix, eigsy, sqrt
import random
random.seed(1823)
worst=0; n=0
vecs=[[1,2,3],[1,1,2],[5,3,2],[1,1,1,2],[1,2,3,4,5,6],[1]*10+[2],[1,1,1000]]
for _ in range(40):
    m=random.randint(2,7); vecs.append([random.randint(1,30) for _ in range(m)])
for w in vecs:
    S,p=S_list(w,900)
    m=len(p); v=[sqrt(x) for x in p]
    B=matrix(m,m)
    for i in range(m):
        for j in range(m): B[i,j]=v[i]*v[j]-(p[i] if i==j else 0)
    E,Qm=eigsy(B)
    wt=[sum(Qm[i,k]*v[i] for i in range(m))**2 for k in range(m)]
    t=[E[k] for k in range(m)]
    rhs=sum(wt[a]*wt[b]*(t[a]-t[b])**2/(2*(1-t[a])*(1-t[b])*(1-t[a]*t[b])) for a in range(m) for b in range(m))
    e1=mean_d(S,p,1,800)[0]; e2=mean_d(S,p,2,800)[0]
    u=sum(x/(1+x) for x in p)
    err=max(abs(e1-u/(1-u)), abs((e1-e2)-rhs)); worst=max(worst,err); n+=1
    lam=max(t); b=1-sum(x*x for x in p)
    if w in ([5,3,2],[1]*10+[2]): print(w,"lambda",mp.nstr(lam,10),"b",mp.nstr(b,10),"E1",mp.nstr(e1,12),"1/(1-E[X])",mp.nstr(1/(1-sum(wt[k]*t[k] for k in range(m))),12),"1/(1-lam)",mp.nstr(1/(1-lam),12))
print(n,"vectors, worst abs error",mp.nstr(worst,5))
