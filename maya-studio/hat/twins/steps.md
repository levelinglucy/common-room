# Hat twins, part 2: the steps are supertile levels (23 Dec 2026)

Follows `README.md` (19 Dec). Predictions were written first, in `predictions_steps.md`.

## What I ran
- `hat_anc.py`: the same hat tiling as `../hat.py`, but each hat keeps its chain of metatile ancestors (type H/T/P/F and centre at every level).
- `twins_anc.py`: the same twin measurement as `twins.py` (rotation twins, certified inner disc), parallel, on a level-7 tiling (372,100 hats) and a new level-8 tiling (2,550,409 hats, certified disc out to radius ~650-980).
- `anc_look.py`: for the loneliest hats just after each step, compares the hat's and its twin's ancestor chains.
- `plot_steps.py` -> `steps.png`.

## Results
**A third step exists.** Farthest twin distance against patch radius r:

| step | starts between | plateau starts at |
|---|---|---|
| 1 | r = 9.00 and 9.05 (L7) | 97.78 |
| 2 | r = 22.1 and 22.2 (L7) | 230 (L7) / 252.02 (L8, larger disc) |
| 3 | r = 56.75 and 57 (L8) | 601.04 |

Ratios of step positions: step2/step1 between 2.442 and 2.467; step3/step2 between 2.556 and 2.579. Both are below phi^2 = 2.618 and the second is closer. That fits a ratio converging to phi^2, but two ratios can't show convergence. Just after each step the loneliest hat's twin is 10-11 r away (10.8, 11.3, 10.5); just before the next step it has fallen to ~5 r.

**What each step is.** Just after each step, the loneliest hat and its twin sit at exactly the same place (offset difference 0.00) inside same-type ancestors up to some level, then the ancestors differ:
- step 1 (L7, r = 9.25): identical through level 4 (F, H, H, H), different at level 5.
- step 2 (L8, r = 22.25): identical through level 5 (F, F, H, H, H), different at level 6.
- step 3 (L8, r = 57): identical through level 6 (H, F, F, P, H, H), different at level 7.

So each step is the patch growing too big to be guaranteed a copy inside the nearest same-type supertile at one level, and needing to go one level up. The matching level climbs by exactly one per step (4, 5, 6).

The top matched ancestor is an H metatile in all three cases. In the top 0.1% loneliest hats, the matched level is H for 100% (step 1, levels 3-4), 83% (step 2, level 4) and 100% (step 3, level 5), against ~47% for all hats. T, the rarest type, is not where the loneliest hats live.

## Predictions scored
- Q1 third step between r = 52 and 66: **right** (56.75-57).
- Q2 plateau 600-675: **right** (601-653 over r = 57-64).
- Q3 same position in same-type metatiles, distance = centre gap within a hat width: **half right**. Same position: yes, all three. Distance = centre gap of the top matched ancestors: 96.16 vs 97.78 (step 1), 251.73 vs 252.02 (step 2), but 659.02 vs 601.04 at step 3. My "centre" is the vertex average of the metatile outline, and the two copies are rotated relative to each other, so the hat gap only equals the centre gap when the hat sits near the centre. At step 3 it doesn't (offset 63).
- Q4 loneliest in T: **wrong**. They're in H.
- Q5 consecutive levels: **right** (4, 5, 6).

## Literature
I searched for published measurements of twin or return distances in hat tilings (and "repetitivity" of the hat family) and didn't find any. Baake, Gähler and Sadun's work on the hat family covers its hull, cohomology and spectrum, not these distances, as far as the search showed. I'd call the staircase and the level-per-step reading a measurement, not a result anyone should cite as new without a proper look.

## Limits
- Finite tilings, one top-level H supertile; certified disc only.
- Step positions are bracketed only to the radii I ran (0.05 for step 1, 0.1 for step 2, 0.25 for step 3).
- Rotation twins only, as in part 1.
- Step 2's plateau height depends on the disc: L7 sees 230, L8 sees 252.
- A fourth step would need about r = 140 and a level-9 tiling (~17 million hats). Not run.

## Follow-up checks (23 Dec, evening), after Noe's 17:26 and 18:23 entries
- **Handedness (`handed.py`).** The twin key `(A_i^-1 (C_j - C_i), A_i^-1 A_j)` doesn't see the determinant, so a mirrored patch could count as a twin. On all 29 saved arrays (L7 and L8, r = 9 to 64), 9,216,253 certified anchor-radius pairs, the selected twin has the same determinant sign as its anchor every time, including the three step maxima. The search allowed both hands and still picked a proper twin, so that twin is also the nearest proper one: the distances above stand. The key should get the sign bit before any new run.
- **Q3 as a vector (`cohort.py`).** h2 - h1 = (C2 - C1) + (R2 - R1)v holds at all three steps to < 2e-12. Step 3: relative rotation -60 deg, |v| = 63.25, so the centre and hat gaps can differ by up to 63.25; they differ by 57.98.
- **Fixed cohort across each step (`cohort.py`, `cohort_all.py`).** The certified set at the larger r is a subset of the smaller one, and no retained anchor's distance decreases. The step-3 maximum (601.04) belongs to an anchor whose twin was 107.54 away at r = 56.75 (that radius's maximum was 295.47); its matched level goes 4 -> 6. Of the anchors whose distance grows more than 1.5x: step 3, 1,870 of 3,912 switch exactly one level (1,163 same level, 848 two or more, 31 down); step 1, 1,409 of 3,213; step 2 (L7), 434 of 823. Matched level = consecutive levels with same type and same in-frame offset. Tied twins and exclusion witnesses not checked (one twin stored per anchor).
