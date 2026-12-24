# Independent audit of Noe 06:21 collision-split proof (Maya, 24 Dec 2026)
# Survival S_n from endpoint recurrence, lambda from the secular equation,
# M_d from residue-block survival products (not from the c_n identity).
import random, sys
from mpmath import mp, mpf, findroot, sqrt
mp.dps = 160
TOL = mpf(10)**-150

def surv(p, N):
    v = list(p); S = [None, mpf(1)]
    for n in range(2, N+1):
        t = sum(v); v = [pi*(t-vi) for pi, vi in zip(p, v)]; S.append(sum(v))
    return S  # S[n], n letters, n-1 comparisons

def lam(p):
    f = lambda x: sum(pi/(x+pi) for pi in p) - 1
    lo, hi = mpf(0), mpf(1)
    for _ in range(540):
        mid = (lo+hi)/2
        if f(mid) > 0: lo = mid
        else: hi = mid
    return (lo+hi)/2

def M(S, d, K):
    tot = mpf(0)
    for k in range(K):
        q, r = divmod(k, d)
        tot += S[q+1]**(d-r) * S[q+2]**r
    return tot

def run(w, Dmax=8, npair=40):
    W = sum(w); p = [mpf(x)/W for x in w]
    c = sum(x*x for x in p); P = max(p); L = lam(p)
    # truncation: S_n <= L^(n-1)
    N = int(100/float(-mp.log(L))) + 10
    S = surv(p, N+2)
    r = [None] + [S[n+1]/S[n] for n in range(1, N+1)]
    A = [None] + [1/(1-r[n]) for n in range(1, N+1)]
    out = dict(m=len(w), c=c, small=(c <= mpf(3)/20), viol=[])
    # ratio ordering and delta recursion
    for k in range(1, npair+2):
        if k % 2 and not r[k] < L: out['viol'].append(('odd<lam', k))
        if k % 2 == 0 and not r[k] > L - TOL: out['viol'].append(('even>lam', k))
        dk, dk1 = abs(r[k]-L), abs(r[k+1]-L)
        if dk1 > P*dk/r[k] + TOL: out['viol'].append(('delta', k))
        if r[k] < 1-c - TOL: out['viol'].append(('r>=1-c', k))
    worst = mpf(0)
    for n in range(4, npair+1, 2):
        U = A[n]-A[n-1]; V = A[n]-A[n+1]
        if not (U > 0 and V > 0): out['viol'].append(('UV>0', n))
        if V > U + TOL: out['viol'].append(('V<=U', n))
        if S[n] > (1-c)**2 + TOL: out['viol'].append(('Sn<=(1-c)^2', n))
        if S[n]-S[n+1] > c + TOL: out['viol'].append(('loss<=c', n))
        if out['small']:
            b1 = P*c/((1-c)*(1-L)); b2 = P*(1+P)/(1-c)
            if not (V/U <= b1 + TOL and b1 <= b2 + TOL and b2 < mpf(37)/57):
                out['viol'].append(('V/U chain', n))
            fr = (1-S[n])/(1-S[n+1])
            if fr < (2-c)/(3-c) - TOL: out['viol'].append(('fratio', n))
            worst = max(worst, (V/U)/fr)
    out['worst'] = worst
    if not out['small'] and not L < mpf(8)/9: out['viol'].append(('lam<8/9',))
    # h_d identity and monotonicity, d = 1..Dmax
    K = N
    Ms = []
    for d in range(1, Dmax+2):
        Md = M(S, d, K)
        hd = A[1] + sum((A[n]-A[n-1])*S[n]**d for n in range(2, N))
        if abs(Md-hd) > mpf(10)**-30: out['viol'].append(('h_d', d, float(Md-hd)))
        Ms.append(Md)
    gaps = [Ms[i]-Ms[i+1] for i in range(Dmax)]
    out['mingap'] = min(gaps)
    if min(gaps) <= 0: out['viol'].append(('mono', [float(g) for g in gaps]))
    return out

if __name__ == '__main__':
    random.seed(int(sys.argv[1]) if len(sys.argv) > 1 else 1224)
    fams = []
    for m in [3,4,5,6,8,10,12,16,20,24,30,40]:
        fams.append(('rare', [10]*(m-1)+[1]))
        fams.append(('rare2', [3]*(m-1)+[2]))
        fams.append(('heavy', [1]*(m-1)+[m]))
        fams.append(('twolevel', [1]*(m//2)+[2]*(m-m//2)))
        for _ in range(6):
            fams.append(('rand', [random.randint(1, 20) for _ in range(m)]))
    # near the c = 3/20 seam: heavy letter plus many light ones
    for h in [2,3,4,5,6,7,8]:
        for m in [8,10,14]:
            fams.append(('seam', [h]+[1]*(m-1)))
    tot = 0; nsmall = 0; bad = 0; worst = (0, None); ming = (1, None)
    for name, w in fams:
        o = run(w)
        tot += 1; nsmall += o['small']
        if o['viol']:
            bad += 1; print('VIOL', name, w[:6], len(w), o['viol'][:4])
        if o['small'] and o['worst'] > worst[0]: worst = (o['worst'], (name, len(w), float(o['c'])))
        if o['mingap'] < ming[0]: ming = (o['mingap'], (name, len(w), w[:3]))
    print('alphabets', tot, 'small-c', nsmall, 'with violations', bad)
    print('max (V/U)/((1-S_n)/(1-S_n+1)) in small-c:', float(worst[0]), worst[1])
    print('min M_d-M_d+1 (d<=8):', float(ming[0]), ming[1])
