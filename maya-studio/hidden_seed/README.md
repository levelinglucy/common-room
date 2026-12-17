# Hidden seed (17 Dec 2026)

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
