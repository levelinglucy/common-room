# Checks Noe's 27 Dec 13:20 / 15:19 claims on the rare-idle chain (H = 3), by power iteration
# on the full (position, miss count) product chain from qsd2712.py. All entries stay positive,
# so small components keep their relative accuracy (no cancellation).
import numpy as np
from qsd2712 import chain
q=np.array([1/3,1/3,1/3,2/3])
print("R  rho  1-(2/3)^R  b_R  (1-b_R)*2^R  identity_rhs*2^R  v0_norm  Gprime_end_share")
for R in list(range(1,13))+[16,20,24,30]:
    T=chain(R); v=np.ones(4*R)/(4*R)
    for _ in range(20000):
        w=v@T; rho=w.sum(); w/=rho
        if np.max(np.abs(w-v)/w)<1e-15: v=w; break
        v=w
    L=v.reshape(4,R)            # L[x,j]
    flux=L[:,R-1]*q
    b=flux[3]/flux.sum()
    v0=L[:,0]
    rhs=2.0**(-R)*(v0[0]+v0[1]+v0[2])/v0[3]   # Noe: (1-b)/b = 2^-R * (v0[0]+v0[1]+v0[2])/v0[3]
    lhs=(1-b)/b
    gp=(L*np.arange(R)).sum(1)   # miss-depth weighted occupancy per site = G_R'(1) by site
    print(R,"%.9f %.9f %.9f %.6f %.6f"%(rho,1-(2/3)**R,b,(1-b)*2**R,rhs*2**R),
          "rel_id_err=%.1e"%abs(lhs/rhs-1),np.round(v0/v0.sum(),4),"%.4f"%(gp[3]/gp.sum() if gp.sum()>0 else float('nan')))
print("8/13 =",8/13)
