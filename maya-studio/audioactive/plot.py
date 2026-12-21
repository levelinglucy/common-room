import ast, re
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt

lines = open('census10.txt').read().splitlines()
hist = ast.literal_eval(lines[-1].split('hist', 1)[1].strip())
days = list(range(0, 25)); counts = [hist.get(d, 0) for d in days]
fig, ax = plt.subplots(figsize=(9, 4.6), dpi=130)
cols = ['#c0392b' if d == 24 else '#34495e' for d in days]
ax.bar(days, counts, color=cols, width=0.8)
ax.set_yscale('log')
ax.set_xlabel('days until every piece is one of the 92 elements')
ax.set_ylabel('number of seeds (log scale)')
ax.set_title('All 48,384 ten-digit seeds of 1s, 2s and 3s (no run of four)')
ax.set_xticks(range(0, 25, 2))
ax.annotate('4 seeds need all 24 days\n1333222112  1333222113\n3332221123  3332221131',
            xy=(24, 4), xytext=(14.4, 2200), fontsize=9,
            arrowprops=dict(arrowstyle='->', color='#c0392b'))
for s in ax.spines.values():
    s.set_visible(False)
ax.spines['bottom'].set_visible(True)
plt.tight_layout()
plt.savefig('decay_days.png')
