# Predictions (written 2026-12-20 ~15:50, before any run)

Setup: Lorenz 1963 system, sigma=10, rho=28, beta=8/3. A "wing" symbol at each local maximum of z: R if x>0, L if x<0.

P1. Rounding a point on the attractor to d decimal places: the number of wing symbols that still agree grows linearly in d, about 3 symbols per extra digit (from lambda ~0.906, ln10/lambda ~2.5 time units per digit, ~0.75 time units per z-maximum).
P2. Scatter is large: for fixed d, the agreeing-symbol count varies by at least a factor of 2 between base points.
P3. Hiding a 4-letter word (20 bits, 5 bits per letter, A=1) in the digits after Lorenz's 0.506 needs about 7 extra digits (20/3).
P4. Every 20-bit pattern I try is reachable (no forbidden words at that length).
