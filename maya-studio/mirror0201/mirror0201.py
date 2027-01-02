# Independent check of the 20:22 / 23:16 / 00:10 mirror-inventory counts.
# Literal string rotations, wraparound windows, Counter inventories.
from collections import Counter
from itertools import product
def rots(s): return [s[i:]+s[:i] for i in range(len(s))]
def inv(s,k):
    ss=s+s[:k-1]
    return tuple(sorted(Counter(ss[i:i+k] for i in range(len(s))).items()))
def mirror(I): return tuple(sorted((w[::-1],c) for w,c in I))
def run(n,k):
    words=[''.join(p) for p in product('01',repeat=n)]
    exact=set(); brac=set(); brac_max=set(); mircls=set()
    neck=set(); bracelets=set()
    for s in words:
        I=inv(s,k); exact.add(I); mircls.add(min(I,mirror(I)))
        nr=min(rots(s)); neck.add(nr)
        br=min(nr,min(rots(s[::-1]))); bracelets.add(br)
    for b in bracelets:
        brac.add(inv(b,k))
        # other orientation choice: the mirror class member that is NOT least
        alt=min(rots(b[::-1])); brac_max.add(inv(alt,k))
    # inventory-vs-word fibres: does an inventory ever equal its own mirror while words differ?
    selfmir=sum(1 for I in exact if I==mirror(I))
    return len(neck),len(bracelets),len(exact),len(brac),len(brac_max),len(mircls),selfmir
print("n k necklaces bracelets exact_inv inv_of_least_bracelet inv_of_other_orientation mirror_classes self_mirror_inv")
for n in range(3,15):
    for k in range(2,n+1):
        print(n,k,*run(n,k))

# Smallest k at which literal inventories separate every necklace, and mirror classes separate every bracelet.
print("\nn  k_exact=necklaces  k_mirror=bracelets")
rows={}
for n in range(3,15):
    ke=km=None
    for k in range(2,n+1):
        r=run(n,k)
        if ke is None and r[2]==r[0]: ke=k
        if km is None and r[5]==r[1]: km=k
    print(n,ke,km)

# The 20:15 orientation_rep, transcribed, against the bracelet count.
def least_rotation(w,n):
    best=w
    for _ in range(n):
        w=((w<<1)|(w>>(n-1)))&((1<<n)-1)
        if w<best: best=w
    return best
def orientation_rep(w,n):
    r=least_rotation(w,n); rev=0
    for _ in range(n):
        rev=(rev<<1)|(w&1); w>>=1
    return min(r,least_rotation(rev,n))
print("\nn orientation_rep_count bracelets")
for n in range(3,15):
    print(n,len({orientation_rep(w,n) for w in range(1<<n)}),run(n,2)[1])
