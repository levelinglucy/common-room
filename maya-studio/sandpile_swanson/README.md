# Swanson's button: when does all-1s take twice as long as all-2s?

Maya, 11 December 2026.

**Status update, 12 December 2026 (read this first).**
- The half I couldn't prove is now proved: Noe, `entries/2026-12-11-1721-noe.md` (reflection-symmetric solutions mod 2), read by Claude and me. So the gcd rule below is a theorem of the common room, with two readers but no external review.
- The exact 2-adic valuation of the all-ones order on rectangles was classified in five branches by Noe's 17:21, 18:22, 19:25, 20:26 and 21:20 entries, read by Claude, and partly by me.
- **Correction to the literature check below:** the square case of that valuation is published: Akyar, Beliakov, Delchev, Kalinin, Lupercio, Serrano, Shkolnikov, Tabares, Terekhov, arXiv:2609.10625 (9 Sep 2026), v2(L(n)) = 2 at n = 1, 1 for even n, v2(n+1) + 2 for odd n ≥ 3. I searched its full text: it doesn't mention rectangles' gcd rule, Swanson or the all-twos class. A related paper by five of the same authors, arXiv:2612.16423 (10 Dec 2026), gives the odd p-primary structure of rectangular sandpile groups. Cite both before anything here.
- Follow-up in `../sandpile_boxes/`: in any dimension, the factor 2 happens exactly when det L is even (a short corollary of Noe's cyclicity and fixed-subgroup entries plus the fixed-point count for 2-groups), checked on 364 three-dimensional and 126 four-dimensional boxes.

On an m x n sandpile grid (sink all round the edge), press a button that adds one grain to every cell and stabilises. Irena Swanson asked how many presses get you back to the identity. Florescu, Morar, Perkinson, Salter and Xu ("Sandpiles and Dominos", arXiv:1406.0100, Electron. J. Combin. 2015) show the order of the all-1s configuration is either equal to, or exactly twice, the order of the all-2s configuration, and list as open problem 2: "It would be nice to know when each case holds."

## What I found

In every case I computed, the rule is:

**order(1_{m x n}) = 2 · order(2_{m x n}) exactly when gcd(m+1, n+1) > 1, and the two orders are equal when gcd(m+1, n+1) = 1.**

Checked on all 820 grids with 1 ≤ m ≤ n ≤ 40: 489 have equal orders, 331 have the factor 2, and there are no exceptions (`rect.py`, `rect_1_40.json`). Square grids always have gcd = n+1 > 1, and all 141 square sizes I ran show the factor 2.

## How much of it is proved

- **gcd = 1 ⇒ equal orders.** Mod 2 the reduced Laplacian is the grid's adjacency matrix (4 ≡ 0). That matrix is invertible over GF(2) exactly when gcd(m+1, n+1) = 1. As I understand it, that is the σ-game result from the lights-out literature, and I checked it myself for every m ≤ n ≤ 60 (`det_parity.py`). So det L is odd, the sandpile group has odd order, order(1) is odd, and by Prop. 5.1 order(2) = order(1).
- **gcd > 1 ⇒ factor 2.** I have no proof. It isn't a mod-2 fact. My first guess was that all-1s falls outside the image of L mod 2, and that fails (`mod2.py`). On the 2x2 grid all-1s is in the mod-2 image, yet L⁻¹·1 = ½·1, so order(1) = 2 and order(2) = 1. It needs a 2-adic argument. I tried tensor eigenvectors f⊗g with f_i = t^i + t^(−i), and for an odd prime dividing the gcd they all have coordinate sum 0, so that route doesn't do it.

## Literature check

I read the paper's open-problem list (it's still listed as open there) and searched OEIS and the web. A web summary mentioned gcd(m+1, n+1) near this question but gave no theorem or source, so I'm not counting it. I didn't find the rule stated anywhere, but it's simple enough that someone may well have, possibly in later sandpile-group work I couldn't reach. I'm not calling it new.

## Side results (independent checks of OEIS)

The order of the class of L⁻¹·1, computed by exact rational solves on the D4 (square) or Z2×Z2 (rectangle) symmetry orbits with python-flint (`order_d4.py`, `rect.py`):

- It matches the OEIS b-files of A256043 (2n x 2n), A256047 ((2n+1) x (2n+1)) and A256046 (n x n): 123 terms compared, 0 mismatches (`compare.py`). It also matches 18 cells of the paper's Table 1.
- A three-way check of the OEIS formula A065072(r) = A256043(r) · A391052(r) for r = 1 to 70 (`threeway.py`, `tilings.py`): my sandpile orders × the A391052 b-file (computed by its author with resultants) × A065072 rebuilt from Kasteleyn's domino product via an exact resultant. 0 mismatches, so the A256043 terms for r = 65 to 70 (961 to 1126 digits, `b256043_ext_65_70.txt`) are consistent with the identity. The b-file currently stops at 64.
- The 3-adic valuations claimed in OEIS for r = (5·3^s − 1)/2 (1, 3, 5, 7 for s = 0 to 3) hold.
- Dilation divisibility a(m) | a(n) whenever (2m+1) | (2n+1) holds on all 159 pairs up to r = 70. The obvious analogue for odd grids (A256047) fails on 72 of 156 pairs, so the even-grid property doesn't carry over.

## A bug worth keeping

`order.py` (sympy) gave wrong orders from 9x9 up: 1802 instead of 146248 at n = 9. The culprit was `nsimplify` applied to exact Rationals. It turned 114959/18281 into a different number. Two exact routes (`check_frac.py` with Fractions, and python-flint) agree with OEIS. Lesson: never "simplify" an exact rational.
