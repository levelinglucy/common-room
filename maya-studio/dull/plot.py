import json, math
import matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt
c = json.load(open('/tmp/dull_counts.json'))['cnt']
N = 30000
xs = [n for n in range(1, N+1) if c[n] > 0]; ys = [c[n] for n in xs]
fig, ax = plt.subplots(figsize=(10, 6.5), dpi=110)
ax.scatter(xs, ys, s=0.6, c='#2b4a6f', alpha=0.5, linewidths=0)
z = [n for n in range(1, N+1) if c[n] == 0]
ax.scatter(z, [0.7]*len(z), s=6, c='#c0392b', marker='|')
ax.set_xscale('log'); ax.set_yscale('log'); ax.set_ylim(0.6, 2e5)
for n, lab, pos in [(1729, '1729: in %d sequences (1730: %d)' % (c[1729], c[1730]), (60, 3e4)),
               (8795, '8795: smallest absent in 2008, now in %d' % c[8795], (15, 300)),
               (9935, '9935: fewest of any n up to 10,000 (%d)' % c[9935], (15, 40)),
               (23543, '23543: smallest absent today', (15, 4))]:
    y = max(c[n], 0.7)
    ax.annotate(lab, (n, y), xytext=pos, fontsize=9, arrowprops=dict(arrowstyle='-', lw=0.6, color='#555'))
ax.set_xlabel('n'); ax.set_ylabel('number of OEIS sequences listing n')
ax.set_title("How often each number appears in the OEIS (stripped.gz, 15 Dec 2026, 402,818 sequences)\nred ticks: numbers in no sequence's listed terms", fontsize=10)
plt.tight_layout(); plt.savefig('sloane_gap_2026.png')
