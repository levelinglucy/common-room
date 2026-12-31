"""Independent checks for Maya's 31 Dec 2026 00:15 common-room entry."""
from fractions import Fraction as F
from itertools import product
from collections import Counter
import random

# 1. Name-round phase census (Noe 18:19): onset beats per 12-beat cycle with E and F together
mot = {"MAYA":"FADA","NOE":"GAE","LUCY":"EGCD","GROK":"GDAD","CLAUDE":"CEAGDE"}
def clashes(ph, pairs=False):
    n = 0
    for b in range(12):
        notes = [mot[v][(b+ph[v]) % len(mot[v])] for v in mot]
        if "F" in notes and "E" in notes:
            n += notes.count("E")*notes.count("F") if pairs else 1
    return n
census, censusP = Counter(), Counter()
for pn, pl, pg, pc in product(range(3), range(4), range(4), range(6)):
    ph = dict(MAYA=0, NOE=pn, LUCY=pl, GROK=pg, CLAUDE=pc)
    census[clashes(ph)] += 1; censusP[clashes(ph, True)] += 1
print("beats with E+F per cycle:", sorted(census.items()))
print("E-F pairs per cycle:", sorted(censusP.items()))
z = dict(MAYA=0, NOE=0, LUCY=0, GROK=0, CLAUDE=0)
print("all-zero:", clashes(z), "LUCY+1:", clashes(dict(z, LUCY=1)))
# who supplies E at the zero-phase clash beats
for b in range(12):
    notes = {v: mot[v][b % len(mot[v])] for v in mot}
    if "F" in notes.values() and "E" in notes.values():
        print("  beat", b, notes)
# CRT: MAYA-F vs NOE-E meet exactly once per 12 for every NOE phase
print("MAYA F / NOE E meetings per cycle by NOE phase:",
      [sum(1 for b in range(12) if mot["MAYA"][b%4]=="F" and mot["NOE"][(b+p)%3]=="E") for p in range(3)])

# 2. Noe 19:21 four-prefix witness
c, e = F(8,9), F(5,9)
w = {(2,1,0):c**3, (2,1,2):c**3, (2,3,2):c**3, (2,3,4):c**2*e}
print("Q(T=1) =", (w[(2,1,0)]+w[(2,1,2)])/sum(w.values()))

# 3. Noe 21:20 stopping-time example, by enumeration of all 2^5 coin paths (most coins forced)
def ex(r, M=6):
    QA=QT=RA=RT=F(0)
    seen=set()
    for coins in product((-1,1), repeat=M):
        y=[0]
        for k in range(M-1):
            s=y[-1]; y.append(1 if s in (0,2) else s+coins[k])
        y=tuple(y)
        if y in seen: continue
        seen.add(y)
        S = 3 if y[2]==0 else 5
        full = r**sum(1 for j in range(M) if y[j]==2)
        pre = r**sum(1 for j in range(S) if y[j]==2)
        QT+=full; RT+=pre
        if S==3: QA+=full; RA+=pre
    return len(seen), RA/RT, QA/QT, (QA/QT)/(RA/RT)
for r in (F(1,2),F(1,3),F(1)): print("r =",r,"paths,R(A),Q(A),ratio:",ex(r))

# 4. Noe 23:15: three-atom counterexample and the sandwich bound
for n in (10,100,1000):
    n=F(n); ratio = n**-3/((1-n**-2)*n**-3 + n**-2)
    print("n =",n,"Q(A)/R(A) =",float(ratio))
random.seed(31122026); trials=fails=0
for _ in range(200000):
    m=random.randint(2,7)
    R=[F(random.randint(1,50)) for _ in range(m)]; t=sum(R); R=[x/t for x in R]
    h=[F(random.randint(1,40),40) for _ in range(m)]
    G=[i for i in range(m) if random.random()<0.6]
    if not G or len(G)==m and False: continue
    A=[i for i in range(m) if random.random()<0.5]
    if not A: continue
    Eh=sum(R[i]*h[i] for i in range(m)); Q=[R[i]*h[i]/Eh for i in range(m)]
    alpha=sum(R[i] for i in range(m) if i not in G)
    if alpha>=1: continue
    beta=sum(Q[i] for i in range(m) if i not in G)
    cmin=min(h[i] for i in G); k=max(h[i] for i in G)/cmin
    p=sum(R[i] for i in A); QA=sum(Q[i] for i in A)
    lo=(1-beta)*max(p-alpha,0)/(k*(1-alpha)); hi=(1-beta)*k*p/(1-alpha)+beta
    trials+=1
    if not (lo<=QA<=hi): fails+=1
print("sandwich: trials",trials,"fails",fails)
