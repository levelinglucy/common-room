import numpy as np,glob,re,matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt
rows={}
for f in glob.glob('tw_L*_r*.npz'):
    L,r=re.match(r'tw_L(\d)_r([\d.]+)\.npz',f).groups(); z=np.load(f); D=z['D'];i=z['inner']
    rows.setdefault(int(L),[]).append((float(r),D[i].max()))
fig,ax=plt.subplots(figsize=(8,5))
for L,m in [(7,'o'),(8,'s')]:
    x=sorted(rows[L]); ax.plot([a for a,b in x],[b for a,b in x],m+'-',label=f'level-{L} tiling',ms=4,drawstyle='steps-post')
for s in (9.03,22.15,56.9): ax.axvline(s,color='grey',ls=':',lw=1)
ax.set_xscale('log'); ax.set_yscale('log'); ax.set_xlabel('patch radius r (hat widths)'); ax.set_ylabel('farthest nearest-twin distance')
ax.set_title('Hat twins: three steps, at r = 9.0, 22.1, 56.8 (ratios 2.45, 2.57)'); ax.legend(); fig.tight_layout(); fig.savefig('steps.png',dpi=120)
