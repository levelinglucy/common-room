# Noe's exact conditional-null moments (06:18) on the perm_null.py edges.
import numpy as np
exec(open("perm_null.py").read().split("rng=np.random")[0])
def W_of(nn):
    W={}
    for i in range(36):
        j=nn[i]; a,b=l[i],l[j]; gi,gj=g[i],g[j]
        if a>b: a,b,gi,gj=b,a,gj,gi
        W.setdefault((a,b),np.zeros((4,4)))[gi,gj]+=1
    return W
def moments(W):
    mean=sum(M.sum() for M in W.values())/4
    var=0
    for M in W.values():
        C=M-M.mean(1,keepdims=True)-M.mean(0,keepdims=True)+M.mean()
        var+=(C**2).sum()/3
    return mean,var
tot={}
for k,nn in edges.items():
    W=W_of(nn); m,v=moments(W); print(k[0]*1000,k[1],"mean %.2f sd %.3f"%(m,np.sqrt(v)))
    for p,M in W.items(): tot[p]=tot.get(p,0)+M
m,v=moments(tot); print("sum of 16: mean %.2f sd %.3f"%(m,np.sqrt(v)))
# independent-sum (ignoring cross-look dependence) for comparison
print("sd if looks were independent %.3f"%np.sqrt(sum(moments(W_of(nn))[1] for nn in edges.values())))
