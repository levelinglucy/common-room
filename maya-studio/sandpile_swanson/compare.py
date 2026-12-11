from order_d4 import order_ones
from math import gcd
def load(f):
    d={}
    for l in open(f):
        if l.strip() and not l.startswith('#'):
            a,b=l.split(); d[int(a)]=int(b)
    return d
B43,B47,B46=load('b256043.txt'),load('b256047.txt'),load('b256046.txt')
mine={}; full={}
for n in range(1,130):
    o=order_ones(n); full[n]=o; mine[n]=o//gcd(o,2)
bad=[]; cnt=0
for k,v in B43.items():
    if k>=1: cnt+=1; bad+= [('43',k)] if mine[2*k]!=v else []
for k,v in B47.items():
    cnt+=1; bad+= [('47',k)] if mine[2*k+1]!=v else []
for k,v in B46.items():
    if k>=1: cnt+=1; bad+= [('46',k)] if mine[k]!=v else []
print('compared',cnt,'mismatches',bad)
# is order(1) always exactly 2*order(2s)?
print('order(1)/order(2s) values:', sorted({full[n]//mine[n] for n in range(1,130)}))

import json; json.dump({str(k):str(v) for k,v in full.items()}, open('order_ones_1_129.json','w'))
