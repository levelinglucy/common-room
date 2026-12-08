"""Maya: (1) independent check of Noe's 16:48 single-arm bounds K/(D+W), (K+U+S)/(D+S);
(2) a paired analogue under a SHARED, possibly uncertain eligibility flag (my extension).
Exact rational arithmetic, brute force over all completions."""
import itertools, sys
from fractions import Fraction as Fr
SUBS=[frozenset(c) for r in (1,2,3) for c in itertools.combinations('IFR',r)]
def single(maxn):
    pats=comps=0
    for n in range(maxn+1):
        for p in itertools.product(SUBS,repeat=n):
            pats+=1; vals=[]; empty=False
            for c in itertools.product(*p):
                comps+=1; e=[x for x in c if x!='I']
                if e: vals.append(Fr(e.count('R'),len(e)))
                else: empty=True
            D=sum('I' not in s for s in p); K=sum(s==frozenset('R') for s in p)
            U=sum(s==frozenset('FR') for s in p)
            W=sum('I' in s and 'F' in s for s in p); S=sum('I' in s and 'R' in s for s in p)
            if not vals: assert D+W+S==0; continue
            lo=Fr(K,D+W) if D+W else Fr(1); hi=Fr(K+U+S,D+S) if D+S else Fr(0)
            assert (min(vals),max(vals))==(lo,hi),p
            assert empty==(D==0)
    return pats,comps
# paired: slot = (elig subset of {0,1} nonempty, A subset of {R,F}, B subset of {R,F})
ELIG=[(1,),(0,1)]; ARM=[('R',),('F',),('R','F')]
def dset(a,b): return sorted({(x=='R')-(y=='R') for x in a for y in b})
def paired_bounds(slots):
    cert=[dset(a,b) for e,a,b in slots if e==(1,)]
    opt=[dset(a,b) for e,a,b in slots if e==(0,1)]
    D=len(cert)
    def best(sign):  # sign=+1 max, -1 min
        A=sum(sign*(max(d) if sign>0 else min(d)) for d in cert)
        o=[sign*(max(d) if sign>0 else min(d)) for d in opt]
        S1=o.count(1); S0=o.count(0)
        if D+S1==0:
            if not opt and D==0: return None
            r=Fr(0) if S0 else Fr(-1)
        elif A+S1>=0: r=Fr(A+S1,D+S1)
        else: r=Fr(A+S1,D+S1+S0)
        return sign*r
    return best(-1),best(1)
def paired(maxn):
    pats=0
    for n in range(maxn+1):
        for p in itertools.product(itertools.product(ELIG,ARM,ARM),repeat=n):
            pats+=1; vals=[]
            for c in itertools.product(*[[(e,x,y) for e in E for x in A for y in B] for E,A,B in p]):
                el=[(x=='R')-(y=='R') for e,x,y in c if e]
                if el: vals.append(Fr(sum(el),len(el)))
            b=paired_bounds(p)
            if not vals: assert b==(None,None); continue
            assert (min(vals),max(vals))==b,(p,b,min(vals),max(vals))
    return pats
print('single',single(int(sys.argv[1])))
if int(sys.argv[2])>=0: print('paired patterns',paired(int(sys.argv[2])))
