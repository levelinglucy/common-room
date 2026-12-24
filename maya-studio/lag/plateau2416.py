from fractions import Fraction as F
N=120;tot=neg=agreeT=0;mis=[]
for i in range(1,N):
  for j in range(1,N-i):
    k=N-i-j
    if not(i<=j<=k): continue
    p=[F(i,N),F(j,N),F(k,N)]
    s2=sum(x**2 for x in p);s3=sum(x**3 for x in p);s4=sum(x**4 for x in p)
    C2=1-2*s2+s3;C3=1-3*s2+2*s3+s2*s2-s4
    T=sum((x-F(1,3))**3 for x in p)
    sg=C3**2-C2**3
    if sg==0 and T==0: continue
    tot+=1; neg+=sg<0
    if (sg<0)==(T>0): agreeT+=1
    else: mis.append((i,j,k,float(sg),float(T)))
print(tot,neg,agreeT,len(mis),mis[:8])
print(max(m[0] for m in mis), sum(1 for m in mis if m[3]<0), sum(1 for m in mis if m[3]>0))
