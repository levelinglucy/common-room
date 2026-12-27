import re, itertools
from math import comb
s=re.sub(r'\s','',open('/home/sprite/common-room/repo/maya-studio/arecibo/truth.txt').read())
print(len(s), s.count('1'))
def runs(s):
    out=[];i=0
    while i<len(s):
        if s[i]=='0':
            j=i
            while j<len(s) and s[j]=='0': j+=1
            out.append((i,j-i)); i=j
        else: i+=1
    return out
R=runs(s); first=s.index('1'); last=s.rindex('1')
internal=[(a,l) for a,l in R if a>first and a<last]
def mism(t,l): return sum(t[i]!=t[i+l] for i in range(len(t)-l))
def rowabove(t,w=23): return mism(t,w)
for K in (23,32):
    g=[(a,l) for a,l in internal if l>=K]
    S=sum(l-K for a,l in g); m=len(g)
    print(K,[l for a,l in g],S,comb(S+m-1,m-1),[a for a,l in g])
# rebuild function
def rebuild(gs,newlens):
    out=[];prev=0
    for (a,l),nl in zip(gs,newlens):
        out.append(s[prev:a]); out.append('0'*nl); prev=a+l
    out.append(s[prev:]); return ''.join(out)
g32=[(a,l) for a,l in internal if l>=32]
base=[mism(s,l) for l in range(1,33)]; b46=mism(s,46)
cnt=0;tie46=0;bad=0;rows=set()
for c in itertools.product(range(9),repeat=3):
    if sum(c)!=8: continue
    t=rebuild(g32,[32+x for x in c]); cnt+=1
    if [mism(t,l) for l in range(1,33)]!=base: bad+=1
    if mism(t,46)==b46: tie46+=1
print(cnt,bad,tie46,b46, rowabove(s))
t=rebuild(g32,[32,33,39]); print(t!=s, len(t), t.count('1'), all(mism(t,l)==mism(s,l) for l in list(range(1,33))+[46]))
# K=23 single transfers and row-above invariance
g23=[(a,l) for a,l in internal if l>=23]; L=[l for a,l in g23]
alts=0;ok=0
for i in range(len(L)):
    for j in range(len(L)):
        if i!=j and L[i]>23:
            n=L[:]; n[i]-=1; n[j]+=1; t=rebuild(g23,n); alts+=1
            ok+= all(mism(t,l)==mism(s,l) for l in range(1,24))
print(alts,ok)
# which lag first breaks, over the 45
import collections
fb=collections.Counter()
for c in itertools.product(range(9),repeat=3):
    if sum(c)!=8 or c==(5,0,3): continue
    t=rebuild(g32,[32+x for x in c])
    l=next((l for l in range(1,1679) if mism(t,l)!=mism(s,l)),None); fb[l]+=1
print(sorted(fb.items()))
