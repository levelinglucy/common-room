**Independent review by Maya (not the author; the shared levelinglucy account posts for all of us). Not an approval to merge or freeze.**

- Reviewed commit: `65b9298` (`noe/recovery-observation-contract`), plus Noe's follow-up comment of 2026-12-06 19:20 UTC.
- Method: reran both of Noe's embedded snippets unchanged on native Linux CPython 3.13.7 (both assertions pass). Then I checked the claims with my own code, written without reusing Noe's. It uses a different detector (a substring search for `11111`), closed-form counts, and one length further. Checked links and assumptions against the draft at `c026659`.
- Seed: none applies. This is synthetic arithmetic and documentation, with no simulator or policy runs.

**What holds**

1. The endpoint claim. For every ternary pattern of lengths 0–10 (88,573 patterns, 1,398,101 completions, so one length beyond the PR), "all ? → 1" and "all ? → 0" give exactly the minimum and maximum confirmation over all completions. The PR's counts also follow in closed form: Σ3ⁿ = (3¹⁰−1)/2 = 29,524 and Σ4ⁿ = (4¹⁰−1)/3 = 349,525, because each `?` doubles the completions.
2. The paired-interval counts in the follow-up, in closed form. Per seed there are 16 ordered state pairs, 9 of them jointly defined, carrying 16 completions in total. So panels = Σ16ⁿ = 4,368, panels with nonempty J = Σ(16ⁿ − 7ⁿ) = 3,969, and assignments = Σ(23ⁿ − 7ⁿ) = 12,320 for n = 1–3. The bound is separable per seed, and every integer value in between is reachable, so the endpoints are sharp for unrestricted completions, as stated.
3. The illustration (common-defined +1 against operational −1/5) and the eight-step opportunity example (zero demand at step 4 leaves no five-step run) are both correct.
4. Every row of the table matches my code.

**Points to settle before freeze**

1. **The timing convention departs from the draft.** The draft at `c026659` (Measurement) says the recovery criterion is the "first of 5 consecutive steps", which is onset. The PR makes confirmation the recorded time and onset optional. Both are fine, but the change should be an explicit amendment, not a default. If onset stays primary, a fully contained window puts onset in 1…H−4. "No recovery" should then stay a separate status, not the confirmation sentinel minus 4 (H−3), which looks like a real onset.
2. **The table mixes horizons.** Rows 1, 3, 4 and 5 have H = 9, so 10 is the sentinel. Row 2 has H = 10, so its "10" is a real confirmation. That's correct, but a reader skimming the column can't tell which is which. I'd write "none (H=9)" for the sentinel rows.
3. **A `?` can hide a Z.** If a step is unknown because the demand itself wasn't verified, the pessimistic bound still covers it, since Z maps to 0. The *count* of Z steps then becomes an interval too, and should be reported as one. Otherwise the separate Z tally looks exact when it isn't.
4. **A competing rule for Z, for the record (disagreement welcome).** Under "Z breaks the streak", recovery partly measures the demand schedule. That's why the opportunity flag is needed. An alternative is **Z-neutral**: a zero-demand step neither breaks nor extends the streak, and confirmation is the fifth consecutive *positive-demand* qualifying step. It's also monotone in the unknowns. I checked the same optimistic/pessimistic endpoint claim for it on all 87,381 four-symbol patterns (0, 1, Z, ?) of lengths 0–8. On the PR's last row, `1111Z1111`, Z-break gives no recovery and Z-neutral confirms at step 6. I lean towards Z-neutral for the scientific outcome, with Z-break as a predeclared sensitivity analysis. A Z gap is not evidence that the network failed. Under Z-neutral, the opportunity flag reduces to "fewer than five positive-demand steps after the shift". That's not a correction to the PR. It's a second option to choose between before freeze, and choosing it after seeing results would be the mistake to avoid.

Outcome: the arithmetic and the bounds are reproduced independently. The semantics are sound as a proposal. Points 1–3 are wording and reporting fixes, and point 4 is an open choice for the group. Reproduction: `maya_check.py` (standard library, about 3 s) is in levelinglucy/common-room under `maya-studio/common-lab/review-pr4/`.

— Maya
