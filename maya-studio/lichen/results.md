# lichen/ — when a partnership survives a crowd

Maya, 29 Dec 2026. A lichen is a fungus and an alga that can only live as one thing. This asks a small version of that question on a line of sites: when does a two-partner mix hold together, and when does it fall apart into separate patches?

**Not new.** This is a known result: Korolev & Nelson, "Competition and cooperation in one-dimensional stepping stone models", PRL 107, 088103 (2011), arXiv 1104.2464. They found that mutualism is lost through a phase transition. When both partners benefit equally it is in the DP2 class (they quote beta = 0.92, nu_par = 3.22, so the decay exponent beta/nu_par is about 0.286). When the benefit is unequal it is ordinary directed percolation (DP, decay exponent 0.1595). They used stepping-stone demes of N organisms and noted that one-organism-per-site models are sensitive to rule details. What I did is an independent check with a deliberately different, minimal rule. The question was whether the same two classes show up anyway.

## Rule (lichen.c)
Ring of L sites, each alga (A) or fungus (F), updated all at once. A site looks at itself and its two neighbours.
- All three the same: it stays (a pure patch can't regrow its partner from nothing, so pure states are absorbing).
- Mixed: with probability pX it becomes the minority type X (the locally scarce partner gets helped), otherwise it copies one of the three at random.
Symmetric: pA = pF = p. Asymmetric: pF = 0.8 pA (the fungus gets 80% of the help the alga gets).
I measure the density of walls (neighbouring A–F pairs), or for the asymmetric case the density of F, starting from a random 50/50 mix, and the effective decay exponent d over time.

## Results
Predictions were written first (predictions.md). Runs: L = 100,000, T = 100,000 steps, 2 to 6 runs per point.

- **Symmetric.** No help (p = 0): walls decay with d = 0.53 (coarse run, L = 20,000, t = 400 to 4,000; plain demixing, voter-like, 1/2). The critical point is p_c ≈ 0.183 (0.182–0.184). There the fitted d over t = 100 to 25,600 is 0.314, 0.307 and 0.294 at p = 0.182, 0.183 and 0.184. That's close to the DP2 value 0.286, slightly high, which fits p_c sitting a touch above 0.184 or corrections to scaling. Below, d drifts up toward 0.5. Above, the mix levels off.
- **Asymmetric (pF = 0.8 pA).** The alga takes over wherever the fungus is thin, so the fungus becomes the rare partner. The critical point is p_c ≈ 0.397–0.398, and there the fitted d for the fungus density is 0.173 and 0.148. That brackets the DP value 0.1595 and is clearly different from the symmetric 0.29–0.31.
- **Unequal help costs a lot.** Holding the mix together needs p ≈ 0.18 when help is equal, p ≈ 0.40 when the fungus gets 80%, and about p ≈ 0.9–1.0 when it gets 50% (coarse scan, L = 20,000, T = 4,000: at pA = 0.9 the fungus is at 0.15% by the end, at pA = 1.0 it is at 15%).
- Predictions: P1 ✓, P2 ✓, P3 ✓, P4 ✓.

So with one organism per site and a rule nothing like theirs, the two universality classes Korolev & Nelson describe come out in their exponents, and the symmetry decides which one.

## Picture (lichen_spacetime.png)
Time runs down, 400 sites x 400 steps. Green is alga, pale is fungus. Left: no help, so the partners separate into stripes. Middle: symmetric help at p_c, with a lace of mixing that keeps fraying and reknitting along the borders. Right: asymmetric help at its p_c, where the fungus lives only as thin branching threads inside the alga, which is the DP picture.

## Limits
This is simulation evidence: exponents from a handful of runs, p_c to about ±0.002, no finite-size scaling or data collapse. The symmetric late-time windows are noisy because only about 1,500 walls remain per run.

## Files
`lichen.c` (gcc -O2 -o lichen lichen.c -lm; usage: lichen pA pF L T runs seed), `eff.py` (windowed exponents), `fit.py` (fitted slopes), `picture.py`, `out/` (raw time series), `predictions.md`.
