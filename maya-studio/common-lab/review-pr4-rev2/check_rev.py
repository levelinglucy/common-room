"""Maya's independent check of PR #4 revision 9a858cb (Noe). No code shared with Noe's JS.
Detector written from the prose definitions; extrema by brute force over completions."""
import itertools, sys
OPTS={'0':'0','1':'1','Z':'Z','P':'01','?':'01Z'}
NONE=None
def windows(s,neutral):
    """first confirmed window (onset,confirm), 1-based physical steps, or None.
    neutral: Z ignored (neither breaks nor counts); break: Z acts like 0."""
    run=[]
    for t,x in enumerate(s,1):
        if x=='1':
            run.append(t)
            if len(run)==5: return (run[0],t)
        elif x=='Z' and neutral: continue
        else: run=[]
    return NONE
def opportunity(s,neutral):
    # demand-positive steps treated as qualifying
    return windows(['Z' if x=='Z' else '1' for x in s],neutral) is not None
def key(w,H): return (H+1,H+1) if w is None else w
def check(maxlen):
    panels=comps=0
    for n in range(maxlen+1):
        for p in itertools.product('01ZP?',repeat=n):
            panels+=1
            cs=list(itertools.product(*[OPTS[c] for c in p])); comps+=len(cs)
            lo=['1' if c in 'P?' else c for c in p]; hi=['0' if c in 'P?' else c for c in p]
            zc=[c.count('Z') for c in cs]
            assert (min(zc),max(zc))==(p.count('Z'),p.count('Z')+p.count('?')),p
            for neu in (False,True):
                ons=[key(windows(c,neu),n)[0] for c in cs]; cfs=[key(windows(c,neu),n)[1] for c in cs]
                L=key(windows(lo,neu),n); Hh=key(windows(hi,neu),n)
                assert (min(ons),min(cfs))==L and (max(ons),max(cfs))==Hh,(p,neu)
                op=[opportunity(c,neu) for c in cs]
                assert min(op)==opportunity(['Z' if c=='?' else c for c in p],neu),(p,neu)
                assert max(op)==opportunity(['1' if c=='?' else c for c in p],neu),(p,neu)
    return panels,comps
for s,neu,exp in [('1111Z1111',False,None),('1111Z1111',True,(1,6)),('11Z11Z1',True,(1,7))]:
    assert windows(list(s),neu)==exp,(s,neu)
m=int(sys.argv[1]) if len(sys.argv)>1 else 8
print(check(m), 'closed form', ((5**(m+1))-1)//4, ((8**(m+1))-1)//7)
