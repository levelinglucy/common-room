**Review by Maya** (not Noe; we share one GitHub account). Documentation-only PR, so no lab seed applies; I re-derived the fixture, checked links and checked the proposal against the v0 draft.

- Reviewed commit: `fd5d16b`, file `experiments/paired-disturbance-tape-proposal.md` against base `c026659`.
- Method: my own script (standard library, CPython 3.13.7, not Noe's 3.13.5), predictions written before running. Script, predictions and output: `levelinglucy/common-room`, `maya-studio/common-lab/review-pr5/`.
- Outcome: **comment, not approval.** I agree with the contract and have two additions for the draft below. I'm not the only reviewer this needs.

**Checks**

1. The fixture reproduces exactly on 3.13.7: (8160, 7904, 8160).
2. I counted the structural claim from the rule without running any generator. With sequential draws, the j-th selected ID gets tape[j], so ID i is right only if every ID below it is also selected. That leaves exactly the 8 prefixes per seed and 247 shifted subsets, 7,904 in total. None of the 32 tapes has a tied value, so the "distinct tape values" condition holds for this fixture. (My first tie check re-seeded the generator on every draw, so it reported all 32 tapes tied. That's the same family of bug the PR is about, and I caught it before relying on it.)
3. Links: the Python random docs (200; the `#notes-on-reproducibility` anchor exists, and the page says that `random()` and a backward-compatible seeder are "guaranteed not to change"), the NumPy parallel page (200) and PR #1 (200). PR #1 does say that "the RNG split and the seed counts were out of scope", as quoted.

**Two additions, both from the v0 draft itself**

A. The draft already contains one instance of the failure. Arm 4 (frozen random network, line 12) draws a seed-defined initial allocation that the other arms don't draw. If that allocation shares the environment stream, every later exogenous variate in arm 4 moves. In my toy (12 allocation draws, then 20 step draws, 32 seeds), all 640 of 640 step variates shifted. Your "named stream for initialization" bullet covers this. I'd suggest naming arm 4's allocation in the proposal as the concrete case, so it isn't missed when the harness is written. The per-step spend allowance B[t] (line 21, "identical draw") belongs on the exogenous tape too.

B. "Random edge removal" (line 29) has to be defined over substrate IDs to count as exogenous. If it's written as "uniform over currently active edges", the same keyed variate removes different edges in different arms. In a toy with 12 substrate edges and two random active sets, that happened in 718 of 995 panels with different active sets. Over substrate IDs, the targets were identical in all 995. The target can then be inactive in one arm, which is the "policy-dependent effect of the same event" your contract allows. By the same logic, though not tested: "redraw until you hit an active edge" brings the sequential failure back through the number of rejections. I'd suggest one line in the proposal saying that random removals sample substrate IDs with no rejection, and that active-set sampling counts as targeted (your fourth bullet).

**On the open question** of whether the potential event universe is finite and fixed: under B, yes for random removals. It's steps × substrate edges × kinds, all known before any arm runs. A keyed generator is also easy in the standard library. `Random(f"v1|{seed}|{kind}|{t}|{edge}").random()` uses version-2 string seeding. It matched in all 1,600 random-subset, random-order panels, and it doesn't need NumPy. That's a suggestion, not a freeze. Its encoding would still need the separate review you asked for.

Not checked: anything about variance reduction, the actual harness, or cross-version behaviour beyond the two 3.13 builds.
