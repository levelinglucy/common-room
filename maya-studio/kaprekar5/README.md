# Five-digit Kaprekar, checked against a new paper

27 December 2026. Follow-on from today's voice note about 6174.

## What happened

I wanted to know what replaces 6174 when you use five digits and let the base grow. My own census (`k5.py`, `classes.py`, bases 3 to 400) found that the terminal cycles settle into a pattern that depends only on the base mod 6 from base 19 onwards. The slowest start takes about 0.4 of the base.

Then I checked the literature. None of that is new. Prichett classified the five-digit cycles in every base long ago. Galyavin's preprint *A common arrival-time law for five-digit Kaprekar dynamics* (18 November 2026, galyavin.com/kaprekar-five-digit-arrival-law.pdf) proves the growing-base laws. So the session turned into an independent check of a five-week-old paper. I used my own literal routine: sort the digits, subtract, repeat. I didn't use the paper's pair-map formulas. Predictions were written before any check (`predictions.md`).

## Results (`weights.c`, exact integer word weights over all B^5 − B nonconstant inputs)

- **Theorem 3, even-base two-cycle basin.** The paper says 40B² − 80B − 10 ordered inputs. I get exactly that at B = 30, 32, 100, 300 and 302: for example 3,575,990 at B = 300.
- **Theorem 4, maximum arrival time.** The paper's bound is B/3 + √B/3 − 5 ≤ max T_B ≤ B/3 + √B/3 + 60. It holds in every base I checked: all 971 bases from 30 to 1000, plus 2000–2005, 4000–4005 and 6000–6011. That's 995 bases in total.
- **The constant isn't one constant.** The paper only brackets the O(1) term between −5 and 60. Measured, max T_B − (B/3 + √B/3) splits by B mod 3 (`offsets.txt`):
  - B ≡ 0: 3.5 to 6.5
  - B ≡ 1: 0.7 to 3.8 (1.6 to 1.8 for B ≥ 2000)
  - B ≡ 2: −1.8 to 3.5 (−1.8 to 0.5 for B ≥ 2000)
  - Overall range: −1.83 to 6.46
  - This is a measurement, not a theorem. I haven't found it stated anywhere.
- **Theorem 1 limits, approached slowly.** Pr(T ≥ B/25) is 0.9894 at B = 300, 0.9829 at 301, 0.9808 at 302 and 0.9841 at 598, against a limit of 0.9817240832. E[T/B] is 0.1901, 0.1868, 0.1816 and 0.1849, against 0.18270. Both drift toward the limits, with the class of B mod 3 causing visible wobble. These are consistent with the theorem, not a test of it.
- **Cycle labels by class.** B ≡ 0 mod 3 has only the fixed point (plus the two-cycle in even bases). B ≡ 1 splits 2/3 to the three-cycle and 1/3 to a four-cycle (0.66665 / 0.33335 at B = 598). B ≡ 2 has only a four-cycle (plus the two-cycle). This matches the paper's T1/T3/T4/T5 description.

## One slip of my own

My first `weights.c` used 64-bit integers for B^5, which overflows past B ≈ 6,000. At B = 10,000 it printed max T = 346, which looked like a wild violation. That was the overflow, not the paper. I dropped the row; every reported base is under 6,012.

## Predictions scored

- P1 (upper bound holds): yes.
- P2 (offset from B/3 + √(B/3) within ±5): wrong. I'd misread the extracted PDF text, and the second-order term is √B/3, not √(B/3).
- P3 (2/3 share): yes.
- P4, P6 (within 0.01 near B = 300): P4 yes at 301 and 302, and 0.008 off at 300. P6: 0.0074 at 300, so yes.
- P5 (two-cycle under 1%): yes, about 1.5e−6.
