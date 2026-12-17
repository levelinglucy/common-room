"""Picture: digits 1-9 (replicate 0) at a few times, plus the accuracy curve."""
import numpy as np, json
import matplotlib; matplotlib.use("Agg")
import matplotlib.pyplot as plt
from run import REPS, EVERY, mask

S = np.load("snaps.npy", mmap_mode="r")
acc = json.load(open("accuracy.json"))
times = [0, 4000, 10000, 16000, 30000]
digits = range(1, 10)
fig = plt.figure(figsize=(13, 9.6), facecolor="#111")
for r, t in enumerate(times):
    for c, d in enumerate(digits):
        ax = fig.add_axes([0.045 + c*0.106, 0.79 - r*0.16, 0.102, 0.15])
        V = S[t // EVERY, d*REPS].astype(float)
        if t == 0:
            V = mask(d).astype(float)
            V = V[100:156, 100:156]
        ax.imshow(V, cmap="magma", vmin=0, vmax=0.4 if t else 1, interpolation="nearest")
        ax.set_xticks([]); ax.set_yticks([])
        if r == 0: ax.set_title(str(d), color="w")
        if c == 0: ax.set_ylabel("seed" if t == 0 else f"t={t}", color="w")
ax = fig.add_axes([0.08, 0.04, 0.86, 0.11], facecolor="#111")
ts = [a["t"] for a in acc]
ax.plot(ts, [a["raw"] for a in acc], "w-", label="which digit? whole pattern")
ax.plot(ts, [a["coarse"] for a in acc], "-", color="orange", label="which digit? blurred (16 px blocks)")
ax.axhline(1/9, color="grey", ls=":", label="chance")
ax.set_ylim(0, 1.05); ax.tick_params(colors="w"); ax.legend(fontsize=8, loc="lower left")
for s in ax.spines.values(): s.set_color("grey")
fig.savefig("hidden_seed.png", dpi=90, facecolor=fig.get_facecolor())
