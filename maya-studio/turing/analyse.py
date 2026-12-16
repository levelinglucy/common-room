import numpy as np, json
from gs import N, spots
c=N//2
def cent(V,thr=0.2):
    m=V>thr; lab=-np.ones(m.shape,int); cs=[]
    for s in zip(*np.nonzero(m)):
        if lab[s]>=0: continue
        st=[s]; lab[s]=len(cs); pts=[]
        while st:
            i,j=st.pop(); pts.append((i,j))
            for a,b in ((i+1,j),(i-1,j),(i,j+1),(i,j-1)):
                a%=N;b%=N
                if m[a,b] and lab[a,b]<0: lab[a,b]=len(cs); st.append((a,b))
        p=np.array(pts); ang=2*np.pi*p/N
        cs.append(((np.angle(np.exp(1j*ang).mean(0))%(2*np.pi))*N/(2*np.pi)))
    return np.array(cs)
def pdist(a,b):
    d=np.abs(a[:,None,:]-b[None,:,:]); d=np.minimum(d,N-d); return np.sqrt((d**2).sum(-1))
def rad(mask):
    ys,xs=np.nonzero(mask)
    if not len(ys): return 0.0
    return float(np.max(np.hypot(np.minimum(abs(ys-c),N-abs(ys-c)),np.minimum(abs(xs-c),N-abs(xs-c)))))
out={}
for tag in ['n1','n2','n3']:
    rows=[]
    for t in range(2000,50001,2000):
        A=np.load(f'snap_base_{t}.npy').astype(float); B=np.load(f'snap_{tag}_{t}.npy').astype(float)
        d=np.abs(A-B); occ=(A>0.2)|(B>0.2)
        ca,cb=cent(A),cent(B)
        D=pdist(ca,cb); matched=int((D.min(1)<1.5).sum())
        rows.append(dict(t=t,maxd=float(d.max()),mism=int(((A>0.2)!=(B>0.2)).sum()),occ=int(occ.sum()),
            r_big=rad(d>0.05),r_pat=rad(A>0.05),spotsA=len(ca),spotsB=len(cb),matched=matched))
    out[tag]=rows
    for r in rows: print(tag,r)
json.dump(out,open('divergence.json','w'))
