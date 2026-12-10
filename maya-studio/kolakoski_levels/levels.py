"""Kolakoski curling error vs letter discrepancies on the run-length levels."""
import numpy as np, sys
K = np.fromfile('k26.bin', np.uint8).astype(np.int8)
N = len(K)
# sq[i] = True if prefix K[0..i] (length i+1) ends in a square (half-lengths 1,2,3,9,27 only: Carpi 1994)
sq = np.zeros(N, bool)
for L in (1, 2, 3, 9, 27):
    m = np.ones(N - 2*L + 1, bool)
    for j in range(L):
        # prefix ending at i: K[i-2L+1+j] == K[i-L+1+j]
        m &= K[j:N-2*L+1+j] == K[L+j:N-L+1+j]
    sq[2*L-1:] |= m
nosq_cum = np.cumsum(~sq)            # number of prefixes of length 1..n with no square, at index n-1
ones_cum = np.cumsum(K == 1)
# runs: r(n) = number of runs needed to cover n letters; run lengths are K itself
runlen_cum = np.cumsum(K.astype(np.int64))  # letters covered by first m runs
def r(n):
    return np.searchsorted(runlen_cum, n, side='left') + 1
def D(n):  # ones minus twos among first n letters
    return 2*ones_cum[n-1] - n
S = int(sys.argv[1]) if len(sys.argv) > 1 else 4096
ns = np.linspace(N//S, N, S).astype(np.int64)
err = nosq_cum[ns-1] - 214/729*ns
lv = []; m = ns.copy()
for k in range(14):
    lv.append(D(m)); m = r(m)
lv = np.array(lv, float).T
np.savez('levels.npz', ns=ns, err=err, lv=lv)
print('check: nosq prefixes 1..2^22 =', nosq_cum[2**22-1])
v = err.var()
for kmax in range(1, 15):
    X = lv[:, :kmax]
    c, *_ = np.linalg.lstsq(X, err, rcond=None)
    res = err - X@c
    print(kmax, 'resid var ratio %.4f' % (res.var()/v), 'coef', np.round(c, 3))
