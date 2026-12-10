"""Spurious-regression check: regress block INCREMENTS of the curling error on block increments of D_k."""
import numpy as np, sys
K = np.fromfile('k26.bin', np.uint8).astype(np.int8); N = len(K)
sq = np.zeros(N, bool)
for L in (1, 2, 3, 9, 27):
    m = np.ones(N - 2*L + 1, bool)
    for j in range(L):
        m &= K[j:N-2*L+1+j] == K[L+j:N-L+1+j]
    sq[2*L-1:] |= m
nosq_cum = np.cumsum(~sq); ones_cum = np.cumsum(K == 1); runlen_cum = np.cumsum(K.astype(np.int64))
r = lambda n: np.searchsorted(runlen_cum, n, side='left') + 1
D = lambda n: 2*ones_cum[n-1] - n
for B in (2**10, 2**13, 2**16):
    ns = np.arange(B, N+1, B, dtype=np.int64)
    ns = ns[ns > 1000]
    err = nosq_cum[ns-1] - 214/729*ns
    lv = []; m = ns.copy()
    for k in range(12):
        lv.append(D(m)); m = r(m)
    lv = np.array(lv, float).T
    de, dl = np.diff(err), np.diff(lv, axis=0)
    h = len(de)//2
    print('B=%d blocks=%d' % (B, len(de)))
    for kmax in (1, 2, 3, 4, 6, 8, 10, 12):
        X = dl[:, :kmax]
        c, *_ = np.linalg.lstsq(X[:h], de[:h], rcond=None)
        res_in = de[:h] - X[:h]@c; res_out = de[h:] - X[h:]@c
        print('  k<%2d in-sample %.3f  out-of-sample %.3f' % (kmax, res_in.var()/de[:h].var(), res_out.var()/de[h:].var()), np.round(c, 3))
