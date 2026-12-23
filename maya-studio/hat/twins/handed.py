"""Noe 18:23 audit: do any selected twins have the opposite handedness to their anchor?
Compares sign(det A[i]) with sign(det A[tw[i]]) on every saved array, certified anchors only."""
import glob, pickle, numpy as np
dets={}
for L in (7,8):
    d=pickle.load(open(f'anc_L{L}.pkl','rb')); dets[L]=np.sign(np.linalg.det(d['A']))
    print(f'L{L}: {int((dets[L]<0).sum())} of {len(dets[L])} hats have det<0')
tot=0; bad=0; topbad=[]
for f in sorted(glob.glob('tw_L*_r*.npz')):
    L=int(f.split('_L')[1].split('_')[0]); z=np.load(f); D,tw,inner=z['D'],z['tw'],z['inner']
    ok=inner&np.isfinite(D)&(tw>=0); idx=np.where(ok)[0]
    mis=dets[L][idx]!=dets[L][tw[idx]]
    g=idx[np.argmax(D[idx])]
    print(f'{f}: certified {len(idx)}, mismatched handedness {int(mis.sum())}, global max hat twin same hand: {dets[L][g]==dets[L][tw[g]]}')
    tot+=len(idx); bad+=int(mis.sum())
print('total certified anchor-radius pairs',tot,'mismatched',bad)
