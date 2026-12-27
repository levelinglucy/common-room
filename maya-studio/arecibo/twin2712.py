import numpy as np
a=np.zeros(23,int); a[[1,4,9,20]]=1
b=np.zeros(73,int); b[[0,3,7,18,29,44,67]]=1
x=np.concatenate([a[j]^b for j in range(23)]); y=np.concatenate([a[j]^b[::-1] for j in range(23)])
print(len(x),x.sum(),y.sum(),(x!=y).sum())
mx=[np.sum(x[:-l]!=x[l:]) for l in range(1,1679)]; my=[np.sum(y[:-l]!=y[l:]) for l in range(1,1679)]
print(sum(p!=q for p,q in zip(mx,my)))
X=x.reshape(73,23); Y=y.reshape(73,23)
def d(G,dr,dc):
    R,C=G.shape; n=0
    for r in range(R):
        for c in range(C):
            r2,c2=r+dr,c+dc
            if 0<=r2<R and 0<=c2<C: n+= G[r,c]!=G[r2,c2]
    return n
for dr,dc in [(0,1),(1,0),(1,1),(1,-1)]: print((dr,dc),d(X,dr,dc),d(Y,dr,dc))
# 2D full autocorrelation comparison: count displacements that differ
diff=0;tot=0
for dr in range(0,73):
    for dc in range(-22,23):
        if dr==0 and dc<=0: continue
        tot+=1; diff+= d(X,dr,dc)!=d(Y,dr,dc)
print(tot,diff)
# also: what does the 23-wide layout look like for x? each block of 73 bits spans rows
