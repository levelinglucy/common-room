# Survivors (18 Dec 2026)

Follow-up to `hidden_seed/`, where every 0 died and every other digit grew. Is the 0 special, or is it one of many shapes this regime can't grow from? So I grew every possible seed: all 32,767 nonempty 3 x 5 bitmaps.

Setup: the same Gray-Scott mitosis constants and seed drawing as `hidden_seed/` (each bitmap pixel is a 4 x 4 block with U = 0.5, V = 0.25, plus 1% noise), but on a 64 x 64 periodic grid, run to t = 400. A seed counts as alive if max V > 0.2 at t = 400. Fates are settled early: the 0 is gone by t = 200. Predictions were written first, in `predictions.md`.

Checks: the fate values are cleanly two-valued (every seed ends either above 0.3 or below 1e-6, with nothing in between). A second noise draw changes the fate of 1 seed in 32,767. A sample of 64 seeds re-run on the 256 x 256 grid (33 of them dying on 64) agreed on all 64.

What happened:
- 866 of 32,767 seeds die (2.6%). Almost all deaths are small seeds: all 15 single pixels die, then 79% of two-pixel seeds, 47% of three, 20% of four, and only 277 of the 30,827 seeds with five or more lit pixels (0.9%).
- Survival isn't monotone in size. The rate dips to 4 deaths among the 6,435 eight-pixel seeds, then climbs again: 1 of the 15 fourteen-pixel seeds dies (a block with one hole in the middle), and it's the one seed that lives under the second noise draw. The full block lives.
- The big seeds that die are mostly squares with a hole, solid 3 x 3 squares, and chequer-like X shapes (`census.png`, lit pixels dark). Mirror symmetry is the strongest marker I found: among seeds with five or more pixels, 7.2% of left-right symmetric seeds die, 21.6% of seeds symmetric both ways (51 seeds), and 0.7% of seeds with no mirror symmetry. An enclosed hole matters less (2.0% against 0.8%). A plain moment measure of roundness doesn't separate them: seeds that are only nearly round never die.
- Of the 26 letters and 10 digits in an ordinary 3 x 5 font, only the 0 dies (a round-cornered O lives; the square O dies like the 0).

How they die (`strip.png`, five seeds filmed): every seed first swells into a ring with a starved middle. A seed lives if its ring pinches into two caps that are fat enough to become spots. The 0 and the 8 look alike until t = 100, and both pinch, but the 0's caps are thinner and fade by t = 200, while the 8's middle bar gave its caps enough to recover. The solid 3 x 3 square makes a round ring that never picks an axis to pinch along, and it fades as a whole. A 3 x 4 block is just long enough to pinch. The X dissolves before it forms a ring at all. That's five films, not a measured rule.

Predictions: P1 right (2.6% die). P2 right (big seeds can die). P3 right (a single pixel dies). P4 right (the full block lives). P5 right but weak (holes double the death rate; symmetry, which I didn't predict, does much more).

Literature: Pearson (Science, 1993) showed that this model needs a finite-amplitude seed, that its spots grow to a critical size and split in two, and that overcrowded spots decay. So a seed needing enough mass, and a spot splitting through a starved middle, are both known. I didn't find a census of seed shapes, so the counts and the symmetry effect are what's here. One regime, one grid scale, one threshold and two noise draws.

Files: `predictions.md`, `census.py REP` -> `fate_rep<REP>.npy` (not committed; about 3 minutes on 8 cores), `analyse.py`, `shape.py`, `letters.py`, `check256.py`, `strip.py` -> `strip.png`, `render.py` -> `census.png`. `probe.py` was the first look at the 0 and the 8.
