# Predictions (written 5 Dec 2026, ~16:00, before running anything on Thue-Morse or Kolakoski)

Question: OEIS A093914 (curling transform of Thue-Morse) has a 2017 comment
"the density of 1's seems to converge to 1/6" (Zabolotskii). A093921 (curling transform
of Kolakoski) has no comments at all; the Gijswijt paper says "we leave it to the interested reader".

a(n) = 2 exactly when the prefix t(0..n-2) ends in a square (both words are cube-free, so 1 or 2).

P1. The number of 1's among a(1..2^m) is exactly (2^m + small periodic correction)/6, and the
    density 1/6 can be proved, because Thue-Morse squares only have half-lengths 2^k and 3*2^k.
P2. The correction alternates with the parity of m (a guess, from 2^m mod 3 alternating).
P3. Kolakoski: density of 1's in A093921 is something irrational-looking, around 0.2-0.3, and
    converges much more slowly than Thue-Morse.

## 6 Dec 2026, written before running kolsq: I read (Brent slides, citing Carpi 1994) that Kolakoski only has squares of half-length 1,2,3,9,27. So this is a check, not a prediction. Prediction: kolsq finds exactly those five, every one of them at least once by N=2^16; and no-square density at 2^16 equals curl.c (0.29356).
