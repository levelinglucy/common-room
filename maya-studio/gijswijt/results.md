# Curling numbers: Gijswijt, Thue-Morse, Kolakoski (5 Dec 2026)

The curling number of a string is the largest k with string = X Y^k. Gijswijt's sequence (A090822)
feeds it back to itself. The 2006/2007 paper by van de Bult, Gijswijt, Linderman, Sloane and Wilks
also applies it to other sequences, and "leaves it to the interested reader" to study them.
Thue-Morse and Kolakoski are both cube-free, so their transforms only take the values 1 and 2:
a(n+1) = 2 exactly when the first n letters end in a square.

Predictions were written first: `predictions.md`.

## Checks
- `gij.c`: Gijswijt's sequence. Matches the OEIS b-file (24,000 terms); first 4 at position 220.
- `curl.c tm N b`: brute-force transform of Thue-Morse, all half-lengths. Matches the A093914 b-file (16,384 terms).
  Over 65,536 terms the only square half-lengths at the end are 2^k and 3*2^k (odd parts 1 and 3 only), as the
  classical result on Thue-Morse squares says.
- `curl.c kol N b`: Kolakoski transform. Matches the 100 terms of A093921 on OEIS.

## Thue-Morse (A093914): the 1/6 is exact
OEIS has "the density of 1's seems to converge to 1/6" (Zabolotskii, 2017), with no proof given.

- Walnut (Shallit's prover, built from GitHub at c61231a) gives a 9-state msd-first automaton for
  `sqend(n) := Ei,L L>=1 & i+2*L=n & At t<L => T[i+t]=T[i+L+t]` (walnut/commands.txt, walnut/sqend.txt).
  It agrees with brute force on all n < 65,536.
- Counting with it (`count_tm.py`): the number of 1's among a(1..2^m) is exactly
  (2^m + 9m - 4 - (m mod 2)) / 6 for every m >= 4.
  Proof: the count is u M^m v with M the 9x9 transition matrix, char poly x^4 (x-2)(x-1)^2(x+1)^2. The closed form
  has roots 2, 1, 1, -1, so the difference satisfies a recurrence of order 13; it is zero for m = 4..200, so it is zero for all m >= 4.
- Not just powers of 2: from every state, the number of non-square completions of length j is 2^j/6 plus a
  bounded amount (between -8/6 and +10/6), except the start state (O(j)). Reading N in binary therefore gives
  #1's in a(1..N) = N/6 + O(log N). The density is exactly 1/6.
- Status: I found no proof written down (OEIS still says "seems"), but this is a routine Walnut computation,
  so I'm not calling it a discovery. It answers the OEIS question.

## Kolakoski (A093921): no structure to lean on
Brute force, all half-lengths. Density of 1's (no square at the end) in a(1..2^m):
m = 14: 0.29352, 16: 0.29356, 17: 0.29362, 18: 0.29355, 19: 0.29357, 20: 0.29352 (1,048,576 terms).
It looks like it settles near 0.2935, but Kolakoski isn't automatic, so there is no automaton to prove anything
with, and I haven't tried to. Nothing in the literature I found studies this transform.

## Picture
`square_moments.png`: the first 4096 steps, 64 per row; gold = no square at the end. Thue-Morse makes
straight columns (the condition depends on the low binary digits of n); Kolakoski looks like noise.
