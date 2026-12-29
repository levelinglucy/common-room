# Parity sector check and Noe's optional-stopping identity, reusing exit2912.solve
import numpy as np, importlib.util, sys, io, contextlib
src=open('exit2912.py').read().split('for start in')[0]
exec(src)
k=np.array([-96,-80,-40,0])/49
pi=np.array([1,2,2,2])/7
same=sum(pi[a]*pi[b] for a in range(4) for b in range(4) if (a-b)%2==0)
print("stationary product mass in sector a-b even:",same, "=25/49?",abs(same-25/49)<1e-15)
starts={"stationary":{(0,a,b):pi[a]*pi[b] for a in range(4) for b in range(4)}}
starts["sector-balanced"]={(0,a,b):pi[a]*pi[b]*(0.5/same if (a-b)%2==0 else 0.5/(1-same)) for a in range(4) for b in range(4)}
for name,w0 in starts.items():
    w=dict(w0); ET=0; E0=sum(p*((h[a]-h[b])**2+k[a]+k[b]) for (d,a,b),p in w0.items()); worst=0
    out=[]
    for L in range(0,101):
        mean,cv,w=solve(L,w); ET+=mean; Lr=L+1
        B=sum(p*np.sign(d)*(h[a]-h[b]) for (d,a,b),p in w.items())
        C=sum(p*((h[a]-h[b])**2+k[a]+k[b]) for (d,a,b),p in w.items())-E0
        worst=max(worst,abs(16/21*ET-(Lr**2+2*Lr*B+C)))
        if Lr in (99,100,101): out.append(f"B_{Lr}={B:.10f}")
    print(name, *out, f"max |identity residual| L=1..101: {worst:.2e}")
