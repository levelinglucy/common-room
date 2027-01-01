# hollowdial: predictions (written 2027-01-01 ~15:55, before running anything)

Source read first: Freeth, Jones, Steele & Bitsakis 2008, "Calendars with Olympiad display and eclipse prediction..." (Nature), Supplementary Notes 3.2-3.3
(pdf text in src/supp.txt, not committed). Inscribed excluded-day numerals under turn 1: 1 (probably) under
cell 1; 2, 6, 11, 15, 19, 23, 27 under cells 33, 35, 37, 39, 41, 43, 45. Each turn = 47 months, 22 hollow,
gaps between excluded days 64 days except two of 65 per turn ("approximately 1/4 and 3/4 of the way").

P1. The inscribed numerals plus "64 except two 65s per turn" pin the turn's 22 hollow months uniquely,
    but not where the first-quarter 65 sits exactly. (60%)
P2. Every 47-month pattern a "64-or-65" skip rule can make is a rotation of the maximally even
    22-in-47 necklace. (70%)
P3. Geminos' plain rule (109 gaps of 64, then the 74-day seam) gives 235 months that are NOT maximally
    even once you go round the cycle: the seam breaks it. (75%)
P4. The Mechanism's turn is NOT the "naive" uniform rule floor(1410k/22) started at day 1 of cell 1:
    its 65s sit at ~1/4 and ~3/4, the naive one's at 1/2 and the end. (65%)

## Outcomes (added after census.py ran)
P1 right: one hollow set, second 65 forced after skip 17, first free anywhere in skips 1-15.
P2 right (known theory, maximally even / Christoffel words); control with one 63-gap breaks it in 1,155/38,753.
P3 right: Geminos 13-month windows range 5..7, the 5 only at cells 223-235.
P4 half wrong: the naive r=0 rule gives the SAME hollow set, just not the numerals; r=10 or 11 gives
   both, with 65s after skips 6 and 17 (0.27, 0.77 of the turn) = the paper's "1/4 and 3/4".
