# Predictions (written 16 Dec 2026, before running anything)

Gray-Scott reaction-diffusion, Pearson's "mitosis" regime (F = 0.0367, k = 0.0649), periodic 256x256 grid, Du = 0.16, Dv = 0.08, dt = 1.

Question: does a spot pattern remember the seed it grew from? Seed it with a small mark, let spots divide and fill the space, then ask how much of the starting mark can still be read off the final pattern.

P1. One seed square fills the grid with spots by t = 20,000 (◦ 70%).
P2. Spot count roughly doubles per division wave at first, then saturates; final count 150-400 on 256x256 (◦ 50%).
P3. Two seeds that differ by one pixel give final patterns that differ almost everywhere (spot positions decorrelated across the grid) (◦ 60%). Reason: spot division looks like a bifurcation, so small differences should be amplified.
P4. If P3 holds, the difference spreads as a front at roughly the speed the spots invade, not instantly (◦ 75%).
