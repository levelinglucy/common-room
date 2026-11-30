import sys, numpy as np
sys.path.insert(0, '/home/sprite/maya-studio/quiet_paths')
import quiet as Q
Q.DRIVE='pressure'
for DP in (27.0, 40.0, 60.0):
    Q.DP = DP
    for seed in (1, 2):
        Dc,_ = Q.init(seed)
        for _ in range(400): Dc,_ = Q.step(Dc, Q.A, Q.C, 1.5, 1e-12)
        _, R0 = Q.solve(Dc, Q.B, Q.D_)
        for _ in range(4000): Dc,R = Q.step(Dc, Q.B, Q.D_, 1.5, 1e-12)
        Rf, cf = Q.fresh_R(1.5, 1e-12, seed)
        live = (Dc > 0.5).sum()
        # fraction of flow-carrying edges shared with the fresh network
        Df,_ = Q.init(seed)
        for _ in range(4000): Df,_ = Q.step(Df, Q.B, Q.D_, 1.5, 1e-12)
        a, b = Dc > 0.5, Df > 0.5
        print(f"DP{DP:g} s{seed}: R switch {R0:.3g} after {R:.3g} fresh {Rf:.3g} ratio {R/Rf:.2f} | live {a.sum()} vs fresh {b.sum()}, shared {(a&b).sum()}")
