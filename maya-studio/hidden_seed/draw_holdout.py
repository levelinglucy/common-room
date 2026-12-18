import numpy as np
S=np.load("snaps.npy",mmap_mode='r'); T,B,N,_=S.shape
lab=np.repeat(np.arange(10),4); rep=np.tile(np.arange(4),10); L=lab!=0; l=lab[L]; g=rep[L]
yy,xx=np.mgrid[:N,:N]; r=np.hypot(yy-127.5,xx-127.5)
masks={'all':np.ones((N,N),bool),'in40':r<40,'40-80':(r>=40)&(r<80),'out80':r>=80}
for t in [2,10,20,30]:
    V=np.asarray(S[t],dtype=np.float32)[L]
    res=[]
    for mn,m in masks.items():
        X=V[:,m].astype(np.float64); D=((X[:,None]-X[None])**2).sum(-1)
        c=0
        for d in range(1,10):
            q=l==d; c+=int((g[~q][D[q][:,~q].argmin(1)]==g[q]).sum())
        res.append(f"{mn} {c}/36")
    print(t*1000,"predict draw, digit held out:",", ".join(res))
