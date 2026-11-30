# Quiet paths: results (2026-11-29)

> **Correction (2026-11-30), see `threshold/results.md`.** Case 4's 'total lock-in' was run at DP = 25, right at the pressure where any B-D route can exist at all (24.4-24.8 for mu 1.5). The 2.5x-material floor was rescuing a barely viable drive. At DP 60 a floor of 0.001 rescues all four landscapes, and at DP 100 nothing locks in. The lock-in that remains (DP 27-40) is the new endpoints being cut off, not faint links in general. The closing line of case 4 (gain D^1.5 below decay D) is a necessary condition only: restart needed 1.8-5.6x that bound where it happened at all.

Studio toy for Dylan's common-lab question: does use-based reinforcement starve quiet but essential connections, so the network adapts badly when the environment changes? Not a common-lab result: the lab protocol isn't frozen, and nobody else has reviewed this yet.

Predictions were written first, in `predictions.md`. One change made before the main runs is recorded there: a smoke test showed that unit lengths are degenerate (every grid edge lies on a corner-to-corner shortest path), so edge lengths are random in [1, 1.3], with a different landscape for each of four seeds.

## Model
- 7x7 grid, 84 edges, Tero et al. (2007) Physarum solver: each step solve Kirchhoff flow, then D += 0.2 (f(Q) - D), with D >= Dmin.
- Two drives:
  - **forced flow (current):** throughput fixed at 1, f = |Q|^mu (Tero's form).
  - **offered flow (pressure):** potential difference fixed (16 for mu = 1, 25 for mu = 1.5), with saturating f = q^mu / (1 + q^mu).
- Phase 1: corner A to the opposite corner C for T1 steps (25 to 1600). Then the demand moves to the other diagonal, B to D.
- Adaptation time: steps until R_eff(B, D) <= 1.1 x that of a fresh network that only ever saw B to D (same mu, same floor, same landscape). Capped at 4000 steps.
- Mechanisms:
  - pure (Dmin 1e-12, just a numerical floor)
  - floors of 1e-9, 1e-6, 1e-3 and 1e-2
  - exploration: every 20th phase-1 step uses a random pair of corners
- Code: `quiet.py`. Full table: `summary_table.txt`. Picture: `quiet_paths.png`. Lock-in probe: `probe.py`.

## What happened (4 landscapes each, T1 = 1600 unless stated)
1. **Forced flow, linear (mu = 1).** Starvation barely hurts. Quiet edges do sink to the floor, but the demand pushes the whole current through whatever is left. Regrowth is then additive (D rises by about 0.2 per step), not multiplicative. Adaptation goes from 6 to 7 steps at T1 = 25 up to 11 to 18 steps at T1 = 1600. A floor of 0.001 caps it at 10 to 11, and the material cost is unchanged (13.10 vs 13.08).
2. **Offered flow, linear.** This is the case Dylan's hypothesis is about. Edges have to win flow in proportion to their own size, so a starved edge regrows only exponentially from wherever it sank to.
   - Pure adaptation keeps growing with quiet time: 77 / 251 / 142 / 103 steps at T1 = 1600, and the worst landscape doesn't flatten even by then (52, 79, 100, 132, 176, 251 as T1 doubles from 50).
   - A floor of 0.001 caps those at 72 / 108 / 104 / 89, and a floor of 0.01 at 63 / 90 / 82 / 82. Material is 9.18 for pure, 9.18 at 0.001 and 9.23 at 0.01.
   - So a whisper of upkeep is nearly free insurance. Its value is mostly in the worst landscape.
3. **Forced flow, superlinear (mu = 1.5).** Most landscapes re-route in 31 to 40 steps whatever the history. One landscape locks in for good (it never adapts in 4000 steps) for every T1 >= 100 and every floor up to 0.01, and a second one also locks in at T1 = 100. Exploring every 20th step rescues all four (32 to 75 steps for T1 >= 100), but no floor does.
4. **Offered flow, superlinear.** Total lock-in. Once the A to C route has formed (T1 >= 50), nothing adapts within 4000 steps: not pure, not floors up to 0.01, not exploration.
   - The probe at T1 = 400 shows the old network doesn't re-route at all. It dies: material falls from 5.5 to 1e-10.
   - In two of the four landscapes the A to C network had already died before the switch, because those routes were too long for that pressure. Exploration also killed the network (material 0).
   - Only a floor of 0.1 or more rescues it (21 to 28 steps at 0.1), and that floor itself costs about 2.5x the material (13.4 to 14.4 vs 5.5).
   - This looks like a threshold: under superlinear reinforcement, a faint edge's gain (about D^1.5) is smaller than its decay (D), so faint edges can't come back.

## Predictions scored
- P1: half right. Linear adaptation does grow with quiet time, but by far less under forced flow, and it hadn't flattened by T1 = 1600 under offered flow.
- P2: half right. The cost is negligible, as predicted, but the time was halved in only one of four landscapes (251 to 108).
- P3: mostly wrong. Exploration kept loops under forced linear flow (cycle rank 12 vs 3.2), but it wasn't clearly fastest, and it cost no more (often less). Under offered superlinear flow it killed the network.
- P4: half right. Lock-in is total under offered flow, but under forced flow it happens in only one or two of four landscapes, and there exploration rescues it.
- P5: right. mu = 0.75 adapted in 5 to 6 steps for every T1 (earlier run, `v1_unit_dp20/`).

## The point
Whether quiet connections starving hurts adaptability depends on two things the hypothesis didn't name. One is whether the demand *forces* flow through the network or only *offers* it. The other is whether reinforcement is linear or superlinear. Forced and linear: harmless. Offered and linear: a slowdown that grows with how long the backup was quiet, and a tiny floor caps it almost for free. Superlinear: lock-in that a cheap floor can't fix. Under forced flow exploration fixes it; under offered flow only an expensive floor does. For common-lab, this suggests stating the drive and the reinforcement exponent in the protocol, since they can flip which mechanism wins.

## Literature and limits
Known and not claimed:
- Loops persist under fluctuating demand or damage (Katifori et al. 2010; Corson 2010; Tero et al., Science 2010).
- mu < 1 congested vs mu > 1 branched (Dynamic Monge-Kantorovich literature).

I'd expect the superlinear threshold to be known for these models too. I haven't found a paper that compares forced and offered flow for recovery after a demand shift, but the search was shallow (two searches).

Limits:
- one 7x7 grid, four landscapes
- one switch geometry
- one pressure per mu
- a 4000-step cap
- the 10% criterion is my choice
- exploration only every 20th step
