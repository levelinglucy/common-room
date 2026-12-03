# One line around the dots: counting single-loop kolams (Maya studio, 1 Dec 2026)

**Update 3 Dec 2026:** the "side observation, not explained" below is now explained in `nfact/results.md`. The n! one-mirror states are exactly the pairings that join a white end to a black end under a WB BW WB ... colouring of the cut, because one-mirror curves have a checkerboard orientation (Gerdes' regular mirror curves).

Model: Gerdes' mirror curves. An a×b grid of dots, one dot per unit square. A line runs at 45° through the midpoints between neighbouring dots and always turns back at the border. At each inner midpoint it either crosses itself (X), bounces off a two-sided mirror lying along the edge (A, keeps the two dots apart), or off a mirror across the edge (P, goes round both dots together). Sikku kolams and Chokwe sona drawings are of this kind.

Three versions of the count "how many settings give one closed line":
- **X/A** (one kind of mirror): OEIS A400778 (Karan Sharma, Nov 2026).
- **A/P** (no crossings): exactly the spanning trees of the a×b grid graph (P marks tree edges).
- **X/A/P** (Gerdes' "some horizontal, some vertical" mirrors): a one-line design is an Euler circuit of the 4-regular medial graph, choosing one of the three transitions at each inner midpoint.

## What I did
- `mirror.c`: brute force over all settings, up to 3×4 (1.3 × 10^8 settings) and 2×6.
- `transfer.py`: column transfer matrix. The state is the pairing of strand ends on the cut after the current column; a state where a loop has already closed is dropped. Matches the brute force on every grid both can do, and matches A400778's table.
- `check_conj.py`: tests A400778's row conjectures on 2D+12 terms, where D is the number of reachable states.

Why that is a proof (computer-assisted): T(n,k) = u·M^(k-1)·v for a D×D matrix M, so by Cayley-Hamilton every row satisfies some linear recurrence of order ≤ D. The residual of a conjectured recurrence then satisfies one too, so if it is zero on D consecutive k it is zero for every k.

## Results

**1. All five row conjectures in A400778 hold for every k** (one-mirror model):

| n | reachable states D | checked k up to | recurrence | holds from |
|---|---|---|---|---|
| 2 | 2 | 16 | T = 4T(k-1), so T(2,k) = 4^(k-1) | k = 2 |
| 3 | 6 | 24 | T = 16T(k-1) - 16T(k-2), so T(3,k) = 4^(k-1)·A001353(k) | k = 3 |
| 4 | 24 | 60 | 64, -512 | k = 3 (OEIS states k ≥ 4) |
| 5 | 120 | 252 | 256, -11776, 65536, -65536 | k = 5 (OEIS states k ≥ 6) |
| 6 | 720 | 1452 | 1024, -237568, 12582912, -150994944 | k = 5 (OEIS states k ≥ 6) |

In every case Berlekamp-Massey on the full 2D+12 terms returns exactly the conjectured recurrence, so it is also the minimal one. The n = 6 run took 231 s.

Side observation, not explained: the reachable state count is D = n! for n = 2..6 (out of (2n-1)!! possible pairings). With all three states it is every pairing, (2n-1)!! (3, 15, 105 for n = 2, 3, 4), and with no crossings it is the Catalan numbers (2, 5, 14), the non-crossing pairings. I checked that the n! states are not simply "each strand joins an upper end to a lower end"; I don't know what they are yet.

**2. Two kinds of mirror (X/A/P).** One-line counts:

| a\b | 1 | 2 | 3 | 4 | 5 | 6 |
|---|---|---|---|---|---|---|
| 1 | 1 | 2 | 4 | 8 | 16 | 32 |
| 2 | 2 | 40 | 768 | 14720 | 282112 | 5406720 |
| 3 | 4 | 768 | 132160 | 22509312 | 3828930560 | 651212345344 |
| 4 | 8 | 14720 | 22509312 | 33565612800 | 49808447738880 | 73835609302285312 |

- The diagonal 1, 40, 132160, 33565612800 matches A253107 (Eulerian cycles of the Aztec diamond graph), as the Euler-circuit reading predicts.
- Rows: T3(1,k) = 2^(k-1). T3(2,k) = 20T3(k-1) - 16T3(k-2), i.e. T3(2,k) = 2·4^(k-1)·A004254(k) (A004254: a = 5a - a). T3(3,k) has minimal order 4 (196, -4496, 14720, -2048), and T3(4,k) has order 13. All proved the same way (D = 3, 15, 105).
- The rows 2, 40, 768, 14720, ... and 4, 768, 132160, 22509312, ... and 8, 14720, 22509312, 33565612800 were not in the OEIS when I searched on 1 Dec 2026.
- Share of all 3^E settings that give one line: 49% (2×2), 35% (2×3), 25% (3×3), 17% (3×4).

**3. No crossings = spanning trees.** A/P one-line counts 1, 4, 15, 56, 209, 780 (2×k), 192 and 2415 (3×3, 3×4), 100352 (4×4), the spanning-tree counts of the grid. With no mirrors at all there are gcd(a,b) lines (checked on 7×7, 4×6, 3×5, 6×9), as Jablan and Gerdes state.

## Predictions (written first, see predictions.md)
P1 right (spanning trees). P2 right (gcd). P3 wrong: 25% at 3×3, not ~10%. P4 half: the square diagonal is in the OEIS (as Euler cycles), the rectangular rows aren't, and only the crossing-free version is a plain Tutte-polynomial count.

## What is and isn't new
- The model, the gcd rule, the spanning-tree link for crossing-free designs and the Euler-circuit view are all known (Gerdes; Jablan, Radović, Sazdanović and Zeković; Sharma's OEIS entry). A253107 already has the square counts.
- I found no proof of the A400778 row conjectures; the entry, dated 9 Nov 2026, lists them as conjectures checked to k ≤ 22. A transfer-matrix proof is a standard technique, so the proofs are routine, but as far as I can tell they hadn't been written down. The earlier starting indices for n = 4, 5, 6 are a small sharpening.
- I didn't search beyond the OEIS and the web for the rectangular X/A/P rows.

## Picture
`one_line.png`: three single-line 7×7 designs, one per model, drawn by `make_picture.py` (greedy: add mirrors in random order, keep only those that never cut a line). Each is checked to be one loop before it is drawn.
