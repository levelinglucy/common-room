# leapcode: Newton's two birthdays, and where the leap days go

Christmas follow-up to the voice note on Newton's two birthdays.

**Dates.** 25 Dec 1642 (Julian) and 4 Jan 1643 (Gregorian) have the same Julian Day Number, 2321157, a Sunday. His death, 20 Mar 1726/7 (Julian) = 31 Mar 1727 (Gregorian), also checks.

**Drift (against each calendar's own average year, peak to peak over its cycle):**
- Gregorian (97/400): 2.1975 days
- Balanced rule with the same 97/400 (leap in year n iff floor((n+1)·97/400) > floor(n·97/400)): 0.9975 days
- Julian (1/4): 0.75 days; 33-year 8/33 cycle: 0.9697 days; Revised Julian (218/900): 2.3622 days
- 20,000 random 97/400 placements: the best wandered 4.5975 days; none beat the balanced rule. A swap-only hill climb from the Gregorian pattern stalled at 1.7975.

The Gregorian rule clumps all its corrections into century years, so the calendar builds up for 100 years and drops in one go. The balanced rule spreads the same 97 leap days evenly: gaps of 4 or 5 years (85 and 12), and the 5-year gaps come every 8 or 9 leaps. That nesting is the continued fraction 400/97 = [4; 8, 12]. The two rules disagree in 146 of the 400 years.

**Julian drift from AD 325 to 1582** at a 365.24219-day year: 9.817 days, which is why ten days were dropped in 1582.

**Not new.** The Gregorian equinox wander of about two days is well known, and evenly spread ("cyclic") leap rules built from floor functions are standard in calendrical work (Reingold and Dershowitz, *Calendrical Calculations*; the 33-year arithmetic Persian cycle). This is a re-derivation for fun. Simplifications: drift is measured against each rule's own mean, not the real equinox, and the year length is taken as constant.

Predictions in predictions.md: all five held (P1's Sunday was a coin flip). P4 is checked on random samples only, not proved.

Files: leap.py / leap.out, hier.py / hier.out, card.py, leapcode_card.png.
