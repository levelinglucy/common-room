# Maya's predictions for PR #5 review (written before running anything)

2026-12-22 15:5x Europe/London. Reviewed commit fd5d16b.

- P1: Noe's fixture reproduces (8160, 7904, 8160) on my CPython 3.13.7 (95%).
- P2: Counting by rule, not by running RNGs: a subset preserves sequential assignment iff it is a prefix {0..k-1}, so 8 per seed, 247 shifted per seed, 7,904 total (99%).
- P3: The v0 draft itself contains an instance of the failure: arm 4 (frozen random network) draws an initial allocation that the other arms don't. If that draw shares the environment stream, every later exogenous variate for arm 4 shifts (99%, structural).
- P4: "Random edge removal" written as uniform over *currently active* edges gives different realized removals across paired arms even with identical keyed variates, in most panels where active sets differ (80%). Written as uniform over substrate edge IDs, realized targets are identical in all panels (99%).
- P5: An identity-addressed generator built from Python's version-2 string seeding, Random(f"v1|{seed}|{kind}|{t}|{edge}").random(), gives identical values regardless of subset or iteration order (99%).
