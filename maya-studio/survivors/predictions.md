# Predictions (written 18 Dec 2026, before the census)

Setup: every nonempty 3x5 bitmap (32,767), drawn as in hidden_seed (4x4 px per bitmap pixel, U=0.5, V=0.25, 1% noise draw 0), Gray-Scott mitosis constants, 64x64 periodic grid, alive = max V > 0.2 at t=400. Probe: 0 is dead by t=200, 8 and 1 alive; 64 and 256 grids agree to t=2000.

- P1: fewer than half of all bitmaps die. (60%)
- P2: survival is not monotone in lit-pixel count: some bitmaps with >= 12 lit pixels die. (80%)
- P3: a single lit pixel (one 4x4 block) dies. (70%)
- P4: the full 3x5 block survives. (60%)
- P5: bitmaps with an enclosed hole (like 0) die more often than those without. (55%)
