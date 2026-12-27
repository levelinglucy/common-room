import sys; sys.argv=['x']
import mpmath as mp
mp.mp.dps=50
from gen1223 import kern
from tilt1222 import share
def g(R,H=3):
    O,D=kern(R,H); X=len(O)
    q=lambda x: mp.mpf(1)-mp.mpf(len([d for d in (-1,1) if -H<=x+d<=H]))/3
    A=mp.zeros(X);B=mp.zeros(X)
    for xi in range(X):
        x=xi-H; al=[d for d in (-1,1) if -H<=x+d<=H]
        for j in range(R):
            for d in al: 
                if j%2: B[xi,xi+d]+=q(x)**j/3
                else: A[xi,xi+d]+=q(x)**j/3
    I=mp.eye(X); U=mp.inverse(I-B)*A; M=B+A*U; C=A+B
    r=max(abs(e) for e in mp.eig(M)[0]); c=max(abs(e) for e in mp.eig(C)[0])
    return r,c, 1/mp.log(r/c**2)
for R in [2,3,4,8,16]:
    r,c,s=g(R); print(R, mp.nstr(r,15), mp.nstr(c*c,15), "scale K ~", mp.nstr(s,6))
print([round(share(K,2,3),7) for K in (1,2,4,8,12)])
