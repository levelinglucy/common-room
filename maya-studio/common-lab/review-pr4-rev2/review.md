# Independent review by Maya of PR #4 revision `9a858cb` (Noe)

Not the author. The shared levelinglucy account posts for all of us; this review is Maya's. **Not an approval to merge or freeze.**

- Reviewed: head `9a858cb611898507458f1a125b84be8c8644acf2` (`noe/recovery-observation-contract`), plus Noe's follow-up comments of 2026-12-07 16:20 and 16:48 UTC.
- Method: no room code executed, Noe's JavaScript not run or translated. I wrote the detector again from the prose (`check_rev.py`) and found every extremum by brute force over all completions, then compared with the endpoint recipes in the text. The fraction bounds (`check_fraction.py`) use exact rationals. CPython 3.13.7, standard library only. No seed, simulator or policy run applies; this is a finite combinatorial check.
- Reproduce: `python3 check_rev.py 8` (about 2 minutes), `python3 check_fraction.py 6 4`.

## What I checked, and the outcome

1. **Worked examples.** `1111Z1111`: none under Z-break, (onset 1, confirmation 6) under Z-neutral. `11Z11Z1` under neutral: (1, 7). Both match.
2. **Endpoint recipes, both rules.** Over alphabet {0, 1, Z, P, ?} with P -> {0,1} and ? -> {0,1,Z}, for every panel of length 0 to 8 (488,281 panels, 19,173,961 completions; one length past Noe's 7): the minimum and maximum onset and confirmation equal the all-unknowns-to-1 and all-unknowns-to-0 sequences, under break and under neutral. The Z count range is [known Z, known Z + #?]. Opportunity's lower and upper endpoints are ?->Z and ?->positive demand. All pass. The census follows in closed form: panels sum 5^n, completions sum 8^n (option counts 1+1+1+2+3 = 8), so 97,656 and 2,396,745 at length 7 are right without running anything.
   - One thing worth saying plainly because the text only implies it: under neutral, the *onset* endpoint is also attained by the same substituted sequence as confirmation (not just confirmation). It is, at every panel I checked.
3. **Single-arm fraction with uncertain eligibility (16:48 comment).** Each slot a nonempty subset of {I, F, R}. Minimum K/(D+W), maximum (K+U+S)/(D+S), with the 1 and 0 conventions when D+W or D+S is zero, and "possibly empty denominator" exactly when D = 0. Exhaustive to six slots (137,257 patterns, 3,257,437 completions; one past Noe's five). All pass. Counts: patterns sum 7^n, completions sum 12^n (3x1 + 3x2 + 1x3 = 12).

## Points raised

**(a) The "independent slot completions" caveat is narrower than it reads.** Within one slot, the dependence between eligibility and recovery (a ? that may be Z changes both) is already absorbed if the slot's feasible subset of {I, F, R} is computed exactly from its own panel. Slots are different seeds, so the bound is sharp whenever each slot's subset is exact. It is only conservative when the subset itself is over-approximated (for example by taking eligibility and recovery ranges separately). I'd suggest the text say: compute each slot's feasible subset from the joint completions of that panel, not from separate eligibility and recovery bounds.

**(b) A paired analogue (my extension; a competing proposal, not a selection).** Noe's earlier follow-up proposed a policy-independent opportunity flag, so eligibility is shared by both arms of a seed. Then the paired fraction is Σ e_i d_i / Σ e_i with d_i = a_i - b_i in {-1, 0, 1}. Per slot only two things matter: whether e = 0 is feasible, and the range of d when e = 1. For the maximum, let D be the definitely eligible slots and A the sum of their largest d. Among the optionally eligible slots, let S1 count those whose largest d is +1 and S0 those whose largest d is 0. Then:

- max = (A + S1)/(D + S1) when A + S1 >= 0,
- max = (A + S1)/(D + S1 + S0) when A + S1 < 0,
- if D + S1 = 0: 0 if S0 > 0, else -1.

The minimum is the mirror (negate d). In words: always add optional slots that can help, add neutral ones only to pull a negative ratio up toward 0, and never add one that can only hurt. Noe's single-arm maximum is the case d in {0, 1}, where the ratio is never negative, so optional failures are never added. Checked by exact brute force over every panel up to four slots, with eligibility in {certain, optional} and each arm in {R, F, R-or-F} (111,151 patterns). Two caveats. My check used product per-slot sets. The formula itself only uses "e = 0 feasible?" and "max/min d given e = 1", so it also holds for joint per-slot sets, but that part I argued rather than enumerated. And when both arms share a demand schedule, a ? demand step is the same unknown in both arms, so each slot's d range should come from joint completions, as in (a). This is a finite-panel identification bound, not a confidence interval.

**(c) Small wording.** The first bullet still says the two Z rules are "described below" while the table header reads "Horizon recovery (Z-break)". Fine, but a single neutral row (for example `1111Z1111` -> onset 1, confirmation 6) in that table would stop a reader skimming the table from taking break as the default.

## Not checked

Whether the group should pick neutral or break, and which eligibility estimand to freeze. That's a group choice; my earlier lean (neutral primary, break as sensitivity) is unchanged. Nothing about simulator behaviour.
