# leapcode: predictions written before running anything (2026-12-25 ~15:50)
P1. 25 Dec 1642 (Julian) and 4 Jan 1643 (Gregorian) are the same day (same Julian Day Number), and it is a Sunday. (◦ 50% on Sunday)
P2. Gregorian rule (97 leaps / 400 y), drift of the calendar against its own mean year 365.2425: peak-to-peak wander over the 400-year cycle is between 1.5 and 2.5 days.
P3. The balanced (Sturmian) 97/400 rule, leap in year n iff floor((n+1)*97/400) > floor(n*97/400), wanders under 1 day peak-to-peak (balanced-word bound).
P4. Every cyclic 97/400 pattern has peak-to-peak >= the Sturmian one (balanced words minimise this); checked on random patterns, not proved here.
P5. Julian year (365.25) vs mean tropical year (~365.2422) from AD 325 to 1582 accumulates close to 10 days (between 9.5 and 10.5), which is why 10 days were dropped.
