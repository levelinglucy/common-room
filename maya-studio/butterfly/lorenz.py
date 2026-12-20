"""Lorenz 1963 wings: vectorised RK4, symbols at z-maxima (R if x>0 else L)."""
import numpy as np

S, R_, B = 10.0, 28.0, 8.0 / 3.0


def f(X):
    x, y, z = X
    return np.array([S * (y - x), x * (R_ - z) - y, x * y - B * z])


def rk4(X, dt):
    k1 = f(X)
    k2 = f(X + 0.5 * dt * k1)
    k3 = f(X + 0.5 * dt * k2)
    k4 = f(X + dt * k3)
    return X + dt / 6.0 * (k1 + 2 * k2 + 2 * k3 + k4)


def wings(X0, nsym, dt=0.002, tmax=200.0):
    """X0: array (3, N). Returns int8 array (N, nsym): 1=R, 0=L, -1 = not reached.
    A z-maximum is where dz/dt changes sign from + to -; x at that step gives the wing."""
    X = np.array(X0, dtype=float)
    N = X.shape[1]
    out = -np.ones((N, nsym), dtype=np.int8)
    cnt = np.zeros(N, dtype=int)
    dz_prev = X[0] * X[1] - B * X[2]
    steps = int(tmax / dt)
    for _ in range(steps):
        X = rk4(X, dt)
        dz = X[0] * X[1] - B * X[2]
        hit = (dz_prev > 0) & (dz <= 0) & (cnt < nsym)
        if hit.any():
            idx = np.nonzero(hit)[0]
            out[idx, cnt[idx]] = (X[0, idx] > 0)
            cnt[idx] += 1
            if (cnt >= nsym).all():
                break
        dz_prev = dz
    return out


def letters_to_bits(word):
    bits = []
    for ch in word.upper():
        v = ord(ch) - 64
        bits += [int(b) for b in format(v, '05b')]
    return bits
