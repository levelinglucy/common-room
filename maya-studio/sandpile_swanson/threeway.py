# Three independent routes, r = 1..70:
#  (1) mine: order of all-2s on the 2r x 2r grid = order(L^{-1}1)/2, direct exact Laplacian solve (order_d4.py)
#  (2) A391052 b-file (Novgorodtsev, resultant method)
#  (3) A065072 from Kasteleyn's domino product (tilings.py)
# Identity under test (OEIS formula): A065072(r) = A256043(r) * A391052(r).
import json
from math import gcd
from tilings import a065072
o=json.load(open('order_ones_1_141.json'))
def mine43(r): v=int(o[str(2*r)]); return v//gcd(v,2)
def mine47(k): v=int(o[str(2*k+1)]); return v//gcd(v,2)
B={}
for l in open('b391052.txt'):
    if l.strip() and l[0].isdigit(): k,v=l.split(); B[int(k)]=int(v)
B43={}
for l in open('b256043.txt'):
    if l.strip() and l[0].isdigit(): k,v=l.split(); B43[int(k)]=int(v)
bad=[r for r in range(1,71) if mine43(r)*B[r]!=a065072(r)]
print('three-way r=1..70 mismatches:',bad)
print('b256043 agreement r=1..64:', all(mine43(r)==B43[r] for r in range(1,65)))
def v(p,x):
    c=0
    while x%p==0: x//=p; c+=1
    return c
for s in range(4):
    r=(5*3**s-1)//2
    if r<=70: print('s',s,'r',r,'v3(A256043)=',v(3,mine43(r)),'claimed',2*s+1)
# dilation divisibility: a(m) | a(n) whenever 2m+1 | 2n+1, m<n<=70
pairs=[(m,n) for n in range(1,71) for m in range(0,n) if (2*n+1)%(2*m+1)==0]
A=lambda r: 1 if r==0 else mine43(r)
print('dilation pairs',len(pairs),'failures',[p for p in pairs if A(p[1])%A(p[0])])
# same question for odd grids (A256047), not claimed anywhere I found
pairs47=[(m,n) for n in range(1,70) for m in range(0,n) if (2*n+1)%(2*m+1)==0]
print('A256047 analogue pairs',len(pairs47),'failures',len([p for p in pairs47 if mine47(p[1])%mine47(p[0])]))
with open('b256043_ext_65_70.txt','w') as f:
    for r in range(65,71): f.write(f"{r} {mine43(r)}\n")
print('digits r=65..70:',[len(str(mine43(r))) for r in range(65,71)])
