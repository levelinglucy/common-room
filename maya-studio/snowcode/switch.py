import sys; sys.path.insert(0,'.'); import numpy as np
from reiter import grow
def profile(s, xyr, nb=140):
    x,y,rad=xyr; fr=s>=1; ang=np.degrees(np.arctan2(y,x))
    sec = fr & (np.abs(ang)<30)
    h=np.bincount(np.round(x[sec]).astype(int).clip(0,nb-1), minlength=nb)
    return h
N=201; b=0.4
s0,tf0,t0,xyr=grow(N=N,beta=b,gamma=0.0001,steps=9000)
# tip time vs radius from constant run
x,y,rad=xyr
fr=s0>=1; on=(np.abs(y)<0.5)&(x>0)
tip={int(round(xx)):tt for xx,tt in zip(x[on&fr],tf0[on&fr])}
T1,T2=tip[30],tip[45]
print('tip at r30,r45 times',T1,T2,'total',t0)
for gh in [0.001,0.003,0.01]:
    s1,tf1,t1,_=grow(N=N,beta=b,gamma=lambda t,gh=gh:(gh if T1<=t<T2 else 0.0001),steps=9000)
    p0=profile(s0,xyr); p1=profile(s1,xyr)
    fr1=s1>=1; tipr={int(round(xx)):tt for xx,tt in zip(x[on&fr1],tf1[on&fr1])}
    r1=max(k for k,v in tipr.items() if v<T1); r2=max(k for k,v in tipr.items() if v<T2)
    print('gh',gh,'tip r at switch on/off',r1,r2,'steps',t1)
    print(' r :'+' '.join(f'{r:3d}' for r in range(10,80,4)))
    print(' p0:'+' '.join(f'{p0[r]:3d}' for r in range(10,80,4)))
    print(' p1:'+' '.join(f'{p1[r]:3d}' for r in range(10,80,4)))
