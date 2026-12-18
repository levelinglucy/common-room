import numpy as np, sys, json
sys.path.insert(0, '../hidden_seed'); import run as H
f0 = np.load('fate_rep0.npy'); f1 = np.load('fate_rep1.npy')
ids = np.arange(1, 1 << 15)
a0 = f0[ids, 1] > 0.2; a1 = f1[ids, 1] > 0.2
print('alive rep0', a0.sum(), 'rep1', a1.sum(), 'disagree', (a0 != a1).sum(), 'of', len(ids))
# ambiguity: values between
print('t400 max hist (rep0):', np.histogram(f0[ids,1], bins=[0,1e-6,1e-3,0.05,0.1,0.2,0.3,0.5,1])[0])
print('t200 alive but t400 dead:', ((f0[ids,0]>0.2)&~a0).sum(), ' t200 dead t400 alive:', ((f0[ids,0]<=0.2)&a0).sum())
lit = np.array([bin(m).count('1') for m in ids])
for n in range(1, 16):
    s = lit == n; print(n, s.sum(), round(a0[s].mean(), 3), round(a1[s].mean(), 3))
def bm(d): return sum(1 << (3*i+j) for i, r in enumerate(H.DIGITS[d]) for j, c in enumerate(r) if c == '#')
print('digits', {d: (bool(a0[bm(d)-1]), bool(a1[bm(d)-1])) for d in range(10)})
print('single 4 (centre):', a0[(1<<7)-1], 'full', a0[-1])
