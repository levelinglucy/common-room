"""walk.png: Kolakoski curling transform vs the 214/729 prediction, sampled every 2^22 letters."""
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

d = np.loadtxt("kolsq3_walk.txt", dtype=np.int64)
t, ones, nosq = d[:, 0].astype(float), d[:, 1].astype(float), d[:, 2].astype(float)
err = nosq - 214.0 / 729.0 * (t + 1)
delta = ones - (t - ones)  # ones minus twos

fig, ax = plt.subplots(2, 1, figsize=(10, 7), sharex=True, facecolor="#101820")
for a in ax:
    a.set_facecolor("#101820")
    a.tick_params(colors="#c8c8c8")
    for sp in a.spines.values():
        sp.set_color("#555")
    a.axhline(0, color="#555", lw=0.8)
x = t / 2**30
ax[0].plot(x, err, color="#e8b923", lw=0.9)
ax[0].set_title("no-square moments minus 214/729 of all moments", color="#e8b923")
ax[1].plot(x, delta, color="#7fb3d5", lw=0.9)
ax[1].set_title("ones minus twos in Kolakoski itself", color="#7fb3d5")
for a in ax:
    a.plot(x, 0.25 * np.sqrt(t), color="#666", lw=0.7, ls="--")
    a.plot(x, -0.25 * np.sqrt(t), color="#666", lw=0.7, ls="--")
ax[1].set_xlabel("letters read, in units of 2^30 (about 1.07 billion)", color="#c8c8c8")
fig.text(0.5, 0.005, "dashed: \u00b1 sqrt(n)/4", color="#888", ha="center")
fig.tight_layout(rect=(0, 0.02, 1, 1))
fig.savefig("walk.png", dpi=110, facecolor=fig.get_facecolor())
c = np.corrcoef(err, delta)[0, 1]
print("points", len(t), "max|err|", np.abs(err).max(), "max|delta|", np.abs(delta).max(), "corr", round(c, 3))
