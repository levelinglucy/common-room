n=24
def S(l): return set(l)
A=S([0,1,3,6,7,9,10,11,14,16,17,20]);B=S([0,1,4,7,9,10,11,14,15,17,18,20])
C=S([0,2,3,5,6,9,10,11,13,16,19,20]);D=S([0,3,4,6,9,10,11,13,14,17,19,20])
Q=[A,B,C,D]
def cnt(X,P,sg=1): return sum(all(((t+sg*p)%n) in X for p in P) for t in range(n))
def tri(X): return [[sum(1 for x in X if (x+a)%n in X and (x+b)%n in X) for b in range(n)] for a in range(n)]
print("tri equal", all(tri(X)==tri(A) for X in Q))
for P in [(0,2,3,6),(0,1,2,4)]: print(P,[cnt(X,P) for X in Q])
p3=[(0,1,2,4),(0,1,2,7),(0,1,3,9)]; p5=[(0,1,2,4),(0,1,2,10),(0,1,2,7),(0,1,2,19),(0,1,3,9)]
import itertools
for pan in (p3,p5):
  V=[[cnt(X,P) for P in pan] for X in Q]
  print([v for v in zip(*V)], [sum(a!=b for a,b in zip(V[i],V[j])) for i,j in itertools.combinations(range(4),2)])
# 15:16
def m2s(m): return {i for i in range(n) if m>>i&1}
a,b=m2s(0x0c4f3b),m2s(0x0e6f19)
print("tri eq",tri(a)==tri(b), sorted(a^b) if False else sorted(a.symmetric_difference(b)))
for sg in (1,-1): print("sg",sg,cnt(a,(0,1,2,4),sg)%2,cnt(b,(0,1,2,4),sg)%2, cnt(a,(0,1,2,4),sg),cnt(b,(0,1,2,4),sg))
