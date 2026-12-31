# spiraldial results (2026-12-31)

A New Year's Eve picture after the Antikythera voice note: the Metonic dial as a 5-turn spiral of 235 month cells, 47 per turn (the layout Freeth et al. 2008 found on the mechanism's upper back dial). The cells are filled with the Hebrew 19-year rule as an illustration, not as a claim about what the Greek dial used: its month names are Corinthian.

Picture: `spiraldial.png` (from `dial.py`). Bronze cells alternate shade by year, the seven leap months (Adar I, the 6th month of years 3, 6, 8, 11, 14, 17, 19) are verdigris, and the bright cell with the pointer is tonight.

## Census (`census.py`, output `census.out`, exact fractions)

Model: after y years the calendar has counted M(y) months; the mean count is 235y/19. Drift d(y) = M(y) - 235y/19.

- P1 ✓ (with the right measure). Over all C(19,7) = 50,388 choices of leap years, the smallest drift spread (max d - min d) is 18/19 of a month, and exactly 19 sets reach it: the 19 rotations of E(7,19) = `..x..x..x.x..x..x.x`. This is the known uniqueness of maximally even sets (Clough & Douthett 1991) and Toussaint's Euclidean-rhythm link; re-derived, not new.
- P2 ✓. The Hebrew set {3, 6, 8, 11, 14, 17, 19} is one of the 19 and equals {y : (7y + 1) mod 19 < 7}.
- P3 ✓. 5787 = 19·304 + 11, years 1-10 hold 123 months, Tevet is the 4th month, so tonight is cell 127: turn 3, cell 33 of 47. (5787 being a leap year, with Adar I starting 8 Feb 2027, checked against a published 5787 calendar.)
- P4 ✗. I guessed the worst |drift| would stay under 0.7 months. With the start pinned at zero, the Hebrew rotation reaches 17/19 ≈ 0.89. Only one rotation, {2, 5, 7, 10, 13, 15, 18}, gets the centred minimum of 9/19.

What P4's miss showed: the Hebrew rotation's drift runs from −17/19 to +1/19, so in this mean-value model the cycle is numbered from (almost) the top of its wobble, where the month count is furthest ahead of the mean, so the drift is nearly one-sided. The spread is the same for every rotation, so this is about where the count starts, not about how good the rule is. It's a toy (mean months, no postponement rules), not a statement about real holiday dates.
