"""Check, box by box: v2(D)>0  <=>  folded det even  <=>  full L singular mod 2.
Unweighted boxes only.
import itertools
from boxes import v2_order, singular_mod2, v2
n=0;bad=[]
for d,top in ((2,14),(3,10),(4,5)):
    for s in itertools.combinations_with_replacement(range(1,top+1),d):
        vd,det=v2_order(list(s)); sg=singular_mod2(list(s))
        n+=1
        if not ((vd>0)==(det%2==0)==sg): bad.append(s)
print(n,'boxes; mismatches:',bad)
