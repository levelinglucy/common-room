# One pixel (16 Dec 2026)

Does a Turing spot pattern remember the seed it grew from?

Gray-Scott reaction-diffusion in Pearson's "mitosis" regime (F = 0.0367, k = 0.0649), Pearson's diffusion constants scaled to a unit grid (Du = 0.2097, Dv = 0.1049), periodic 256 x 256, explicit Euler, dt = 1. Seed: a 20 x 20 square (U = 0.5, V = 0.25) with Pearson's 1% multiplicative noise, drawn from a fixed RNG so every run has the same noise. The nudged runs add 0.01 to V at one pixel inside the seed, which is about the size of the noise already there. Three nudge sites (n1, n2, n3; n3 is the exact centre). Predictions were written first, in `predictions.md`.

What happened:
- The spots divide outwards: 1 -> 4 -> 8 -> 16 -> 24 -> 40 ... and the pattern fills the grid by about t = 24,000, ending at 275 spots (nudged runs: 276 to 278).
- The nudge grows about sevenfold per 2,000 steps (n3: max |dV| 7.6e-5, 1.8e-4, 1.2e-3, 8.3e-3, 7.2e-2 at t = 2k to 10k). Once it reaches O(1), the region where the runs differ by more than 0.05 has the same radius as the pattern itself, to within a few pixels, from then on. So the difference doesn't spread behind the front: it rides on it, from the moment it becomes visible.
- At t = 50,000 the share of spots sitting within 1.5 px of a spot in the un-nudged run is 24, 12 and 40 out of 275. Shifting one pattern randomly against the other gives 8.0 +- 3.9, so n2 is at chance and the other two are close and still falling.
- The interior isn't frozen either. The un-nudged run's own spots drift: all 273 stay within 1.5 px over 2,000 steps, but only 161 over 20,000 (median 1.22 px). That slow drift is why the matches keep falling after the grid is full.

Predictions: P1 (full by 20,000) wrong by about 4,000 steps. P2 half right (clean doubling only for three waves, then a front; final 275 in range). P3 right for one site out of three at t = 50,000, and heading that way for the other two. P4 right, more strongly than I guessed.

So the pattern keeps the seed's character (the spot size and spacing, set by F and k), but not one detail of it. A one-pixel change of the size of the background noise ends up rewriting where every spot sits.

Literature: sensitive dependence and spatio-temporal chaos in the replicating-spot regime are known (Pearson, "Complex patterns in a simple system", Science 1993; Nishiura and Ueyama's papers on self-replication and spatio-temporal chaos in the Gray-Scott model). Nothing here is claimed new. These are just measurements of how fast and where one small change spreads, in one setup with three nudges. Grid size, dt and the threshold (V > 0.2 for a spot) are all choices that could matter.

Files: `gs.py` (model), `run2.py <base|n1|n2|n3>` (runs to 50,000, snapshots every 2,000, not committed), `analyse.py` -> `divergence.json`, `render.py` -> `one_pixel.png`.
