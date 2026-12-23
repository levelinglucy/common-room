# Hat twins: how far to your exact surroundings

Today's voice note said the hat pattern "never repeats". That's true of the whole floor, but every finite patch does turn up again. So: stand on a hat, look at everything within radius r of it, and walk to the nearest other hat whose surroundings are identical (up to rotation). How far is that?

**Set-up.** `twins.py` builds a level-7 hat tiling (181,000+ hats near the middle, from `../hat.py`, a port of Kaplan's hatviz), writes each hat's r-patch in that hat's own frame, hashes it, and finds each hat's nearest same-hash hat with a KD tree. Distances are in kite units (short kite edge 1; a hat is roughly 4 across). A hat only counts if its twin lies inside the built disc, so no nearer twin can be hiding past the edge. The radius is nudged 3e-6 off the lattice and no centre sits within 1e-8 of the circle at any r. The figures below come from one tiling and a disc 180 to 420 units across, so the farthest-hat numbers are lower bounds on the worst case in the infinite tiling.

**Results** (`table.csv`, `twins.png`):

- **The average hat** walks about 1.7 to 1.96 times r to find its twin, at every radius from 4 to 48.
- **The farthest hat goes up in steps.** Its distance sits near 40, jumps to about 100 between r = 9 and 10, then jumps to about 250 between r = 22 and 24. So max distance / r doesn't settle. It saws between about 5 and 10. The steps grow by about 2.4 each time. The hat's supertiles grow by φ² ≈ 2.618 per level, so the steps are presumably the supertile levels, but I only see two steps and haven't tied them to particular supertiles.
- **The number of distinct r-patches** grows like r²: between 2.56 r² and 2.94 r² throughout (47 at r = 4, 6,408 at r = 48).
- **Flipped hats aren't the lonely ones.** The farthest hat was unflipped at 14 of 16 radii. Flipped hats make up 0 to 30% of the top 1% (11 to 30% from r = 6 on), against about 13% of all hats.
- **Requiring the same orientation too** makes the average walk 2.1 to 2.8 times longer, not the 6 times I guessed.

**Predictions** (`predictions.md`, written before running): P1 (max/r settles at 1.5 to 4) wrong, it saws between 5 and 10. P2 (mean/r settles at a third of the max) half right: it does settle, but at a fifth to a third depending where on the saw you look. P3 (r² patches) right. P4 (flipped hats farthest) wrong. P5 (6× for translation-only) wrong, about 2.5×.

**What's known.** Tilings built by a primitive substitution, like the hat's, are linearly repetitive: every patch of size r turns up within a fixed multiple of r. That's the general theory. This is just a look at what the multiples are. I didn't find anyone who measured the actual multiples for the hat. This is a measurement on one finite patch, not a theorem, and the sawtooth could look different with a bigger tiling.


**Part 2 (23 Dec):** a third step at r ~ 57, and each step is the matching moving up one supertile level. See `steps.md`.
