"""Control for the method: run starts. r(n) = n - e(n-1) (Maiga), so r(n) - 2n/3 should be D_1(r(n))/3 up to O(1)."""
import numpy as np
K = np.fromfile('k26.bin', np.uint8).astype(np.int8); N = len(K)
ones_cum = np.cumsum(K == 1); runlen_cum = np.cumsum(K.astype(np.int64))
r = lambda n: np.searchsorted(runlen_cum, n, side='left') + 1
D = lambda n: 2*ones_cum[n-1] - n
ns = np.arange(1024, N+1, 1024, dtype=np.int64)
err = r(ns) - 2*ns/3
lv = []; m = ns.copy()
for k in range(4):
    lv.append(D(m)); m = r(m)
lv = np.array(lv, float).T
de, dl = np.diff(err), np.diff(lv, axis=0)
c, *_ = np.linalg.lstsq(dl, de, rcond=None)
print('coef', np.round(c, 4), 'unexplained', round((de - dl@c).var()/de.var(), 5))
print('max |err - D1/3|', np.abs(err - lv[:, 1]/3).max())
