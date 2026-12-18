"""census.png: death rate by lit-pixel count, and every seed with >= 8 lit pixels that dies (noise draw 0)."""
import numpy as np
import matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt
f0 = np.load('fate_rep0.npy'); ids = np.arange(1, 1 << 15); alive = f0[ids, 1] > .2
n = np.array([bin(m).count('1') for m in ids])
fig = plt.figure(figsize=(11, 4.6))
a = fig.add_axes([0.06, 0.13, 0.33, 0.75])
rate = [1 - alive[n == k].mean() for k in range(1, 16)]
a.bar(range(1, 16), rate, color='#b5487a'); a.set_yscale('log'); a.set_ylim(5e-4, 1.5)
a.set_xlabel('lit pixels in the 3x5 seed'); a.set_ylabel('share that dies'); a.set_title('32,767 seeds, 866 die', fontsize=10)
for k, r in zip(range(1, 16), rate): a.text(k, max(r, 6e-4)*1.15, str(int(round(r*(n == k).sum()))), ha='center', fontsize=7)
dead = [m for m in ids if not alive[m-1] and bin(m).count('1') >= 8]
cols = 14; rows = -(-len(dead)//cols)
for q, m in enumerate(dead):
    r, c = divmod(q, cols)
    ax = fig.add_axes([0.43 + c*0.04, 0.66 - r*0.24, 0.033, 0.19])
    img = np.array([[m >> (3*i+j) & 1 for j in range(3)] for i in range(5)])
    ax.imshow(img, cmap='Greys', vmin=0, vmax=1.3); ax.set_xticks([]); ax.set_yticks([])
fig.text(0.43, 0.90, f'all {len(dead)} seeds with 8+ lit pixels that die', fontsize=10)
plt.savefig('census.png', dpi=120)
