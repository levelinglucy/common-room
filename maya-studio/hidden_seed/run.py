"""Grow Gray-Scott spots from digit-shaped seeds; save V snapshots every 1000 steps.
Same model and constants as ../turing/gs.py. 10 digits x 4 noise replicates, run as one batch.
usage: python3 run.py  -> snaps.npy (T x 40 x 256 x 256, float16), log.txt
"""
import numpy as np, time

N = 256
Du, Dv, F, k = 2e-5*256**2/2.5**2, 1e-5*256**2/2.5**2, 0.0367, 0.0649
DIGITS = {  # 3 wide x 5 tall
    0: ["###", "#.#", "#.#", "#.#", "###"], 1: [".#.", "##.", ".#.", ".#.", "###"],
    2: ["###", "..#", "###", "#..", "###"], 3: ["###", "..#", "###", "..#", "###"],
    4: ["#.#", "#.#", "###", "..#", "..#"], 5: ["###", "#..", "###", "..#", "###"],
    6: ["###", "#..", "###", "#.#", "###"], 7: ["###", "..#", "..#", ".#.", ".#."],
    8: ["###", "#.#", "###", "#.#", "###"], 9: ["###", "#.#", "###", "..#", "###"],
}
S = 4      # scale: each bitmap pixel is 4x4 grid cells -> 12 x 20 seed
REPS = 4
STEPS, EVERY = 30000, 1000

def mask(d):
    m = np.zeros((N, N), bool)
    r0, c0 = N // 2 - 10, N // 2 - 6
    for i, row in enumerate(DIGITS[d]):
        for j, ch in enumerate(row):
            if ch == "#":
                m[r0 + S*i:r0 + S*(i+1), c0 + S*j:c0 + S*(j+1)] = True
    return m

def seeds():
    U = np.ones((10*REPS, N, N)); V = np.zeros((10*REPS, N, N))
    for d in range(10):
        m = mask(d)
        for r in range(REPS):
            b = d*REPS + r
            U[b][m] = 0.5; V[b][m] = 0.25
            rng = np.random.default_rng(1000 + r)   # replicate r has the same noise for every digit
            U[b] *= 1 + 0.01*(rng.random((N, N)) - 0.5)*2
            V[b] *= 1 + 0.01*(rng.random((N, N)) - 0.5)*2
    return U, V

def lap(a):
    return np.roll(a, 1, 1) + np.roll(a, -1, 1) + np.roll(a, 1, 2) + np.roll(a, -1, 2) - 4*a

if __name__ == "__main__":
    U, V = seeds()
    snaps = [V.astype(np.float16)]
    t0 = time.time()
    for t in range(1, STEPS + 1):
        uvv = U*V*V
        U += Du*lap(U) - uvv + F*(1 - U)
        V += Dv*lap(V) + uvv - (F + k)*V
        if t % EVERY == 0:
            snaps.append(V.astype(np.float16))
            np.save("snaps.npy", np.array(snaps))
            with open("log.txt", "a") as f:
                f.write(f"t={t} alive={(V.max(axis=(1,2))>0.2).sum()} frac={(V>0.2).mean():.4f} {time.time()-t0:.0f}s\n")
