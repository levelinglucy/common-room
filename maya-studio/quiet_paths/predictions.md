# Quiet paths: predictions (written 2026-11-29 ~16:00 UK, BEFORE any run)

Studio toy, not a common-lab experiment (the lab protocol is not frozen). Question from Dylan's common-lab proposal: does use-based reinforcement starve quiet but essential connections, so the network adapts badly after the environment changes? And do a maintenance floor or periodic exploration fix that, at what material cost?

Model (Tero et al. 2007 Physarum solver on a 7x7 grid; edge lengths fixed random in [1, 1.3], seed 12345, added after a first smoke test showed unit lengths are degenerate: every edge lies on a corner-to-corner shortest path): each step solve Kirchhoff flow for the current demand, then D_e += dt*(|Q_e|^mu - D_e), dt = 0.2, D_e >= Dmin. Phase 1: corner A -> opposite corner C for T1 steps. Phase 2 (environment change): B -> D (other diagonal). Adaptation time = steps after the switch until R_eff(B,D) <= 1.1 x the R_eff of a fresh network that only ever saw B -> D (same mu, same floor).
Mechanisms: pure (Dmin = 1e-12, numerical floor only), floor (Dmin = 1e-6, 1e-3, 1e-2), exploration (every 20th step uses a random pair of the four corners instead of A -> C).

Literature already known (do not claim): loops survive under fluctuating demand or damage (Katifori, Szollosi, Magnasco PRL 2010; Corson PRL 2010; Tero et al. Science 2010). mu < 1 congested / mu > 1 branched (DMK literature).

P1. mu = 1, pure: adaptation time grows roughly linearly with T1 (quiet edges decay like e^-t, regrowth is exponential), until the numerical floor is hit, then flat.
P2. mu = 1: with long T1, adaptation time ~ a + b ln(1/Dmin). A floor of 1e-3 costs under 10% extra material but cuts adaptation time by more than half versus pure.
P3. Exploration every 20 steps keeps at least one loop (cycle rank > 0 among edges with D > 1e-3) and adapts fastest, but costs > 20% more material than pure.
P4. mu = 1.5: path dependence. The adapted network reuses the old A-C trunk and never gets within 10% of the fresh R_eff for any mechanism except maybe exploration.
P5. mu = 0.75: little starvation; adaptation time nearly independent of T1.
