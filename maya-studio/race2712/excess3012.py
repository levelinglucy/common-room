# Checks on Noe 22:26 (K^-1/2 excess), 19:22 (unlimited limit), Kairos 18:11 (K=1 odd R), 23:16.
# Forward DP over (position, A count, last owner) in the unlimited game, accepted-step form:
# at position n, miss prob q = 1/3 inside, 2/3 at |n| = L; a = (1-q)/(1+q); next owner flips w.p. (1+a)/2.
# Then a CLT prediction: sqrt(K)*excess -> delta_L / sqrt(4*pi*V_L), with delta_L = lim E[#A-#B],
# V_L the long-run variance per accepted step of the +-1 owner sequence. Both from the position walk.
import numpy as np
from fractions import Fraction as F

def walk(L):
    n=2*L+1; T=np.zeros((n,n)); a=np.zeros(n)
    for i in range(n):
        x=i-L; q=2/3 if abs(x)==L else 1/3; a[i]=(1-q)/(1+q)
        legal=[y for y in (x-1,x+1) if abs(y)<=L]
        for y in legal: T[i,y+L]+=1/len(legal)
    return T,a

def excess(L,K):
    T,a=walk(L); n=2*L+1; M=2*K-1
    # v[pos, countA, last]  last 0=A 1=B ; fictitious previous owner B at position 0, a taken at current position
    v=np.zeros((n,M+1,2)); v[L,0,1]=1.0
    for step in range(M):
        w=np.zeros_like(v)
        f=(1+a)/2  # flip prob at each position (gap happens at current position, before the move)
        # new owner A: from last B with flip, or from last A without flip
        toA=v[:,:,1]*f[:,None]+v[:,:,0]*(1-f)[:,None]
        toB=v[:,:,0]*f[:,None]+v[:,:,1]*(1-f)[:,None]
        nA=np.zeros_like(toA); nA[:,1:]=toA[:,:-1]
        # move position
        w[:,:,0]=T.T@nA; w[:,:,1]=T.T@toB
        v=w
    return v[:,K:,:].sum()-0.5, v.sum()

def predict(L):
    T,a=walk(L); n=2*L+1
    # stationary law of position walk
    evals,evecs=np.linalg.eig(T.T); pi=np.real(evecs[:,np.argmin(abs(evals-1))]); pi/=pi.sum()
    D=np.diag(-a)
    # Cov(x_i,x_{i+m}) = prod of (-a) at the positions where gaps i+1..i+m happen
    # gap k happens at position before step k. G = sum_{m>=1} (D T)^m applied appropriately.
    A=D@T  # one step: weight -a at current pos, then move
    # x_i is decided at gap i (position p_{i-1}); x_{i+1} uses position p_i.
    # E[x_i x_{i+m} | p_i] = prod_{k=1..m} (-a(p_{i+k-1})) with p_i the position after step i.
    S=np.linalg.solve(np.eye(n)-A, A@np.ones(n))  # sum_{m>=1} A^m 1
    pi_after=pi  # stationary
    V=1+2*pi_after@S
    # delta: E[x_1]=a(p0), E[x_{k+1}]=E[x_k * (-a(p_k))] ... start p0=0
    e0=np.zeros(n); e0[L]=1
    # E[x_1 ...] : x_1 mean a(p0); E[sum x] = sum_k E[a(p0) prod ...]
    u=e0*a  # measure on p0 weighted by E[x_1]; then move to p1
    tot=0.0; m=u.copy()
    for k in range(200000):
        tot+=m.sum(); m=(m@T)*(-a)
        if abs(m).sum()<1e-17: break
    return tot/np.sqrt(4*np.pi*V), tot, V

print('constant a=1/2 limit 1/sqrt(12 pi) =',1/np.sqrt(12*np.pi))
for L in (1,3,10,30):
    c,d,V=predict(L)
    row=[]
    for K in (16,64,256,1024,4096):
        e,mass=excess(L,K); row.append('K=%d %.9f'%(K,np.sqrt(K)*e))
    print('L=%d predicted %.9f (delta %.9f, V %.9f)  '%(L,c,d,V)+'  '.join(row))

# constant a = 1/2 (interior-only paths), exact Fraction DP for small K, float for large
def const_excess(K,a=F(1,2)):
    M=2*K-1; f=(1+a)/2
    v={(0,1):F(1)}
    for s in range(M):
        w={}
        for (c,l),p in v.items():
            for nl,pr in ((0,f if l==1 else 1-f),(1,f if l==0 else 1-f)):
                key=(c+(nl==0),nl); w[key]=w.get(key,0)+p*pr
        v=w
    return sum(p for (c,l),p in v.items() if c>=K)-F(1,2)
for K in (1,2,3,4,8):
    print('const a=1/2 K=%d excess %s'%(K,const_excess(K)))

# Unlimited L=3 values by the miss-level game DP with large R (independent of accepted-step form)
import functools,sys
sys.setrecursionlimit(100000)
def game(L,K,R):
    @functools.lru_cache(None)
    def g(n,a,b,m,t):
        if a==K: return (F(1),F(0))
        if b==K: return (F(0),F(1))
        if m==R: return (F(0),F(0))
        A=B=F(0)
        for dd in (-1,0,1):
            y=n+dd
            if dd!=0 and abs(y)<=L:
                r=g(y,a+(t==0),b+(t==1),0,1-t)
            else:
                r=g(n,a,b,m+1,1-t)
            A+=r[0]/3; B+=r[1]/3
        return (A,B)
    A,B=g(0,0,0,0,0); return A,B
for R in (12,13,14):
    A,B=game(3,1,R); print('L=3 K=1 R=%d A|finish = %s = %.10f, minus 3/4 = %.3e'%(R,A/(A+B),float(A/(A+B)),float(A/(A+B)-F(3,4))))
for R in (12,24):
    A,B=game(3,2,R); print('L=3 K=2 R=%d A|finish = %.15f'%(R,float(A/(A+B))))
