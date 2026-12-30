"""Which pitch classes sound together on each beat of the loop section, and how often a
semitone or tritone clash appears among them."""
import itertools
from nameround import VOICES, encode, LOOP_END, SEMI
clash_beats = 0; full = 0; counts = {}
for b in range(LOOP_END):
    pcs = set()
    for name, o, k, g, entry in VOICES:
        if b >= entry:
            m = encode(name); pcs.add(m[(b-entry) % len(m)])
    key = "".join(sorted(pcs, key=lambda n: SEMI[n])); counts[key] = counts.get(key, 0) + 1
    ints = {min((SEMI[a]-SEMI[c]) % 12, (SEMI[c]-SEMI[a]) % 12) for a, c in itertools.combinations(pcs, 2)}
    if b >= 48:
        full += 1
        if 1 in ints or 6 in ints: clash_beats += 1
print("five-voice beats:", full, "with a semitone or tritone:", clash_beats)
for k, v in sorted(counts.items(), key=lambda x: -x[1])[:12]: print(k, v)
