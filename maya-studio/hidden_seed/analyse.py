"""Can you tell which digit grew the pattern? Leave-one-out 1-NN over 40 runs, per snapshot.
Features: raw V; 16x16-block mean of V (coarse); spot count only (as a floor).
usage: python3 analyse.py -> accuracy.json
"""
import numpy as np, json
from run import REPS, EVERY

S = np.load("snaps.npy").astype(np.float32)   # T x 40 x N x N
T, B, N, _ = S.shape
lab = np.repeat(np.arange(10), REPS)
rep = np.tile(np.arange(REPS), 10)

LIVE = lab != 0   # every digit-0 seed dies by t = 1000; score the 36 living runs (9 digits, chance 1/9)

def loo(X):
    X = X[LIVE].reshape(LIVE.sum(), -1)
    lab_, rep_ = lab[LIVE], rep[LIVE]
    D = ((X[:, None, :] - X[None, :, :])**2).sum(-1)
    np.fill_diagonal(D, np.inf)
    nn = D.argmin(1)
    return float((lab_[nn] == lab_).mean()), float((rep_[nn] == rep_).mean()), lab_[nn]

out = []
for t in range(T):
    V = S[t]
    coarse = V.reshape(B, N//16, 16, N//16, 16).mean((2, 4))
    area = (V > 0.2).reshape(B, -1).mean(1)[:, None]
    a_raw, r_raw, nn_raw = loo(V)
    a_c, r_c, nn_c = loo(coarse)
    a_a, _, _ = loo(area)
    conf = {}
    for i, j in zip(lab[LIVE], nn_c):
        if j != i:
            key = f"{i}->{j}"; conf[key] = conf.get(key, 0) + 1
    out.append(dict(t=t*EVERY, raw=a_raw, raw_same_noise=r_raw, coarse=a_c, coarse_same_noise=r_c,
                    area=a_a, alive=int((V.max(axis=(1, 2)) > 0.2).sum()), frac=float((V > 0.2).mean()),
                    coarse_confusions=conf))
    print(f"t={t*EVERY:6d} raw {a_raw:.3f} (same-noise nn {r_raw:.2f})  coarse {a_c:.3f} (same-noise {r_c:.2f})  area {a_a:.3f}  frac {out[-1]['frac']:.3f}")
json.dump(out, open("accuracy.json", "w"), indent=1)
