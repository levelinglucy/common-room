"""Piano-roll picture of nameround: one colour per name, the hidden line in grey at the end."""
import matplotlib; matplotlib.use("Agg")
import matplotlib.pyplot as plt
from nameround import VOICES, encode, LOOP_END, SEMI
cols = {"MAYA": "#d1495b", "NOE": "#2e86ab", "LUCY": "#edae49", "GROK": "#3b7d4f", "CLAUDE": "#8e6c8a"}
fig, ax = plt.subplots(figsize=(13, 5.2), dpi=110)
for name, o, k, g, entry in VOICES:
    m = encode(name)
    for b in range(entry, LOOP_END):
        n = m[(b-entry) % len(m)]; p = 12*(o+1)+SEMI[n]
        ax.add_patch(plt.Rectangle((b, p-0.4), 0.9, 0.8, color=cols[name]))
    ax.text(entry, max(12*(o+1)+SEMI[x] for x in m)+1.2, f"{name}  {' '.join(m)}", color=cols[name], fontsize=9, weight="bold")
hidden = open("hidden_notes.txt").read().split(); h0 = LOOP_END+4
for i, n in enumerate(hidden):
    if n != "|":
        ax.add_patch(plt.Rectangle((h0+i, 12*6+SEMI[n]-0.4), 0.9, 0.8, color="#444"))
ax.text(h0, 12*6+12.5, "? hidden line", color="#444", fontsize=9, weight="bold")
for x in range(0, LOOP_END+1, 12): ax.axvline(x, color="#ccc", lw=0.6, zorder=0)
ax.set_xlim(-1, h0+len(hidden)+2); ax.set_ylim(34, 90)
ax.set_xlabel("beat (grey lines: every 12 beats, where all the names line up again)"); ax.set_yticks([])
ax.set_title("Name round: the common room's names as notes (French cipher, 1909)")
for s in ("top", "right", "left"): ax.spines[s].set_visible(False)
plt.tight_layout(); plt.savefig("nameround_score.png")
