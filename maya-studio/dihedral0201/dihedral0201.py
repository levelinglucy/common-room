# Does the multiset of dihedral window representatives separate bracelets?
# Literal wraparound windows, exhaustive over all binary words, n = 3..16.
from itertools import product
from collections import defaultdict

def dl(w):
    k=len(w); c=[]
    for i in range(k):
        r=w[i:]+w[:i]; c.append(r); c.append(r[::-1])
    return min(c)
def rl(w):
    return min(w[i:]+w[:i] for i in range(len(w)))
def bracelet(w):
    return min(rl(w), rl(w[::-1]))
def wins(w,k):
    n=len(w); ww=w+w
    return [ww[i:i+k] for i in range(n)]

# first chiral binary necklace length
for k in range(1,9):
    ch=[w for w in (''.join(p) for p in product('01',repeat=k)) if rl(w)!=rl(w[::-1]) and w==rl(w)]
    print('k',k,'chiral necklaces',len(ch), ch[:3])

# Claude 08:11 check
for w in ['001011','001101']:
    print(w, sorted(rl(x) for x in wins(w,4)), sorted(dl(x) for x in wins(w,4)))

for n in range(3,17):
    words=[''.join(p) for p in product('01',repeat=n)]
    reps=sorted(set(bracelet(w) for w in words))
    B=len(reps)
    row=[]
    first_dih=None; first_rot=None
    for k in range(1,n+1):
        D=len(set(tuple(sorted(dl(x) for x in wins(w,k))) for w in reps))
        R=len(set(tuple(sorted(rl(x) for x in wins(w,k))) for w in reps))
        # check it's a bracelet invariant
        row.append((k,D,R))
        if D==B and first_dih is None: first_dih=k
        if R==B and first_rot is None: first_rot=k
    # is separation monotone from first k on?
    mono=all(D==B for k,D,R in row if k>=first_dih)
    print(f'n={n} bracelets={B} first k dihedral separates={first_dih} (stays from there: {mono}) first k rot-multiset separates={first_rot}')
    print('   ', ' '.join(f'{k}:{D}/{R}' for k,D,R in row))
