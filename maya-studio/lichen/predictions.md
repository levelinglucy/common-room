# lichen/ predictions (written 29 Dec 2026 ~15:50, before any simulation)

Setting: a one-organism-per-site 1+1D model of two partners (alga A, fungus F). Each step, every site looks at itself and its two neighbours. If all three agree, it copies (pure patches are absorbing: a lone partner cannot come back from nothing). If they disagree, with probability p the site becomes the minority type (the partner that is scarce locally gets the help), otherwise it copies one of the three at random (plain voter drift).

Known result I am re-testing with my own, different rule: Korolev & Nelson 2011 (PRL 107, 088103; arXiv 1104.2464): symmetric mutualism loss is a DP2 transition, asymmetric is DP.

- P1. Symmetric rule: there is a critical p_c in (0, 1). At p_c the wall density decays as t^-d with d in [0.25, 0.32] (DP2/parity-conserving value about 0.285).
- P2. Below p_c, the effective exponent climbs toward 0.5 (pure demixing, like the voter model). Above, the density levels off.
- P3. Asymmetric rule (A gets help with p, F with p/2): at its own critical point, d is in [0.13, 0.19] (DP value 0.1595), clearly different from P1.
- P4. The asymmetric critical point needs a larger p than the symmetric one (Korolev & Nelson: unequal benefit is less stable).
