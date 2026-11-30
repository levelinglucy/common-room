import json, matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt
ex=[json.loads(l) for l in open('ex.jsonl')]; rs=[json.loads(l) for l in open('rs.jsonl')]
fig,ax=plt.subplots(1,2,figsize=(11,4.6))
cols={1.25:'tab:blue',1.5:'tab:green',2.0:'tab:orange',3.0:'tab:red'}
for r in ex: ax[0].scatter(r['pred'],r['obs'],color=cols[r['mu']],s=40,label=f"mu={r['mu']:g}")
h,l=ax[0].get_legend_handles_labels(); u=dict(zip(l,h)); ax[0].legend(u.values(),u.keys())
ax[0].plot([20,28],[20,28],'k--',lw=1); ax[0].set_xlabel('predicted edge: shortest route length / h_max'); ax[0].set_ylabel('observed pressure where the network survives')
ax[0].set_title('When can a route exist at all? (16 runs)')
for r in rs:
    if r['seed']!=1: continue
    k=[x[0] for x in r['rows']]; g=[x[2] for x in r['rows']]
    ax[1].plot([10**x for x in k],g,'o-',ms=3,label=f"mu={r['mu']:g}, DP={r['DP']:g}")
ax[1].set_xscale('log'); ax[1].axvline(1,color='k',ls='--',lw=1)
ax[1].set_xlabel('floor / lone-edge bound d*'); ax[1].set_ylabel('material after 3000 steps / floor material')
ax[1].set_title('Restarting from an all-floor grid (landscape 1)'); ax[1].legend(fontsize=7)
plt.tight_layout(); plt.savefig('threshold.png',dpi=110)
