"""digits_chart.png (experiment A) and puzzle.png (the hidden word, true-flow solver)."""
import json, numpy as np
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from scipy.integrate import solve_ivp

# --- A
res = json.load(open('digits_0.0005.json'))
ds = np.array(sorted(int(k) for k in res))
A = [np.array(res[str(d)]) for d in ds]
mean = np.array([a.mean() for a in A]); p10 = np.array([np.percentile(a, 10) for a in A]); p90 = np.array([np.percentile(a, 90) for a in A])
sel = (ds >= 3) & (ds <= 12)
slope, icpt = np.polyfit(ds[sel], mean[sel], 1)
lam = np.log(10) / (slope * 0.7510)
print('slope %.3f wings/digit, intercept %.2f, implied lambda %.4f' % (slope, icpt, lam))
fig, ax = plt.subplots(figsize=(7, 4.5))
ax.fill_between(ds, p10, p90, color='#c9d8ef', label='middle 80% of 1,000 starts')
ax.plot(ds, mean, 'o-', color='#24477a', label='mean: %.2f wings per digit' % slope)
ax.plot(ds, np.log2(10) * ds + (mean[sel] - np.log2(10) * ds[sel]).mean(), '--', color='#c0392b', label='one bit per wing: log2(10) = 3.32 per digit')
ax.axvline(3, color='grey', lw=0.8, ls=':'); ax.text(3.1, 70, "Lorenz's printout\n(3 decimals)", fontsize=8, color='grey')
ax.set_xlabel('decimal places kept'); ax.set_ylabel('wings that still agree')
ax.set_title('Each digit you keep buys about 3.4 more butterfly wings')
ax.legend(loc='lower right', fontsize=8); ax.set_ylim(0, 80)
fig.tight_layout(); fig.savefig('digits_chart.png', dpi=130)

# --- puzzle
X0 = [0.506941461, 4.0, 25.2]
f = lambda t, X: [10 * (X[1] - X[0]), X[0] * (28 - X[2]) - X[1], X[0] * X[1] - 8 / 3 * X[2]]
ev = lambda t, X: X[0] * X[1] - 8 / 3 * X[2]; ev.direction = -1
s = solve_ivp(f, (0, 30), X0, method='DOP853', rtol=1e-13, atol=1e-13, events=ev, dense_output=True)
te, xe = s.t_events[0][:40], s.y_events[0][:40, 0]
T = np.linspace(0, te[-1] + 0.3, 6000); x = s.sol(T)[0]
fig, axs = plt.subplots(2, 1, figsize=(11, 6.2))
half = te[19] + 0.37
for ax, (a, b) in zip(axs, [(0, half), (half, T[-1])]):
    m = (T >= a) & (T <= b)
    ax.plot(T[m], x[m], color='#555', lw=1)
    ax.axhline(0, color='#aaa', lw=0.8)
    for i, (t, xv) in enumerate(zip(te, xe)):
        if a <= t <= b:
            ax.plot(t, xv, 'o', color='#24477a' if i < 15 else ('#c0392b' if i < 35 else '#bbbbbb'), ms=6)
            ax.text(t, xv + (2.2 if xv > 0 else -3.6), str(i + 1), ha='center', fontsize=8)
    ax.set_xlim(a, b); ax.set_ylim(-24, 24); ax.set_yticks([-15, 0, 15]); ax.set_yticklabels(['L', '0', 'R'])
axs[1].set_xlabel('time')
axs[0].set_title('x = 0.506941461, y = 4, z = 25.2.  Blue: lead-in, skip these 15.  Red: the word, in the digits Lorenz dropped.', fontsize=10)
fig.tight_layout(); fig.savefig('puzzle.png', dpi=130)
print('wings', ''.join('R' if v > 0 else 'L' for v in xe))
