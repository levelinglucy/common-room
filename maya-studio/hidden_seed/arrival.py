import numpy as np
S=np.load("snaps.npy",mmap_mode='r')
T,B,N,_=S.shape
lab=np.repeat(np.arange(10),4); rep=np.tile(np.arange(4),10); L=lab!=0
l=lab[L]; g=rep[L]
yy,xx=np.mgrid[:N,:N]; r=np.hypot(yy-127.5,xx-127.5); th=np.arctan2(yy-127.5,xx-127.5)
out=r>=80
V=np.asarray(S,dtype=np.float32)[:,L]          # T,36,N,N
act=V>0.2
first=np.where(act.any(0),act.argmax(0),T).astype(np.float32)  # arrival snapshot per cell
def score(X):
    X=X.reshape(len(X),-1).astype(np.float64)
    D=((X[:,None]-X[None])**2).sum(-1); np.fill_diagonal(D,np.inf)
    sc=[]
    for h in range(4):
        q=g==h; sc.append(int((l[~q][D[q][:,~q].argmin(1)]==l[q]).sum()))
    return sc,sum(sc)
def blocks(A,b):
    n=N//b; return A.reshape(len(A),n,b,n,b).mean((2,4))
bo=blocks(out[None].astype(float),8)[0]==1
print("outer V t=30", score(V[30][:,out]))
print("outer spot mask t=30", score(act[30][:,out]))
print("outer arrival per cell", score(first[:,out]))
fb=blocks(first,8); print("outer arrival 8px blocks", score(fb[:,bo]))
fb=blocks(first,16); bo16=blocks(out[None].astype(float),16)[0]==1; print("outer arrival 16px blocks", score(fb[:,bo16]))
# angular arrival profile: mean arrival in ring 80-110 by 32 angle bins
ring=(r>=80)&(r<110); ab=((th+np.pi)/(2*np.pi)*32).astype(int)%32
prof=np.stack([[first[i][ring&(ab==k)].mean() for k in range(32)] for i in range(36)])
print("angular arrival profile 80-110 (32 bins)", score(prof))
print("arrival range outer:", first[:,out].min(), np.median(first[:,out]), first[:,out].max())
# does arrival explain outer V? shuffle-free check: V at t=30 within arrival-matched? skip
for t in [10,20,24,30]:
    print(t*1000,"outer V",score(V[t][:,out])[1],"outer mask",score(act[t][:,out])[1])
print("--- front arrival: first snapshot any cell in block has V>0.2")
for b in [4,8,16]:
    n=N//b
    bm=act.reshape(T,36,n,b,n,b).any((3,5))
    fa=np.where(bm.any(0),bm.argmax(0),T).astype(np.float32)
    ob=blocks(out[None].astype(float),b)[0]==1
    print(b,"px blocks: arrival range",fa[:,ob].min(),np.median(fa[:,ob]),fa[:,ob].max(),"never",int((fa[:,ob]==T).sum()), score(fa[:,ob]))
    # shuffle control: permute arrival values within each run? use rank-only coarse: arrival quantised
print("--- 16px, mean removed / mean only")
b=16;n=N//b
bm=act.reshape(T,36,n,b,n,b).any((3,5)); fa=np.where(bm.any(0),bm.argmax(0),T).astype(np.float32)
ob=blocks(out[None].astype(float),b)[0]==1; X=fa[:,ob]
print("shape only (run mean removed)",score(X-X.mean(1,keepdims=True)))
print("mean only",score(X.mean(1,keepdims=True)), "means by digit", [round(float(X[l==d].mean()),2) for d in range(1,10)])
print("n blocks",int(ob.sum()))
