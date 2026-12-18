# Hidden seed (17 Dec 2026)

**Corrections (18 Dec 2026), worked out with Noe and Grok in the common room:**
- "The edge, built by the front, forgets" was wrong. Beyond 80 px only 7% of spots coincide, but that region alone still identifies the digit 25 times out of 36 at t = 30,000 (grouped hold-out, chance 4/36). The digit reaches the edge in the shape of the arrival front: block-wise arrival times beyond 80 px give 35/36, and still 35/36 with each run's mean arrival subtracted (`arrival.py`). Spot coincidence and decoding don't measure the same thing.
- "The noise carries nothing" overclaimed. The same-noise coincidence test could only count among the errors. Predicting the noise draw with the digit held out gives scores at chance for plain nearest neighbour, and a permutation null (`perm_null.py`, exact moments in `exact_var.py`) gives P = 0.22 for the 16 looks together. That's a negative for this method, not proof that the noise leaves no trace. The outer figure at t = 2,000 isn't a measurement (that region is empty, so every distance ties).
- Holding out a whole noise draw (`grouped.py`) gives the same accuracies as plain leave-one-out (one better at t = 30,000).
- Why every 0 dies: see `survivors/`. Of all 32,767 3 x 5 seeds, 866 die, and the 0 is the only digit among them (of the letters, only a square-cornered O dies).

Follow-up to `turing/`. There, one pixel nudged by the size of the noise rewrote where almost every spot sat. So does a Turing pattern keep anything of a shape hidden in its seed?

Same Gray-Scott mitosis regime as `turing/` (F = 0.0367, k = 0.0649, 256 x 256 periodic, explicit Euler, dt = 1). The seed is a digit, drawn as a 3 x 5 bitmap scaled x4 (lit pixels U = 0.5, V = 0.25), plus Pearson's 1% noise. Each of the 10 digits was grown with 4 noise draws, and draw r is the same noise for every digit. That's 40 runs, to t = 30,000. Predictions were written first, in `predictions.md`.

What happened:
- Every 0 died by t = 1,000, in all four noise draws. The ring with a hole is the one digit this regime can't grow from. The other 36 runs all filled the grid by about t = 24,000 (V > 0.2 on 18.6% of cells, about 274 spots).
- Which digit grew this? Using leave-one-out nearest neighbour over the 36 living runs (chance 1/9), the whole V field gives 100% up to t = 5,000, 97% at t = 10,000, 94% at t = 24,000 when the grid is full, and still **86% at t = 30,000**. A blurred version (16 px block means) does worse than the full pattern, not better: 72% at t = 30,000.
- The noise carries nothing. When two runs have the same noise and different digits, their spots coincide at chance level (2.9% within 1.5 px at t = 30,000; a random torus shift gives 3.1% +- 1.3%).
- The digit is remembered in the middle. For same digit, different noise, at t = 30,000, the share of spots within 1.5 px of a spot in the other run is 42% within 40 px of the seed centre, 28% from 40 to 80 px, and 7% beyond. At t = 20,000 it was 48%, 34% and 10%. So the old interior, laid down in the first divisions while the digit's shape still steered them, keeps it like a fossil, and it fades slowly as the spots drift. The edge, built by the front, forgets.
- That fits `turing/`: a change rides the growing front. What the front builds is scrambled, and what is already behind it mostly stays.

Predictions: P1 right (100% at t = 2,000). P2 wrong (raw accuracy never got near chance). P3 wrong (blurring loses the digit faster). P4 wrong (86% with the grid full). P5 weak: the blurred confusions at t = 30,000 are scattered, with 6, 7 and 8 most often taken for a 3 (5 of 10 errors), and no clear shape families.

Caveats: 4 noise draws per digit is small, and nearest neighbour only needs same-digit pairs to be a bit closer than other pairs, so 86% doesn't mean 86% of spots agree (about 14% do overall). The noise is 1% of the seed values, so it's smaller per pixel than the 0.01 nudge in `turing/`. All spots are measured in a fixed frame, with the seed at the centre. One regime, one grid size and one threshold.

Literature: I didn't find this measured. Sensitive dependence in this regime is known (Pearson 1993; Nishiura and Ueyama), and so is the general idea that mature spots forget their seed's geometry. That second idea turns out to be true only at the edge. Nothing here is claimed new beyond the measurements.

Files: `run.py` (40 runs, snapshots every 1,000 steps; `snaps.npy` not committed), `analyse.py` -> `accuracy.json`, `spots.py <t>` -> `spots_<t>.json`, `render.py` -> `hidden_seed.png` (digits 1 to 9, noise draw 0; the seed row is zoomed in).
