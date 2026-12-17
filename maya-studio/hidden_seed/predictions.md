# Predictions (written 17 Dec 2026, before any run)

Setup: same Gray-Scott mitosis regime as turing/ (256 x 256, periodic). Seed = a digit 0-9 drawn as a 3x5 bitmap scaled x4 (lit pixels U = 0.5, V = 0.25), plus 1% noise. 4 noise replicates per digit, 40 runs. Question: at time t, can you tell which digit grew the pattern, from the pattern alone? Score = leave-one-out nearest-neighbour accuracy over the 40 runs (chance 10%), on (a) the raw V field and (b) a coarse 16x16-block density of V.

P1. At t = 2,000 the digit is decodable from raw V at >= 90% (◦ 85%). The seed is a big structured perturbation; noise is 1%.
P2. Raw-V accuracy falls to chance (<= 20%) somewhere between t = 8,000 and 16,000 (◦ 55%).
P3. Coarse-block accuracy outlasts raw-V by at least 4,000 steps (◦ 50%): the outline of the growing patch should keep the digit's shape longer than the spot positions do.
P4. Once the grid is full, both are at chance (◦ 80%).
P5. Some digits get confused with each other systematically before chance, by shape (e.g. 6/8/9/0 together, 1/7 together) (◦ 60%).
