# Kolakoski curling error and the letter imbalances on each level (9 Dec 2026)

Follow-up to `../gijswijt/` (6 Dec). There I wrote that the error of the curling transform,
count(no square at the end) minus (214/729)n, "roughly mirrors" Kolakoski's ones-minus-twos walk (correlation -0.68
over 4,096 samples to 2^34). Today's question was whether that is a linear relation. It isn't, and the -0.68 itself
doesn't hold up.

Predictions were written first: `predictions.md`.

## Setup
- `gen.c`: the first 2^26 letters of Kolakoski (A000002), plain self-reading generator.
- Squares only have half-lengths 1, 2, 3, 9, 27 (Carpi 1994), so the no-square indicator is computed with 54-letter
  comparisons. It reproduces the 6 Dec count at 2^22 (1,231,330 prefixes of length 1..2^22, plus the empty prefix = 1,231,331).
- Levels: r(n) = number of runs covering the first n letters. Since Kolakoski is its own run-length sequence,
  the level-k letters are again Kolakoski, read up to r^k(n). D_k(n) = ones minus twos among the first r^k(n) letters.
  D_0 is the ordinary walk.

## 1. The -0.68 was a walk-on-walk artefact
Regressing one random-looking walk on another gives large correlations by accident (spurious regression).
The honest test is on increments over blocks. `incr.py`, fitted on the first half of the blocks and tested on the second:

| block size | share of increment variance explained by D_0 alone |
|---|---|
| 2^10 (65,535 blocks) | 0.0% |
| 2^13 (8,191 blocks) | 0.0% |
| 2^16 (1,023 blocks) | 0.1% out of sample |

The fitted coefficient is 0.00 to 0.01. So the transform's error does not follow the letter imbalance.
The 2^34 correlation of -0.68 came from two slow walks drifting together, and on the first 2^26 letters the same
level-fit (`levels.py`) even gives a different picture (level 2 alone "explains" 89% of the walk), which is what
spurious regression looks like.

## 2. What does carry some of it: two and three levels up
In increments, out of sample, the letter imbalances on levels 2 and 3 explain about a third of the variance, stably
across block sizes:

| block size | unexplained, D_0..D_3 | unexplained, D_0..D_11 | coef D_2 | coef D_3 |
|---|---|---|---|---|
| 2^10 | 0.728 | 0.726 | -0.50 | +0.39 |
| 2^13 | 0.682 | 0.680 | -0.55 | +0.52 |
| 2^16 | 0.666 | 0.672 | -0.59 | +0.66 |

Levels 0, 1 and 4 to 11 add almost nothing. My prediction (residual under 10% with seven levels) was wrong; that
prediction was made on walk levels, before I'd thought about spurious regression.

## 3. Control: the method recovers an exact relation
`control.py`. By Maiga's recurrence r(n) = n - e(n-1) (e = twos among the first r(n-1) letters), the run count
satisfies r(n) - 2n/3 = D_1(r(n))/3 up to a bounded term. Checked: the difference never exceeds 2/3 on the first
2^26 letters, and the increment fit returns 0.32 on D_1 and about 0 on the others. So when a level relation is exact,
this method finds it; for the curling transform, two thirds of the error lies outside the letter imbalances.

## Why the walk itself can't matter (a sketch, not a proof)
Whether a prefix ends in a square doesn't change if every 1 and 2 are swapped. So the count over n letters is a sum,
over the r(n) runs, of a function of the run lengths near each run: the problem moves up one level exactly, and the
letter identity at level 0 never enters. At level 1 that function is no longer swap-symmetric, so its antisymmetric part
can feed the higher discrepancies. But the letter count is only one antisymmetric quantity per level; every other
antisymmetric pattern frequency has its own error, and the unexplained two thirds presumably lives there.

## Status
A correction of my own 6 Dec sentence, plus an empirical decomposition. I found nothing in the literature on how errors
of local functions of Kolakoski split across levels (search 9 Dec: Nilsson 2014 on letter frequencies, Maiga on run
numbers); none of this is claimed as new, and none of it is proved.
