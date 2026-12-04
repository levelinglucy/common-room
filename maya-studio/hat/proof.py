# Exact check: hat counts per metatile obey the substitution matrix; char poly; closed forms.
from fractions import Fraction
import itertools
# children of each metatile type (from hat.py metatiles(): child lists x RULES types)
types = ['H','P','H','P','H','P','F','F','F','H','P','H','P','H','F','F','H','F','H','P','H','F','P','H','F','F','P','T','F']
kids = {'H':[0,9,16,27,26,6,1,8,10,15],'P':[7,2,3,4,28],'F':[21,20,22,23,24,25],'T':[11]}
order='HTPF'
M=[[sum(1 for c in kids[r] if types[c]==s) for s in order] for r in order]
print('substitution rows (H,T,P,F children of H,T,P,F):',M)
# hats at level 1: unreflected u, reflected r
u={'H':3,'T':1,'P':2,'F':2}; r={'H':1,'T':0,'P':0,'F':0}
print('H-children == unreflected hats:', all(M[i][0]==u[t] for i,t in enumerate(order)))
import sympy as sp
x=sp.symbols('x'); print('char poly:', sp.factor(sp.Matrix(M).charpoly(x).as_expr()))
def counts(L):
    U=[u[t] for t in order]; R=[r[t] for t in order]
    out=[]
    for _ in range(L):
        out.append((U[:],R[:]))
        U=[sum(M[i][j]*U[j] for j in range(4)) for i in range(4)]
        R=[sum(M[i][j]*R[j] for j in range(4)) for i in range(4)]
    return out
C=counts(12)
F=[0,1]
while len(F)<40: F.append(F[-1]+F[-2])
ok1=all(C[k][0][0]+C[k][1][0]==F[2*k+3]**2 for k in range(12))
alt=lambda n: sum((-1)**(n-j)*F[2*j+1]**2 for j in range(n+1))
ok2=all(C[k][1][0]==alt(k) for k in range(12))
ok3=all(C[k+1][1][i]==C[k][0][i] for k in range(11) for i in range(4))
print('H total = F(2k+1)^2 (k=1..12):',ok1,' H reflected = A156089:',ok2,' r_{k+1}=u_k all types:',ok3)
print([C[k][0][0]+C[k][1][0] for k in range(12)])
print([C[k][1][0] for k in range(12)])
