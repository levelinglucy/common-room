from fractions import Fraction as F
stur=[(n+1)*97//400 - n*97//400 for n in range(400)]
leaps=[i for i,x in enumerate(stur) if x]
gaps=[(leaps[(k+1)%97]-leaps[k])%400 for k in range(97)]
print("gap values", sorted(set(gaps)), "counts", {g:gaps.count(g) for g in set(gaps)})
five=[k for k,g in enumerate(gaps) if g==5]
g2=[(five[(k+1)%len(five)]-five[k])%97 for k in range(len(five))]
print("gaps between 5-gaps (in leap counts)", sorted(set(g2)), {g:g2.count(g) for g in set(g2)})
def cf(fr):
    out=[]
    while True:
        a=fr.numerator//fr.denominator; out.append(a); fr-=a
        if fr==0: return out
        fr=1/fr
print("cf 400/97 =",cf(F(400,97)), " cf 8/33->33/8 =",cf(F(33,8)))
print("first 60 years:", ''.join('L' if x else '.' for x in stur[:60]))
# where gregorian vs sturmian disagree
greg=[1 if (y%4==0 and (y%100!=0 or y%400==0)) else 0 for y in range(400)]
print("years that differ (of 400):", sum(a!=b for a,b in zip(greg,stur)))
