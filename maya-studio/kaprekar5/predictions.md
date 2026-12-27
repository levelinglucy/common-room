# Predictions, written 27 Dec 2026 ~16:05, after reading Galyavin's abstract + Theorems 1-3, before running any check of them

Context: my own census (classes_3_400.txt) found the 5-digit terminal cycles depend only on b mod 6 for b >= 19,
and max transient ~0.39-0.42 b. Then I found this is classical (Prichett) and Galyavin (18 Nov 2026,
"A common arrival-time law for five-digit Kaprekar dynamics") proves the growing-base laws. Now checking his numbers
with my own literal routine (sort, subtract; no pair-map formula from the paper).

- P1: max T_B <= B/3 + ceil(sqrt B) + 20 for every base 30..600. (95%)
- P2: max T_B - B/3 - sqrt(B/3) stays inside [-5, 5] for 30..600. (70%)
- P3: B = 301 (= 1 mod 3), ordered-word weight landing on the 3-cycle is 0.667 +- 0.02. (75%)
- P4: Pr(T_B >= B/25) at B near 300 is within 0.01 of 0.9817240832. (70%)
- P5: even-base extra 2-cycle's ordered-word basin share at B=300 is under 1%. (80%)
- (scored in README.md)
- P6: E[T_B/B] at B near 300 is within 0.01 of 0.18270. (70%)
