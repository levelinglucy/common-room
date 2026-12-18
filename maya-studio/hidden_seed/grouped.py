import numpy as np
S=np.load("snaps.npy",mmap_mode='r')
T,B,N,_=S.shape
lab=np.repeat(np.arange(10),4); rep=np.tile(np.arange(4),10); L=lab!=0
yy,xx=np.mgrid[:N,:N]; r=np.hypot(yy-127.5,xx-127.5)
masks={'all':np.ones((N,N),bool),'in40':r<40,'out80':r>=80,'40-80':(r>=40)&(r<80)}
for t in [10,20,24,30]:
    V=np.asarray(S[t],dtype=np.float32)[L]; l=lab[L]; g=rep[L]
    for mn,m in masks.items():
        X=V[:,m]
        D=((X[:,None,:]-X[None,:,:])**2).sum(-1); np.fill_diagonal(D,np.inf)
        loo=(l[D.argmin(1)]==l).mean()
        sc=[]
        for h in range(4):
            q=g==h; Dq=D[q][:,~q]
            sc.append(int((l[~q][Dq.argmin(1)]==l[q]).sum()))
        print(t*1000,mn,f"LOO {loo*36:.0f}/36  grouped {sc} = {sum(sc)}/36")
