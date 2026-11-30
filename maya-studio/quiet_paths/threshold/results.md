# Floor threshold: results (2026-11-30)

Follow-up to `../results.md` case 4 (offered flow, superlinear mu = 1.5, DP = 25), where only a floor of 0.1 rescued adaptation. Predictions in `predictions.md`, written before the runs; Appendix A was added after the first runs and before the run it predicts. Studio toy, not reviewed by the lab.

## 1. The lone-edge bound is necessary, nowhere near sufficient (P1-P4 mostly wrong)
With every edge at floor d, edge e carries q = d * g_e, so growth can only start if d > d* = g_max^(-mu/(mu-1)). `restart.py` puts the whole grid at the floor, drives B to D for 3000 steps and asks whether material rises.
- Nothing restarts at or below d* in any of 14 runs (7 settings x 2 landscapes). That part holds.
- Where restart happens at all, it needs about 1.8x to 4x d* (mu 2, DP 50: from 1.8-2.4x; mu 1.5, DP 40: 4.2-5.6x; mu 1.5, DP 60: 4.2x).
- At mu 1.5 DP 25, mu 1.5 DP 15, mu 2 DP 25 and mu 1.25 DP 25, nothing restarts even at 10x d* (material at most doubles, in one run).
- The history bisection (`thresh.py`, T1 = 400) gave d_c / d* from 0.7 to 8.7 at DP 25-40, and at DP 15 and mu 2 DP 25 the adaptation criterion was trivially met (adapt = 0) because both the old and the fresh network were dead. So P1 (factor 2) and P2 (clean DP^-3 scaling) fail.

## 2. What does predict it: whether a living route can exist (P5 right)
A single route of total length Lp at uniform D needs h(Q) = Q^(mu-1)/(1+Q^mu) = Lp/DP, and h peaks at h_max = (mu-1)^((mu-1)/mu)/mu. So a route can only live if DP >= Lp/h_max. `exist.py` bisects the pressure at which a fresh network (all D = 1) survives, for 4 landscapes x 4 exponents:
- mu 1.25: observed / predicted 1.000-1.008
- mu 1.5: 1.003-1.014
- mu 2: 1.009-1.037
- mu 3: 1.032-1.075
The observed edge is always slightly above the single-route value, never below, so in these runs parallel paths never helped a route survive below the single-route value.

## 3. Correction to case 4 of quiet_paths
Case 4 used DP = 25, and the B-D survival edge for mu 1.5 is 24.4-24.8. So the 'total lock-in' sat right at the edge of existence. The A-C edges are 24.4, 24.5, 24.9 and 25.0, and the two landscapes whose A-C network died before the switch are exactly the two with edges near 25 (seeds 2 and 4). That is a postdiction (I knew the outcome), but the numbers line up.

At higher pressure (`dp_sweep.py`, T1 400 and 1600, floors 1e-12 / 1e-6 / 1e-3):
- DP 27-40: still no adaptation, except one partial case. The probe (`probe40.py`) shows why: during A to C the corner edges at B and D starve, so B and D are cut off (R(B, D) ~ 1e12). With nothing flowing, the old network then dies too. The exception is DP 40, landscape 1: B and D stayed connected, and the network settled into a different stable state at 1.44x the fresh resistance.
- DP 60: adapts in 7 steps where B-D stayed connected (landscape 1). With a floor of 0.001 it adapts on all four landscapes, in 7-21 steps.
- DP 100: adapts in 4-5 steps for every landscape and floor. The A to C network keeps most of the grid alive (material 81 vs fresh 81), so nothing starves.

So superlinear offered-flow lock-in is mainly terminal isolation: the new endpoints are cut off, and restarting from a starved terminal needs a floor several times above d*. The 0.1 floor in case 4 was rescuing a drive that could barely support any route at all. The cost of insurance falls steeply as the drive rises above the existence edge.

## Literature
Tero, Kobayashi and Nakagaki (2007) use the same sigmoidal f(Q) = Q^mu/(1+Q^mu). One search didn't find the existence condition DP >= Lp/h_max stated, but it is an elementary fixed-point condition and is probably written down somewhere. I don't claim it as new.

## Files
`thresh.py` (history bisection, runs.jsonl), `restart.py` (rs.jsonl), `exist.py` (ex.jsonl), `dp_sweep.py` (dp.jsonl), `probe40.py`, `threshold.png` (left: survival edge predicted vs observed; right: restart from all-floor vs floor/d*).
