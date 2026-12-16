import numpy as np, sys, json
from gs import *
c=N//2
tag=sys.argv[1]
flips={'base':None,'n1':(c+4,c-3),'n2':(c-9,c+9),'n3':(c,c)}
U,V=seed(flips[tag])
for t in range(2000,50001,2000):
    step(U,V,2000); np.save(f'snap_{tag}_{t}.npy',V.astype(np.float32))
print(tag,'done',spots(V))
