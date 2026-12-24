"""Reiter (2005) local snow-crystal automaton on a hex grid (axial coords), NumPy.
Frozen: s >= 1. Receptive: frozen or touching frozen. Edge cells (outside radius R) held at beta.
gamma may be a function of step t (the 'journey')."""
import numpy as np

def nbr_sum(a):
    return (np.roll(a,1,0)+np.roll(a,-1,0)+np.roll(a,1,1)+np.roll(a,-1,1)
            +np.roll(np.roll(a,1,0),-1,1)+np.roll(np.roll(a,-1,0),1,1))

def grid(N):
    c = N//2
    i, j = np.indices((N,N)); q = j-c; r = i-c
    x = q + r/2.0; y = r*np.sqrt(3)/2
    return x, y, np.hypot(x,y)

def grow(N=301, alpha=1.0, beta=0.4, gamma=0.001, steps=4000, stop_frac=0.85, record=False):
    x,y,rad = grid(N); c=N//2; R = 0.48*N
    edge = rad > R
    s = np.full((N,N), beta); s[c,c] = 1.0
    gam = gamma if callable(gamma) else (lambda t: gamma)
    tfreeze = np.full((N,N), -1, dtype=np.int32); tfreeze[c,c]=0
    t=0
    for t in range(1, steps+1):
        fr = s >= 1
        rec = fr | (nbr_sum(fr.astype(np.int8))>0)
        u = np.where(rec, 0.0, s); v = np.where(rec, s + gam(t), 0.0)
        u = u + alpha/2*(nbr_sum(u)/6 - u)
        u[edge] = beta; v[edge] = 0
        s = u + v
        newf = (s>=1) & (tfreeze<0); tfreeze[newf]=t
        if (rad[s>=1].max() if newf.any() or t%50==0 else 0) > stop_frac*R: break
    return s, tfreeze, t, (x,y,rad)
