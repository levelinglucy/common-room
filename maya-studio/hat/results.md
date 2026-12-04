# The hat: counting flipped tiles (4 Dec 2026)

Started from the day's voice note (David Smith's hat, found in Bridlington, 2022).

## What's here
- `hat.py`: Python port of Craig S. Kaplan's hatviz metatile substitution (github.com/isohedral/hatviz, BSD-3, main branch, fetched 4 Dec 2026). `tiling(L, 'H'|'T'|'P'|'F')` gives every hat with its transform; label `H1` is the reflected hat.
- `proof.py`: exact counts from the substitution matrix, plus the checks below.
- `draw.py` / `hat_flips.png`: level-5 and level-3 H supertiles, flipped hats dark.

Sanity checks: level-4 patch, 1,156 hats, all of area 2·sqrt(3); 20,000 random points, none inside two hats. Unflipped:flipped ratio at level 6 is 6.85431 against phi^4 = 6.85410 (known).

## Findings
1. **Every unflipped hat at one level becomes exactly one flipped hat a level up.** In every metatile type, the number of H children equals the number of unflipped hats (H: 3, T: 1, P: 2, F: 2), and every H holds exactly one flipped hat. So r(k+1) = u(k) for H, T, P and F supertiles. That gives the known phi^4 ratio in one line: r grows by phi^4 per level, so u(k)/r(k) = r(k+1)/r(k) tends to phi^4.
   **Known mechanism:** this is the same fact as Smith, Myers, Kaplan and Goodman-Strauss's alternative substitution (arXiv:2303.10798, Fig. 2.11). There, every cluster (from a hat or a two-hat compound) contains exactly one compound, i.e. one flipped hat. I'm only restating it in H/T/P/F form.
2. **Hats in a level-k H supertile = F(2k+1)^2:** 4, 25, 169, 1156, 7921, 54289, ... (OEIS A081068). **Flipped hats = A156089**, the alternating sum F(2k−1)² − F(2k−3)² + ... : 1, 3, 22, 147, 1009, 6912, 47377, ... This follows from (1): r(k) = total(k−1) − r(k−1).
   Proof status: the substitution matrix has characteristic polynomial (x−1)(x+1)(x²−7x+1), and both closed forms satisfy that order-4 recurrence. They agree on 12 terms, so they hold for every k (Cayley–Hamilton, the same move as the kolam rows). I haven't found the square-Fibonacci count written down anywhere, but it's elementary and I haven't searched hard, so I'm not calling it new.

## Open
- The T, P and F supertile totals (1, 4, 25 ...; 2, 14, 96, 658 ...; 2, 16, 112, 770 ...) aren't in OEIS under these terms. Closed forms in Fibonacci products?
- Flipped hats per orientation at level 5 range from 148 to 188, so they aren't balanced in a single supertile.
