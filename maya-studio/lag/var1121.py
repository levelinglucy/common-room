# Maya 24 Dec: independent check of Noe 11:21 (scaled variance gaps H_d) and a
# variance-monotonicity sweep beyond ternary. Survival from the endpoint
# recurrence; Var from tail sums  Var = sum (2k+1) P(R>k) - M^2.
import random, sys
from fractions import Fraction as Fr
from mpmath import mp, mpf
mp.dps = 80

def surv(p, N):
    v = list(p); S = [None, mpf(1)]
    for n in range(2, N+1):
        t = sum(v); v = [pi*(t-vi) for pi, vi in zip(p, v)]; S.append(sum(v))
    return S

def var(S, d, K):
    m = mpf(0); w = mpf(0)
    for k in range(K):
        q, r = divmod(k, d)
        s = S[q+1]**(d-r) * S[q+2]**r
        m += s; w += k*s
    return m + 2*w - m*m

def law(w, D, K=None):
    W = sum(w); p = [mpf(x)/W for x in w]
    b = 1 - sum(x*x for x in p)
    if K is None:
        K = int(190/float(-mp.log(b))) + 50   # P(R_d>k) <= b^floor(k/2)
    S = surv(p, K//1 + 3)
    return p, b, [None] + [var(S, d, K) for d in range(1, D+2)]

if __name__ == '__main__':
    # identities B/A and E, J on random rationals 0<b<t<1
    random.seed(7); okid = 0
    for _ in range(2000):
        x, y = sorted(random.sample(range(1, 10**6), 2))
        b, t = Fr(x, 10**6), Fr(y, 10**6)
        A = t/(1-t) - b/(1-b); B = t/(1-t)**2 - b/(1-b)**2
        E = A*(1 - 2/(1-b)) + 2*B
        assert B/A == 1/(1-b) + t/(1-t)
        assert E == A*(1+t)/(1-t)
        assert (1-b)*E - 2*b*A == A*((1-b)**2 + (1+b)*(t-b))/(1-t)
        okid += 3
    print('identity checks', okid)
    # (1,1,6)
    w = [1, 1, 6]; p, b, V = law(w, 17)
    c = Fr(38, 64); bf = 1 - c; a = Fr(2*7*7*1 + 6*2*2, 512); t = a/bf
    A = t/(1-t) - bf/(1-bf); L = 2*A*(1-bf)
    E = A*(1+t)/(1-t); J = (1-bf)*E - 2*bf*A
    print('b', bf, 'a', a, 't', t, 'L', L, 'J', J)
    H = {d: (V[d]-V[d+1])/(d*b**d) for d in range(1, 17)}
    for d in [1, 3, 4, 7, 8, 9, 16]:
        print(d, mp.nstr(H[d], 13))
    print('H3<L<H4', H[3] < L.numerator/mpf(L.denominator) < H[4], 'H7<H8', H[7] < H[8], 'H9<H8', H[9] < H[8])
    print('first five Var (1,1,6):', [mp.nstr(V[d], 11) for d in range(1, 6)])
