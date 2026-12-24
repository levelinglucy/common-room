import sys; sys.path.insert(0,'.'); import numpy as np
from reiter2 import *
N=301
s0,tf0,t0,xyr=grow2(N=N); tip=tip_curve(s0,tf0,xyr); p0=sector_profile(s0,xyr)
T1,T2=tip[50],tip[62]; print('T1,T2',T1,T2,'total',t0)
for name,bf,gf in [('beta.55',lambda t:0.55 if T1<=t<T2 else 0.4,lambda t:1e-4),
                   ('beta.30',lambda t:0.30 if T1<=t<T2 else 0.4,lambda t:1e-4),
                   ('gam.003',lambda t:0.4,lambda t:0.003 if T1<=t<T2 else 1e-4)]:
    s,tf,t,_=grow2(N=N,beta=bf,gamma=gf); p=sector_profile(s,xyr); tp=tip_curve(s,tf,xyr)
    r1=int(np.searchsorted(tp[:150],T1)); r2=int(np.searchsorted(tp[:150],T2))
    d=(p-p0)
    print(name,'tip r at T1,T2:',r1,r2,'steps',t)
    print('  r   :'+''.join(f'{r:5d}' for r in range(10,120,6)))
    print('  diff:'+''.join(f'{d[r:r+6].sum():5d}' for r in range(10,120,6)))
print('  base:'+''.join(f'{p0[r:r+6].sum():5d}' for r in range(10,120,6)))
