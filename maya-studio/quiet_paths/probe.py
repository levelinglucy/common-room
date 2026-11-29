import quiet, numpy as np
quiet.DRIVE='pressure'; quiet.DP=25.0
# lock-in probe: what does the network do after the switch, and which floor rescues it?
for seed in (1,2,3,4):
    out=[]
    for dmin in (1e-12,0.03,0.1,0.2,0.3):
        r=quiet.run(1.5,dmin,400,0,seed)
        out.append(f"fl{dmin:g}:{r['adapt']}(cost{r['cost1']:.1f},fresh{r['cost_fresh']:.1f})")
    print(seed,' '.join(out))
# end state after switch for pure, seed 1
Dc,_=quiet.init(1)
for k in range(400): Dc,_=quiet.step(Dc,quiet.A,quiet.C,1.5,1e-12)
c0=(Dc*quiet.LEN).sum()
for k in range(4000): Dc,R=quiet.step(Dc,quiet.B,quiet.D_,1.5,1e-12)
print('pure seed1: cost before switch %.2f, after 4000 B->D steps %.3g, R %.3g'%(c0,(Dc*quiet.LEN).sum(),R))
