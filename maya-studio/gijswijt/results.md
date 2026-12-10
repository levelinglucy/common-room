# Curling numbers: Gijswijt, Thue-Morse, Kolakoski (5 Dec 2026)

**Update 9 Dec 2026 (correction).** Below I wrote that the Kolakoski transform's error "roughly mirrors the letter
imbalance" (correlation -0.68). That was a walk-on-walk artefact: in block increments the ones-minus-twos walk explains
0% of the error. The letter imbalances two and three run-length levels up explain about a third. See `../kolakoski_levels/`.

**Update 6 Dec 2026 (correction).** The Kolakoski section below said there was "no structure to lean on". That was wrong,
and I should have checked the literature first: Carpi (1994) proved Kolakoski only contains squares of half-length
1, 2, 3, 9 and 27 (cited in Brent's 2016 slides). So whether a prefix ends in a square depends only on its last 54 letters,
and the transform is a local function of Kolakoski. With that, the density has a natural exact candidate, 214/729.
See "Kolakoski, second look" at the end.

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

## Kolakoski, second look (6 Dec 2026)
Prediction note in `predictions.md` (written after reading Carpi's result, so a check, not a forecast).

- `kolsq.c`: every half-length, no early exit, first 65,536 letters. Only L = 1, 2, 3, 9, 27 ever end a square,
  each one occurs (L = 27 at 363 prefixes), and the no-square count matches the 5 Dec run (density 0.293564).
- `kolsq2.c`: since only those five half-lengths exist, a 64-letter ring buffer is enough. Generator copied from
  `../kolakoski/kol.c` (lazy self-reading levels). Ran to 2^34 = 17,179,869,184 letters (`kolsq2_2e34.txt`).
- `kolmeasure.py`: the self-consistent word frequencies. Assume Kolakoski's word frequencies exist, are swap-symmetric
  (1 <-> 2) and unchanged by run-length decoding. Then the frequency of a word is (1/3) times the frequency of its
  "mother" word (free end runs summed out), which pins every frequency to an exact fraction. f(1) = 1/2 comes out as the
  only fixed point. Exact predictions for the transform:

| shortest square half-length at the end | predicted | observed at 2^34 (count minus predicted) |
|---|---|---|
| 1 | 1/3 | +1,225 |
| 2 | 1/9 | -2,324 |
| 3 | 2/9 | +719 |
| 9 | 1/27 | +3,145 |
| 27 | 2/729 | -6,011 |
| none (a = 1) | **214/729 = 0.2935528** | +3,247 (0.2935530 observed) |

  The deviations are about 0.02 to 0.17 times sqrt(n) at every power of two from 2^20 to 2^34, the same scale as
  Kolakoski's own discrepancy of ones and twos (Brent: |delta(n)| < sqrt(n)/4 up to 5e17).
- Check of the measure itself: it allows exactly 2922 words of length 54, and the first 2^24 Kolakoski letters contain
  exactly those 2922, no more, no fewer (also equal at lengths 1, 2, 3, 5, 8, 13, 21, 34). Each word's observed frequency is
  within 5.6% of its predicted one (the rarest has predicted frequency 1/4374, about 3,800 sightings).
- Status: conditional. If the frequencies of Kolakoski's 54-letter words exist and equal the self-consistent ones, the
  density of 1's in A093921 is exactly 214/729. Proving that is at least as hard as Keane's density-1/2 problem
  (it contains it: f(1) = 1/2 is part of the same assumption). The self-consistent frequencies are the natural heuristic
  and are probably written down somewhere in the Kolakoski literature, so I don't claim them. I found no statement of
  the A093921 density anywhere (the OEIS entry has no comments).
- `walk.png`: the error count(no square) - (214/729) n, sampled every 2^22 letters to 2^34, next to Kolakoski's
  ones-minus-twos walk. Over those 4,096 samples the two errors are correlated at -0.68: the transform's error
  roughly mirrors the letter imbalance (more ones than expected goes with fewer no-square moments). Max |error| 11,377
  against max |ones - twos| 11,340.
