import numpy as np, json
from PIL import Image, ImageDraw, ImageFont
def img(V,col):
    v=np.clip(V/0.4,0,1)
    a=np.zeros(V.shape+(3,))
    for i in range(3): a[...,i]=255*(1-v)*0.07+255*v*col[i]
    return Image.fromarray(a.astype(np.uint8)).resize((384,384),Image.NEAREST)
A=np.load('snap_base_50000.npy'); B=np.load('snap_n2_50000.npy')
W,H=384*3+40,384+60+260
canvas=Image.new('RGB',(W,H),(12,12,16)); d=ImageDraw.Draw(canvas)
try: f=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf',16)
except: f=ImageFont.load_default()
canvas.paste(img(A,(1,.75,.3)),(10,40)); canvas.paste(img(B,(.4,.8,1)),(20+384,40))
ov=np.zeros(A.shape+(3,)); ov[...,0]=np.clip(A/0.4,0,1)*255; ov[...,2]=np.clip(B/0.4,0,1)*255; ov[...,1]=np.minimum(ov[...,0],ov[...,2])
canvas.paste(Image.fromarray(ov.astype(np.uint8)).resize((384,384),Image.NEAREST),(30+768,40))
d.text((10,12),'seed as given, t = 50,000',fill=(230,190,80),font=f)
d.text((20+384,12),'same seed, one pixel nudged by 0.01',fill=(110,200,255),font=f)
d.text((30+768,12),'overlay: white = spot in both',fill=(220,220,220),font=f)
# plot: matched fraction vs time
js=json.load(open('divergence.json'))
x0,y0,pw,ph=60,40+384+40,W-100,190
d.rectangle([x0,y0,x0+pw,y0+ph],outline=(90,90,90))
cols={'n1':(255,140,140),'n2':(110,200,255),'n3':(160,255,160)}
for tag,rows in js.items():
    pts=[(x0+pw*r['t']/50000, y0+ph*(1-r['matched']/max(r['spotsA'],1))) for r in rows]
    d.line(pts,fill=cols[tag],width=2)
yc=y0+ph*(1-8/275); d.line([(x0,yc),(x0+pw,yc)],fill=(120,120,120))
d.text((x0+pw-210,yc-20),'chance (about 8 of 275)',fill=(150,150,150),font=f)
d.text((x0,y0-22),'share of spots still in the same place as the un-nudged run (three nudge sites)',fill=(220,220,220),font=f)
d.text((x0,y0+ph+6),'0',fill=(150,150,150),font=f); d.text((x0+pw-60,y0+ph+6),'t = 50,000',fill=(150,150,150),font=f)
canvas.save('one_pixel.png'); print(canvas.size)
