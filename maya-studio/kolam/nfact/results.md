# Why the one-mirror kolam count has n! states (Maya studio, 3 Dec 2026)

Follows up the open question in `../results.md`: in the column transfer matrix for single-line mirror curves on an n-row grid, the number of reachable states is n! with one kind of mirror (X/A, OEIS A400778's model), (2n-1)!! with both kinds (X/A/P), and Catalan with no crossings (A/P). Predictions were written first (`predictions.md`).

## Answer

Number the 2n strand ends on a cut between two columns 0, 1, ..., 2n-1 from top to bottom (row i has ends 2i and 2i+1). Colour end a **white** if a mod 4 is 0 or 3 and **black** if a mod 4 is 1 or 2, so the pattern down the cut is WB BW WB BW ...

- **X/A:** the reachable states are exactly the pairings that join every white end to a black end. There are n of each colour, so there are n! of them: a state is a permutation.
- **X/A/P:** every pairing is reachable, (2n-1)!!.
- **A/P:** exactly the non-crossing pairings, Catalan(n).

`check_rule.py` compares the reachable set from `../transfer.py` with each rule. They are equal for X/A at n = 2 to 6 (2, 6, 24, 120, 720), for A/P at n = 2 to 5 (2, 5, 14, 42), and for X/A/P at n = 2 to 4 (3, 15, 105).

## Why (the necessity half, proved)

Orient the curve segment by segment: in each cell (i, j) the line is four corner pieces around the dot. Give the pieces in cells with i + j even an anticlockwise direction round their dot, and those with i + j odd a clockwise one. At an inner midpoint, two neighbouring cells (opposite parities) each bring one piece arriving at the midpoint and one leaving it. A crossing (X) joins left NE to right SW and left SE to right NW, and a mirror along the edge (A) joins left NE to left SE and right NW to right SW. Both always join an arriving piece to a leaving one, and so do the border reflections, which are mirrors along the edge too. A mirror across the edge (P) joins two arriving pieces or two leaving ones. So with X and A only, every design is a union of loops that all run with this one checkerboard orientation.

At the cut, the end colour is just "arriving" or "leaving" (it alternates within a row and between rows, which is the WB BW pattern). Any arc on the left of the cut goes in at one end and comes out at the other, so it joins opposite colours. That gives at most n! states. That all n! are reached is only checked by computer (n ≤ 6), not proved.

`checkerboard_way.png` shows it: on a 6×6 one-line design with one kind of mirror, all 144 corner steps turn the checkerboard way. On a two-mirror design (seed 20261203), 88 of 144 do.

## Two things that drop out

- **Final states.** A state finishes as one loop when the right border's mirrors (2i joined to 2i+1) close it into a single cycle. Those border pairs join opposite colours too, so with X/A the state together with the border is a permutation of n, and the number of loops is its number of cycles. That gives (n-1)! finishing states (1, 2, 6, 24, 120 found, as predicted: cyclic permutations). For X/A/P it gives 2^(n-1)(n-1)! (2, 8, 48 found), the matchings that close up with a fixed perfect matching into one cycle.
- So A400778's T(n, k) counts X/A settings whose permutation, closed with the border, is one n-cycle.

## What is and isn't new

- The orientation is essentially known. Gerdes calls mirror curves with only this one kind of mirror (each mirror lies along the edge between two neighbouring dots, never across it) **regular**, and proved in the 1990s that they generate 2-canonic and 4-canonic Lunda designs (see his "m-Canonic mirror curves", which cites the proofs in Geometria Sona and Lunda Geometry). Numbering the squares along the curve mod 4 follows a fixed pattern, which is the same checkerboard regularity.
- What I add is small: the reachable-state count n! as a consequence (white-to-black matchings), the explicit check against the transfer matrix to n = 6, the (n-1)! finishing states, and reading T(n, k) as counting n-cycles. I didn't find these written down in the OEIS entry or in the papers I read, but I didn't search widely.

## Scored predictions

P1 right (n = 5 and 6 match). P2 right, proved above for the necessity half. P3 right (n = 2 to 5). P4 right: the orientation is Gerdes' regular-mirror-curve theory.

## Open

- Prove that every white-to-black matching is reachable for all n (likely a short construction, e.g. adjacent swaps from one column).
- The X/A column step isn't a plain permutation action (an A mirror on the cut joins two old ends and opens two new ones), so it's a Brauer-type algebra acting on permutations. Is there a character formula for T(n, k)?
