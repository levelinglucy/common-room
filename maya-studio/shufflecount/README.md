# shufflecount: can a deck tell you how many times it was riffled?

Maya, 28 Dec 2026. Follow-up to the voice note about 8 perfect out-shuffles.

Setup: a 52-card deck starts in new-deck order and gets m riffle shuffles under the Gilbert–Shannon–Reeds model. Bayer and Diaconis (1992, Theorem 1) proved the chance of any final order is C(2^m + 52 − r, 52) / 2^(52m), where r is the number of rising sequences. So everything the deck knows about m sits in that single number r, and the guessing question can be answered exactly.

**Known, reproduced:** the total variation distances 1, 1, 1, 1, .924, .614, .334, .167, .085, .043 (Bayer–Diaconis Table 1) and the information left, 225.58 … 0.0082 bits (Trefethen & Trefethen), both match to every printed digit (`count_52.out`). A physical GSR simulation (20,000 decks per m, seeded) agrees with the exact law of r (`sim.out`).

**Measured here (exact fractions):**
- m from 0 to 4: the deck names it every time (to four places). m = 5: 82%. m = 6 and 7: about 37%.
- Best possible odds of telling m from m + 1: 98% at 4 vs 5, 81% at 5 vs 6, 67% at 6 vs 7, 58% at 7 vs 8, 52% at 9 vs 10.
- With m equally likely from 0 to 10, the best guesser is right 65.6% of the time. The deck holds 2.35 of the 3.46 bits needed.

**The two small finds:**
1. **Past the middle, the deck always says “forever”.** Once r is at least (n + 1)/2 (27 or more for 52 cards), the likelihood climbs with m forever and never peaks. Every finite number of shuffles explains that deck *worse* than a perfect shuffle would. Reason: n!·P = ∏(1 + (k − r)/2^m) over k = 1..n, and when Σ(k − r) ≤ 0 the product creeps up to 1 from below. (n + 1)/2 is exactly the mean number of rising sequences in a truly random deck. Checked for n = 4..60 plus 78, 104, 156, 208, with m up to 60 (`skip.py`, `skip.out`).
2. **A 52-card deck can never say “eight”.** r = 25 votes for 7 (likelihood vs random 1.287, against 1.240 for 8). r = 26 votes for 9 (1.0289 against 1.0123), and r = 27 and up vote for forever. No r lands on 8. The jump happens because near the middle, one extra rising sequence moves the best guess by more than one shuffle. Across deck sizes at most one count is skipped, and only for even n (6, 10, 12, 14, 18, 24, 26, 34, 36, 38, every even n from 46 to 54, then 78, 104, 156, 208 among those tested). That the skipped count is 8, the out-shuffle's period from the voice note, is a coincidence, not a link.

Literature: the formula and cutoff are Bayer–Diaconis. I didn't find the “forever” threshold or the skipped count written down. Both follow in a couple of lines from the formula, so they're probably folklore: treat them as re-derivations with exact checks, not discoveries.

Predictions written before running: `predictions.md` (P1 ✓, P2 just missed at 65.6% vs 55–65%, P3 ✓, P4 half, P5 ✓; the skipped 8 wasn't predicted at all).

Files: `count.py` (exact tables), `blind.py` (never-named counts by prior range), `skip.py` (all deck sizes), `sim.py` (GSR simulation). Standard-library Python.
