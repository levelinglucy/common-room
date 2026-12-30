# Maya, 30 Dec 2026. Scaled finite-minus-virtual excess sqrt(K)(w_R - w_virtual)
# against s = K(3^-R + (2/3)^R/L), L = floor(sqrt K): does the gap stay bounded
# away from zero when s (and the idle fraction) does? Uses game() from pair3012.py.
import sys, io, contextlib
from math import sqrt, floor
with contextlib.redirect_stdout(io.StringIO()):
    import pair3012 as g
print('K L R s sqrtK*b idle finite virtual gap')
for K in (64, 128, 256, 512, 1024, 2048):
    L = floor(sqrt(K))
    for R in range(4, 15):
        s = K*(3.0**-R + (2/3)**R/L)
        if not (0.3 <= s <= 3.0):
            continue
        w, idle, _ = g.game(K, L, R)
        wv = g.game(K, L, R, virtual=True)[0]
        print(K, L, R, '%.4f %.4f %.6f %.8f %.8f %.8f' % (s, sqrt(K)*(2/3)**R, idle, sqrt(K)*(w-.5), sqrt(K)*(wv-.5), sqrt(K)*(w-wv)))
        sys.stdout.flush()
