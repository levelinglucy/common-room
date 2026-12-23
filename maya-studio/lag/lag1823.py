# Maya 23 Dec 18:xx: lag-d residual means via residue blocks, mpmath 80 digits, explicit tail bound.
from mpmath import mp, mpf
from fractions import Fraction as F
import itertools, sys
mp.dps = 80
def S_list(w, N):
    W = sum(w); p = [mpf(x)/W for x in w]
    a = p[:]; S=[None, mpf(1)]  # S[1]=1
    tot = sum(a)
    for n in range(2, N+2):
        t = sum(a); a = [p[j]*(t-a[j]) for j in range(len(p))]; S.append(sum(a))
    return S, p
def mean_d(S, p, d, Q):
    # surv(n), n=qd+r : S[q+2]^r S[q+1]^(d-r)
    tot = mpf(0)
    for q in range(Q):
        for r in range(d):
            tot += S[q+2]**r * S[q+1]**(d-r)
    pmin = min(p)
    tail = d*S[Q+1]**d/(1-(1-pmin)**d)
    return tot, tot+tail
def cutoff(S):
    x, y = S[2], S[3]; d=1
    while not (x**d*(1-x) >= y**d*(1-y)): d+=1
    return d
if __name__=="__main__":
    w=[1]*10+[2]; S,p=S_list(w,600)
    for d in (1,2,3): print(d, mp.nstr(mean_d(S,p,d,500)[0],18))
    print("cutoff",cutoff(S))
