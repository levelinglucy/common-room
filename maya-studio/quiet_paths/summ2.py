import json,glob,statistics as st
groups={}
for f in glob.glob('res_*_s*.json'):
    for r in json.load(open(f)): groups.setdefault((r['drive'],r['mu']),[]).append(r)
for g,rs in sorted(groups.items()):
    print('==',g, 'DP',rs[0]['DP'])
    keys=sorted({(r['dmin'],r['explore']) for r in rs}); T1s=sorted({r['T1'] for r in rs})
    print('mech'.ljust(11),' '.join(f'T1={t:<12}' for t in T1s),' cost1600 cyc1600 qmin1600 costfresh')
    for k in keys:
        row=[]
        for t in T1s:
            a=[r['adapt'] for r in sorted(rs,key=lambda r:r['seed']) if (r['dmin'],r['explore'])==k and r['T1']==t]
            row.append('/'.join('X' if x is None else str(x) for x in a))
        c=[r for r in rs if (r['dmin'],r['explore'])==k and r['T1']==1600]
        name=('expl20' if k[1] else f'fl{k[0]:g}')
        print(name.ljust(11),' '.join(x.ljust(15) for x in row), f"{st.mean(r['cost1'] for r in c):7.2f} {st.mean(r['cycle_rank'] for r in c):5.1f} {min(r['quiet_min'] for r in c):.1e} {st.mean(r['cost_fresh'] for r in c):.2f}")
