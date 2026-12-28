# Predictions (written 2026-12-28 ~15:50, before any code ran)

Question: hand me a 52-card deck that started in new-deck order and was riffled m times (GSR model).
How well can I tell m from the deck alone? (Bayer–Diaconis: P(deck) depends only on rising sequences r.)

P1. Reproduce Bayer–Diaconis Table 1 (TV 1,1,1,1,.924,.614,.334,.167,.085,.043) and Trefethen info (225.58 ... 0.0082) exactly.
P2. With m uniform on 0..10, the best guesser (MAP on r) is right about 55-65% of the time overall.
P3. Per-m: m = 0..4 identified almost always (>90%); accuracy collapses around m = 6-7.
P4. Telling m from m+1 (best possible, 50/50 prior) stays above 90% through m = 4, about 75% at m = 6, near 55% by m = 9.
P5. A GSR simulation (20k decks per m) matches the exact r-distribution within noise.

## Appendix: results (added after running, 2026-12-28; text above untouched)
P1 ✓ both tables to every printed digit. P2 ✗ (just): 65.6%. P3 ✓ (0-4 at 1.0000; m=6 37.6%). P4 half: 98.2% at 4v5 ✓, 66.6% at 6v7 (said ~75) ✗, 52.1% at 9v10 (said ~55) ≈. P5 ✓ (chi2 ≤ 19.9 on 14 df).
Not predicted: no 52-card deck ever names m = 8; r ≥ 27 always votes "infinitely many".
