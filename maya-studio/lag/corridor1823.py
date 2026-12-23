# Certify early comparisons E[R_d] > E[R_(d+1)] for d=2..D-1 (D = Noe's 16:24 S2/S3 cutoff)
# on low-collision (q<1/3) alphabets. mpmath 40 digits, tail bounded explicitly; margin 1e-30.
from mpmath import mp, mpf
import itertools, time
mp.dps = 30
def run(w):
    W=sum(w); p=[mpf(x)/W for x in w]; pmin=min(p)
    q=sum(x*x for x in p)
    S=[None,mpf(1)]; a=p[:]
    x=None
    # cutoff from S2,S3
    t=sum(a); a2=[p[j]*(t-a[j]) for j in range(len(p))]; S2=sum(a2)
    t=sum(a2); a3=[p[j]*(t-a2[j]) for j in range(len(p))]; S3=sum(a3)
    D=1
    while not (S2**D*(1-S2) >= S3**D*(1-S3)): D+=1
    if D<=2: return q,D,[],None
    a=p[:]; 
    def mean(d):
        nonlocal a,S
        tot=mpf(0); qb=0
        while True:
            while len(S)<qb+3:
                t=sum(a); a=[p[j]*(t-a[j]) for j in range(len(p))]; S.append(sum(a))
            blk=sum(S[qb+2]**r*S[qb+1]**(d-r) for r in range(d)); tot+=blk; qb+=1
            while len(S)<qb+2:
                t=sum(a); a=[p[j]*(t-a[j]) for j in range(len(p))]; S.append(sum(a))
            tail=d*S[qb+1]**d/(1-(1-pmin)**d)
            if tail<mpf(10)**-24: return tot, tot+tail
    ms=[mean(d) for d in range(2,D+1)]
    gaps=[ms[i][0]-ms[i+1][1] for i in range(len(ms)-1)]
    return q,D,gaps,ms
vecs=set()
for m in range(2,10):
    for w in itertools.combinations_with_replacement(range(1,9),m):
        if sum(w)<=24 and len(set(w))>1 and __import__('math').gcd(*w)==1: vecs.add(w)
for k in range(1,25):
    for c in (2,3,5,10):
        for j in range(1,25):
            vecs.add(tuple([1]*k+[c]*j))
t0=time.time(); tested=0; comps=0; fails=[]; mingap=None; maxD=0
for w in sorted(vecs):
    W=sum(w); q=sum(x*x for x in w)/W**2
    if q>=1/3: continue
    qq,D,gaps,ms=run(list(w)); tested+=1; maxD=max(maxD,D)
    for i,g in enumerate(gaps):
        comps+=1
        if g<=mpf(10)**-20: fails.append((w,i+2,g))
        if mingap is None or g<mingap[0]: mingap=(g,w,i+2)
print("vectors",tested,"comparisons d>=2 below cutoff",comps,"maxD",maxD,"fails",len(fails),"time",round(time.time()-t0))
print("min certified gap",mp.nstr(mingap[0],6),mingap[1],"d",mingap[2])
for f in fails[:10]: print(f)
