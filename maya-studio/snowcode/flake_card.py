"""Christmas Eve card: two flakes grown from two journeys (words in 5-bit letters, Manchester gamma code).
Outline vs thickness. Decodes each word back from the final crystal's spine thickness alone."""
import sys; sys.path.insert(0,'.'); import numpy as np, matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt
from reiter2 import *; from thick_test import cal, N, GL, R0
H=2; GH=3e-4
def word_bits(w): return [int(c) for ch in w for c in format(ord(ch)-64,'05b')]
def bits_word(b): return ''.join(chr(64+int(''.join(map(str,b[i:i+5])),2)) for i in range(0,len(b),5))
def grow_word(w,tip):
    halves=[]
    for b in word_bits(w): halves+=[1,0] if b else [0,1]
    edges=[R0+H*i for i in range(len(halves)+1)]; T=[tip[e] for e in edges]
    g=lambda t:(lambda k:(GH if halves[k] else GL) if 0<=k<len(halves) else GL)(np.searchsorted(T,t,side='right')-1)
    s,tf,t,xyr=grow2(N=N,gamma=g); x,y,rad=xyr
    sp=(np.abs(y)<0.1)&(x>0); sv=np.zeros(200); sv[np.round(x[sp]).astype(int)]=s[sp]
    d=sv-SV0   # subtract the constant-journey spine (calibration, like the clock): removes the freeze-value drift near the centre
    dec=[1 if d[edges[2*i]]-d[edges[2*i+1]]>d[edges[2*i+1]]-d[edges[2*i+2]] else 0 for i in range(len(halves)//2)]
    return s,xyr,sv,edges,dec
s0,tf0,_,xyr0=grow2(N=N); tip=tip_curve(s0,tf0,xyr0)
_sp=(np.abs(xyr0[1])<0.1)&(xyr0[0]>0); SV0=np.zeros(200); SV0[np.round(xyr0[0][_sp]).astype(int)]=s0[_sp]
W=['BOOP','MAYA']; R={w:grow_word(w,tip) for w in W}
for w in W:
    s,xyr,sv,e,dec=R[w]; print(w,'->',bits_word(dec),'| frozen',int((s>=1).sum()))
fa=R[W[0]][0]>=1; fb=R[W[1]][0]>=1
print('outline cells differing:',int((fa^fb).sum()),'of',int((fa|fb).sum()))
fig,axs=plt.subplots(2,3,figsize=(12,8),facecolor='#0b1020')
for row,w in enumerate(W):
    s,(x,y,rad),sv,e,dec=R[w]; fr=s>=1; m=rad[fr].max()*1.04; ms=(330/m)**2*0.55
    for ax in axs[row,:2]:
        ax.set_facecolor('#0b1020'); ax.set_xlim(-m,m); ax.set_ylim(-m,m); ax.set_aspect('equal'); ax.axis('off')
    axs[row,0].scatter(x[fr],y[fr],c='white',s=ms,marker='h',linewidths=0)
    axs[row,0].set_title('what the eye sees: the outline',color='w',fontsize=9)
    th=s[fr]-1; axs[row,1].scatter(x[fr],y[fr],c=th,cmap='cividis',s=ms,marker='h',linewidths=0)
    axs[row,1].set_title('what the ice kept: thickness',color='w',fontsize=9)
    ax=axs[row,2]; ax.set_facecolor('#0b1020'); r=np.arange(e[0],e[-1]+1)
    dd=sv-SV0; ax.plot(r,dd[r],color='#9cc3ff'); [ax.axvspan(e[2*i],e[2*i+1],color='#ffd27a',alpha=0.08) for i in range(len(dec))]; ax.tick_params(colors='w'); [sp.set_color('#555') for sp in ax.spines.values()]
    for i,b in enumerate(dec): ax.text((e[2*i]+e[2*i+2])/2, ax.get_ylim()[1] if False else dd[e[2*i]], str(b),color='#ffd27a',fontsize=7,ha='center',va='bottom')
    ax.set_xlabel('distance along one arm (cells)',color='w',fontsize=8); ax.set_ylabel('extra stored water vs a calm journey',color='w',fontsize=8)
    ax.set_title(f'read back from the spine: {bits_word(dec)}',color='w',fontsize=9)
fig.suptitle('Two snowflakes, two journeys. The outline scrambles the journey; the thickness keeps it.',color='w',fontsize=12)
plt.tight_layout(); plt.savefig('snowcode_card.png',dpi=110,facecolor='#0b1020')
