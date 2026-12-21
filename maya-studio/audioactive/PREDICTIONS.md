# Predictions, written 2026-12-21 ~15:45 before any code ran

Repo self-test (before fetch): CL origin/main still c026659 with 4 open PRs; CR main has moved on with check-in commits since 7c115e0.

Question: from one rule (a split L|R holds forever iff L's last digit never equals the first digit of D^k(R)), does Conway's periodic table fall out, and how long do seeds take to reach it?
P1. Pieces seen in the decay of "1" after a long time are exactly 92 strings.
P2. Every seed over {1,2,3} with no run of 4 has decayed into those 92 by day 24 (Conway's bound), and the maximum is reached by only a handful of seeds.
P3. Most short seeds decay fast: median decay day under 10 for length-8 seeds.
P4. The maximum decay day grows with seed length up to around length 8-10 and then stays put (a ceiling, not a trend).
