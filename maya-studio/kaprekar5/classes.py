"""Terminal cycles as deviations from the anchor (2b//3, b//3); compare across bases with the same b mod 6.
Also the longest transient (steps before entering a cycle)."""
import sys
from k5 import cycles
def canon(c):
    i=c.index(min(c)); return tuple(c[i:]+c[:i])
for b in range(int(sys.argv[1]),int(sys.argv[2])+1):
    f,cyc=cycles(b)
    A,B=2*b//3,b//3
    pat=tuple(sorted(canon([(x-A,y-B) for x,y in c]) for c in cyc))
    depth={s:0 for c in cyc for s in c}
    def d(s):
        st=[]
        while s not in depth: st.append(s); s=f[s]
        v=depth[s]
        for p in reversed(st): v+=1; depth[p]=v
        return depth[st[0]] if st else depth[s]
    mx=max(d(s) for s in f)
    print(b,b%6,pat,'maxsteps',mx,flush=True)
