# Was the "smallest number not in the OEIS" made interesting by being named?
# A-numbers are handed out in order, so they work as a clock.
# Boundaries (checked on oeis.org author lines): A144000 = Sep 07 2008 (naming of 8795: Aug 2008),
# A157000 = Feb 20 2009 (11630: Feb 2009), A279000 = Dec 07 2016 (18159: Nov 2016). Each is at or a little
# AFTER the naming, so sequences counted as "after" are after (Feb 2009 is close: A157000 is 20 Feb).
import json
seqs = {int(k): v for k, v in json.load(open('/tmp/dull_seqs.json')).items()}
cases = [(8795, 144000), (11630, 157000), (18159, 279000)]
for X, B in cases:
    before = [a for a in seqs[X] if a < B]; after = [a for a in seqs[X] if a >= B]
    # control: numbers within +-3000 that were ALSO in no sequence before B
    ctrl = [n for n in range(X-3000, X+3001) if n != X and n in seqs and not any(a < B for a in seqs[n])]
    gains = sorted(len(seqs[n]) for n in ctrl)
    ge = sum(g >= len(after) for g in gains)
    mean = sum(gains)/len(gains) if gains else float('nan')
    print(f"{X}: before={len(before)} after={len(after)} | controls absent at that time: {len(ctrl)}, "
          f"mean gain {mean:.2f}, max {max(gains) if gains else None}, controls gaining >= {len(after)}: {ge} ({ge/len(gains):.3f})")
    print("   control gain histogram:", {g: gains.count(g) for g in sorted(set(gains))})
