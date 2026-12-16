"""Gray-Scott, periodic grid, explicit Euler, 5-point Laplacian. Pearson 1993 conventions.
usage: python3 gs.py
"""
import numpy as np, json, sys

N = 256
Du, Dv, F, k = 2e-5*256**2/2.5**2, 1e-5*256**2/2.5**2, 0.0367, 0.0649  # Pearson 1993 scaled to unit grid

def lap(a):
    return (np.roll(a, 1, 0) + np.roll(a, -1, 0) + np.roll(a, 1, 1) + np.roll(a, -1, 1) - 4 * a)

def seed(flip=None):
    U = np.ones((N, N)); V = np.zeros((N, N))
    c = N // 2
    U[c-10:c+10, c-10:c+10] = 0.5
    V[c-10:c+10, c-10:c+10] = 0.25
    rng = np.random.default_rng(1993)  # Pearson's 1% noise, identical in every run
    U *= 1 + 0.01 * (rng.random((N, N)) - 0.5) * 2
    V *= 1 + 0.01 * (rng.random((N, N)) - 0.5) * 2
    if flip is not None:
        i, j = flip
        V[i, j] += 0.01  # one-pixel nudge
    return U, V

def step(U, V, n):
    for _ in range(n):
        uvv = U * V * V
        U += Du * lap(U) - uvv + F * (1 - U)
        V += Dv * lap(V) + uvv - (F + k) * V
    return U, V

def spots(V, thr=0.2):
    m = V > thr
    lab = -np.ones(m.shape, int); n = 0
    for s in zip(*np.nonzero(m)):
        if lab[s] >= 0: continue
        stack = [s]; lab[s] = n
        while stack:
            i, j = stack.pop()
            for a, b in ((i+1, j), (i-1, j), (i, j+1), (i, j-1)):
                a %= N; b %= N
                if m[a, b] and lab[a, b] < 0:
                    lab[a, b] = n; stack.append((a, b))
        n += 1
    return n
