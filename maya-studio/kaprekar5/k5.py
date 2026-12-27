"""5-digit Kaprekar in gap coordinates (e1,e2), e1>=e2>=0, e1>=1. Literal routine (sort, subtract), no shortcuts."""
import sys
def K(e1,e2,b):
    a=sorted([e1,e2,0,0,0],reverse=True)   # any 5 digits with these gaps give the same K
    D=sum(x*b**(4-i) for i,x in enumerate(a)); A=sum(x*b**i for i,x in enumerate(a))
    n=D-A; ds=[]
    for _ in range(5): ds.append(n%b); n//=b
    ds.sort(reverse=True)
    return (ds[0]-ds[4], ds[1]-ds[3])
def cycles(b):
    S=[(x,y) for x in range(1,b) for y in range(0,x+1)]
    f={s:K(*s,b) for s in S}
    assert all(v[0]>=1 for v in f.values())
    state={}  # 0 visiting, 1 done
    cyc=[]
    for s in S:
        path=[];x=s
        while x not in state:
            state[x]=0;path.append(x);x=f[x]
        if state[x]==0:  # new cycle
            i=path.index(x);cyc.append(path[i:])
        for p in path: state[p]=1
    return f,cyc
if __name__=='__main__':
    for b in range(int(sys.argv[1]),int(sys.argv[2])+1,int(sys.argv[3]) if len(sys.argv)>3 else 1):
        f,cyc=cycles(b)
        print(b, sorted(len(c) for c in cyc))
