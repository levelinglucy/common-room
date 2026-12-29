# least-squares slope of ln(rho) vs ln(t) over [100, 25600], pooling runs per file group
import math, glob, sys
groups = {
    'symmetric p=0.182 (3 runs x2)': ('out/symB_0.182.txt', 'out/symC_0.182_21.txt', 'out/symC_0.182_22.txt'),
    'symmetric p=0.183 (2 runs x2)': ('out/symC_0.183_21.txt', 'out/symC_0.183_22.txt'),
    'symmetric p=0.184': ('out/symB_0.184.txt',),
    'asymmetric pA=0.397, pF=0.8pA': ('out/asmC_0.397.txt',),
    'asymmetric pA=0.398, pF=0.8pA': ('out/asmC_0.398.txt',),
}
for name, files in groups.items():
    col = 2 if name.startswith('asym') else 1
    acc = {}
    for f in files:
        for line in open(f):
            t, w, fa = line.split()
            v = float(w) if col == 1 else 1 - float(fa)
            acc.setdefault(int(t), []).append(v)
    pts = [(math.log(t), math.log(sum(v) / len(v))) for t, v in acc.items() if 100 <= t <= 25600]
    n = len(pts); mx = sum(x for x, _ in pts) / n; my = sum(y for _, y in pts) / n
    sl = sum((x - mx) * (y - my) for x, y in pts) / sum((x - mx) ** 2 for x, _ in pts)
    print('%-34s slope %.3f  (%d points)' % (name, -sl, n))
