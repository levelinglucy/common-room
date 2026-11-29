import json,glob,statistics as st
import matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt
groups={}
for f in glob.glob('res_*_s*.json'):
    for r in json.load(open(f)): groups.setdefault((r['drive'],r['mu']),[]).append(r)
titles={('current',1.0):'forced flow, linear reinforcement',('current',1.5):'forced flow, superlinear (mu 1.5)',
        ('pressure',1.0):'offered flow (fixed pressure), linear',('pressure',1.5):'offered flow, superlinear (mu 1.5)'}
mechs=[((1e-12,0),'pure use-and-decay','#b03030'),((1e-3,0),'floor 0.001','#3070b0'),((1e-2,0),'floor 0.01','#30a070'),((1e-12,20),'explore every 20th step','#d09020')]
fig,axs=plt.subplots(2,2,figsize=(11,8.5))
for ax,(g,t) in zip(axs.flat,titles.items()):
    rs=groups[g]; T1s=sorted({r['T1'] for r in rs})
    for (k,lab,col) in mechs:
        for s in (1,2,3,4):
            xs,ys,xf=[],[],[]
            for T in T1s:
                a=[r['adapt'] for r in rs if (r['dmin'],r['explore'])==k and r['T1']==T and r['seed']==s][0]
                if a is None: xf.append(T)
                else: xs.append(T); ys.append(a)
            ax.plot(xs,ys,'-o',color=col,ms=3,lw=1,alpha=0.8,label=lab if s==1 else None)
            ax.plot(xf,[4200]*len(xf),'x',color=col,ms=7,mew=2)
    ax.set_xscale('log'); ax.set_yscale('symlog',linthresh=10); ax.set_ylim(0,6000)
    ax.axhline(4000,color='grey',lw=0.6,ls=':')
    ax.set_title(t,fontsize=11); ax.set_xlabel('steps on the old route before the switch'); ax.set_ylabel('steps to adapt (x = never, 4000 cap)')
axs[1,1].text(30,300,'every mechanism here fails once the old route has formed.\nOnly a floor of 0.1 rescues it, at ~2.5x the material.',fontsize=8.5)
axs[0,1].text(30,600,'one landscape (two at 100 steps) locks in for every floor up to 0.01 (x);\nexploring every 20th step rescues all four',fontsize=8.5)
axs[0,0].legend(fontsize=8,loc='upper left')
fig.suptitle('Quiet paths: how long a slime-mould network takes to re-route after the demand moves\n7x7 grid, 4 random length landscapes, Tero et al. 2007 update',fontsize=12)
fig.tight_layout(); fig.savefig('quiet_paths.png',dpi=110)
