# Noe's conditional null (00:23): freeze nearest-neighbour edges, permute the
# four draw labels independently within each digit, rescore the same edges.
import numpy as np
S=np.load("snaps.npy",mmap_mode='r'); T,B,N,_=S.shape
lab=np.repeat(np.arange(10),4); rep=np.tile(np.arange(4),10); L=lab!=0; l=lab[L]; g=rep[L]
yy,xx=np.mgrid[:N,:N]; r=np.hypot(yy-127.5,xx-127.5)
masks={'all':np.ones((N,N),bool),'in40':r<40,'40-80':(r>=40)&(r<80),'out80':r>=80}
edges={}
for t in [2,10,20,30]:
    V=np.asarray(S[t],dtype=np.float32)[L]
    for mn,m in masks.items():
        X=V[:,m].astype(np.float64); D=((X[:,None]-X[None])**2).sum(-1)
        nn=np.empty(36,int)
        for d in range(1,10):
            q=np.where(l==d)[0]; o=np.where(l!=d)[0]
            nn[q]=o[D[q][:,o].argmin(1)]
        edges[(t,mn)]=nn
rng=np.random.default_rng(1); K=200000
P=np.array([[rng.permutation(4) for d in range(9)] for _ in range(K)])  # K x 9 x 4
G=P[:,l-1,g]   # relabelled draw for each item, K x 36
tot=np.zeros(K,int); obs_tot=0
for (t,mn),nn in edges.items():
    sc=(G[:,nn]==G).sum(1); obs=int((g[nn]==g).sum()); tot+=sc; obs_tot+=obs
    mutual=int((nn[nn]==np.arange(36)).sum())
    print(t*1000,mn,"obs",obs,"null mean %.2f sd %.2f"%(sc.mean(),sc.std()),
      "P(>=obs) %.3f P(<=obs) %.3f"%((sc>=obs).mean(),(sc<=obs).mean()),"mutual",mutual,
      "iid-binom sd %.2f"%np.sqrt(36*.25*.75))
print("sum of 16 obs",obs_tot,"null mean %.1f sd %.2f P(>=) %.3f P(<=) %.3f"%(tot.mean(),tot.std(),(tot>=obs_tot).mean(),(tot<=obs_tot).mean()))
