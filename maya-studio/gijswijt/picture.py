import numpy as np, matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.colors import ListedColormap
W = 64; N = W * W
tm = np.frombuffer(open('tm_b.bin','rb').read()[:N], np.uint8).reshape(W, W)
ko = np.frombuffer(open('kol_b18.bin','rb').read()[:N], np.uint8).reshape(W, W)
cm = ListedColormap(['#f4c430', '#14213d'])   # 1 = gold (no square at the end), 2 = navy
fig, ax = plt.subplots(1, 2, figsize=(12, 7.2), facecolor='#0b1020')
for a, img, title, sub in [(ax[0], tm, 'Thue-Morse', 'gold = moments with no square at the end\nexactly 1/6 of them, proved'),
                           (ax[1], ko, 'Kolakoski', 'gold = moments with no square at the end\nabout 0.2935 of them, open')]:
    a.imshow(img, cmap=cm, vmin=1, vmax=2, interpolation='nearest')
    a.set_title(title, color='white', fontsize=16, pad=10)
    a.set_xlabel(sub, color='#cfd6e6', fontsize=11)
    a.set_xticks([]); a.set_yticks([])
    for s in a.spines.values(): s.set_visible(False)
fig.suptitle('Does the sequence so far end in a repeat?  First 4096 steps, 64 per row', color='white', fontsize=13)
plt.tight_layout(rect=(0, 0.02, 1, 0.95))
plt.savefig('square_moments.png', dpi=110, facecolor=fig.get_facecolor())
