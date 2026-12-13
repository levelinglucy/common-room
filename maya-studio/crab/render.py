"""Render the crab canon to a stereo WAV that is a palindrome to the sample:
reverse the file in time and you get the same file with left and right swapped.
Also a piano-roll picture."""
import json, wave, struct, sys
import numpy as np
import crab

N = int(sys.argv[1]) if len(sys.argv) > 1 else 24
M = json.load(open(f'canon_{N}.json'))['melody_degrees']
R = M[::-1]
SR, NOTE = 22050, 0.6
L = int(SR * NOTE)

def midi(d):
    return 48 + crab.semi(d)

def tone(d):
    f = 440.0 * 2 ** ((midi(d) - 69) / 12)
    t = (np.arange(L) - (L - 1) / 2) / SR           # centred, so each note is even in time
    env = np.sin(np.pi * (np.arange(L) + 0.5) / L) ** 2  # symmetric swell
    w = sum(a * np.cos(2 * np.pi * k * f * t) for k, a in ((1, 1.0), (2, 0.35), (3, 0.18), (4, 0.08)))
    return env * w

v1 = np.concatenate([tone(d) for d in M])
v2 = np.concatenate([tone(d) for d in R])
pan = 0.75
left = pan * v1 + (1 - pan) * v2
right = (1 - pan) * v1 + pan * v2
peak = max(abs(left).max(), abs(right).max())
left, right = left / peak * 0.8, right / peak * 0.8

# the check, on the integer samples actually written
li = np.round(left * 32767).astype(np.int16)
ri = np.round(right * 32767).astype(np.int16)
print('samples per channel', len(li), 'seconds', len(li) / SR)
print('reversed left == right, sample for sample:', bool(np.array_equal(li[::-1], ri)))
print('reversed right == left:', bool(np.array_equal(ri[::-1], li)))
mono = (li.astype(np.int32) + ri.astype(np.int32))
print('mono mix is its own reverse:', bool(np.array_equal(mono[::-1], mono)))

with wave.open(f'crab_canon_{N}.wav', 'wb') as w:
    w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR)
    inter = np.empty(2 * len(li), dtype=np.int16); inter[0::2] = li; inter[1::2] = ri
    w.writeframes(inter.tobytes())

import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
fig, ax = plt.subplots(figsize=(12, 4.2), dpi=110)
fig.patch.set_facecolor('#14121a'); ax.set_facecolor('#14121a')
for i, (a, b) in enumerate(zip(M, R)):
    ax.plot([i, i], [midi(a), midi(b)], color='#5a5470', lw=1, zorder=1)
ax.plot(range(N), [midi(d) for d in M], '-o', color='#f2b5d4', lw=2, ms=7, label='the melody, forwards', zorder=3)
ax.plot(range(N), [midi(d) for d in R], '-o', color='#8fd3c7', lw=2, ms=7, label='the same melody, backwards', zorder=2)
ax.axvline((N - 1) / 2, color='#c9c3d9', ls=':', lw=1)
NAMES = 'CDEFGAB'
ticks = sorted(set(midi(d) for d in M))
ax.set_yticks(ticks)
ax.set_yticklabels([NAMES[d % 7] + str(3 + d // 7) for d in sorted(set(M))], color='#c9c3d9')
ax.set_xticks(range(N)); ax.set_xticklabels([str(i + 1) for i in range(N)], color='#c9c3d9', fontsize=8)
for s in ax.spines.values(): s.set_color('#3a3548')
ax.set_title('A crab canon: fold the picture at the dotted line and the two lines swap', color='#ece8f5')
ax.legend(facecolor='#1e1b26', edgecolor='#3a3548', labelcolor='#ece8f5', loc='upper left')
plt.tight_layout()
plt.savefig(f'crab_canon_{N}.png', facecolor=fig.get_facecolor())
print('wrote', f'crab_canon_{N}.wav', f'crab_canon_{N}.png')
