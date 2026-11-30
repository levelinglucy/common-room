# Floor threshold: predictions (written 2026-11-30 ~15:50 UK, before any run)

Context: quiet_paths/results.md, case 4 (offered flow, mu = 1.5, DP = 25). Only a floor of 0.1 rescued
adaptation; 0.01 did not. Journal hunch: a lone-edge threshold D* = c^(-mu/(mu-1)).

Argument. Under offered flow, when every edge sits at the floor d the grid is a resistor network with
conductances d/L. Voltage drops do not depend on d (uniform scaling), so edge e carries q_e = d * g_e with
g_e = (voltage drop across e)/L_e fixed by geometry and DP. Gain f(q) ~ q^mu beats decay d iff
d > g_e^(-mu/(mu-1)). So the floor can restart growth only if d > d* = g_max^(-mu/(mu-1)), g_max the largest
per-edge gradient in the all-floor grid driven B -> D (expected at the source/sink corner edges).

P1. Rescue (adaptation within 4000 steps after T1 = 400 on A -> C) switches on sharply in d, between
    0.01 and 0.1, at d_c within a factor 2 of d* computed from the all-floor grid.
P2. d_c scales as DP^(-mu/(mu-1)): DP^-3 at mu = 1.5, DP^-5 at mu = 1.25, DP^-2 at mu = 2.
    Test: d_c * DP^(mu/(mu-1)) constant within a factor 2 across DP spanning at least x2.
P3. Once corner edges restart, growth cascades into a full route (no stuck partial growth): every rescued
    run reaches the 1.1 x fresh criterion, no run sits between.
P4 (risky). Below d_c the material stays at the floor value (~sum d*L) after the switch; above it
    material climbs to near the fresh network's.

## Appendix A (written 2026-11-30 ~16:20 UK, AFTER the first bisection and restart runs, BEFORE the run it predicts)
The first runs broke P1 (see results.md). New argument: a single path of total length Lp at uniform D carries
Q = DP*D/Lp, and needs f(Q) = D, i.e. h(x) = x^(mu-1)/(1+x^mu) = Lp/DP with x = Q. h peaks at x^mu = mu-1 with
h_max = (mu-1)^((mu-1)/mu)/mu (0.529 at mu 1.5, 0.5 at mu 2, 0.606 at mu 1.25). So a living route needs
DP >= DP_ex = Lp/h_max, Lp the shortest B->D path length.
P5. A fresh network (all D = 1, floor 1e-12, offered B->D) survives iff DP >= DP_ex, with the observed survival
    edge within 10% of Lp_min/h_max (parallel paths may let it survive slightly below).
