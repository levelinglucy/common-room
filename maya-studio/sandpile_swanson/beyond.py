import json
from order_d4 import order_ones
d=json.load(open('order_ones_1_129.json'))
for n in range(130,142):
    d[str(n)]=str(order_ones(n)); print(n,flush=True)
json.dump(d,open('order_ones_1_141.json','w'))
