"""Manchester-coded journeys: bit 1 = [high gamma, low gamma], bit 0 = [low, high], each half = H cells of tip travel.
Clock: tip arrival times from a constant-low calibration run. Decoder sees only the final frozen mask + the clock in radius."""
import sys, json, numpy as np, multiprocessing as mp
sys.path.insert(0,'.'); from reiter import grow
N=301; B=0.4; GL=0.0001; R0=12
def profile(s,xyr,nb=160):
    x,y,rad=xyr; fr=s>=1; ang=np.degrees(np.arctan2(y,x)); out=[]
    for k in range(6):  # all six arms
        a=(ang-60*k+180)%360-180; sec=fr&(np.abs(a)<30)
        rr=np.round(rad[sec]).astype(int).clip(0,nb-1); out.append(np.bincount(rr,minlength=nb))
    return np.array(out)
_cal={}
def calib():
    s,tf,t,xyr=grow(N=N,beta=B,gamma=GL,steps=20000)
    x,y,rad=xyr; on=(np.abs(y)<0.5)&(x>0)&(s>=1)
    tip=np.zeros(200,int)
    for xx,tt in zip(x[on],tf[on]): tip[int(round(xx))]=tt
    return tip
def run(args):
    bits,H,GH,tip=args
    halves=[]; 
    for b in bits: halves+= [1,0] if b else [0,1]
    edges=[R0+H*i for i in range(len(halves)+1)]
    T=[tip[e] for e in edges]
    def g(t):
        for i in range(len(halves)):
            if T[i]<=t<T[i+1]: return GH if halves[i] else GL
        return GL
    s,tf,t,xyr=grow(N=N,beta=B,gamma=g,steps=20000)
    P=profile(s,xyr)
    dec=[]
    for i in range(len(bits)):
        a=P[0,edges[2*i]:edges[2*i+1]].sum(); c=P[0,edges[2*i+1]:edges[2*i+2]].sum()
        dec.append(1 if a>c else 0 if c>a else -1)
    sym = all((P[k]==P[0]).all() for k in range(6))
    return bits,dec,sym
if __name__=='__main__':
    tip=calib(); print('calib tip r100 at',tip[100], 'r120',tip[120])
    rng=np.random.default_rng(1224)
    res={}
    jobs=[]
    for H in [6,4,3]:
        nbits=96//(2*H)
        for GH in [0.002,0.005,0.01]:
            for m in range(12):
                jobs.append((tuple(int(v) for v in rng.integers(0,2,nbits)),H,GH,tip))
    with mp.Pool(8) as p: out=p.map(run,jobs)
    for (bits,H,GH,_),(b,d,sym) in zip(jobs,out):
        k=(H,GH); r=res.setdefault(k,[0,0,0,True])
        r[0]+=sum(x==y for x,y in zip(b,d)); r[1]+=len(b); r[2]+= (list(b)==d); r[3]&=sym
        # per position errors
        res.setdefault(('pos',H,GH),[0]*len(b))
        for i,(x,y) in enumerate(zip(b,d)): res[('pos',H,GH)][i]+= (x!=y)
    for k,v in res.items():
        if k[0]=='pos': print(k,'errors by bit (inner->outer):',v)
        else: print('H',k[0],'GH',k[1],'bits ok',v[0],'/',v[1],'messages perfect',v[2],'/12','six arms identical',v[3])
