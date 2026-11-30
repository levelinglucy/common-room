import sys, json
sys.path.insert(0, '/home/sprite/maya-studio/quiet_paths')
import quiet as Q
DP = float(sys.argv[1]); seed = int(sys.argv[2])
Q.DRIVE = 'pressure'; Q.DP = DP
for T1 in (400, 1600):
    for dmin in (1e-12, 1e-6, 1e-3):
        r = Q.run(1.5, dmin, T1, 0, seed)
        print(json.dumps(dict(DP=DP, seed=seed, T1=T1, dmin=dmin, adapt=r['adapt'], cost1=round(r['cost1'], 3), cost_fresh=round(r['cost_fresh'], 3))), flush=True)
