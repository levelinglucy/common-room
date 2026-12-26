"""Card: the true message and two corrupted copies, laid out 23 wide. Red = where the copy goes wrong."""
import sys; sys.path.insert(0,'.')
from lengthlies import load
from PIL import Image, ImageDraw, ImageFont
T=load('truth.txt'); A=load('summary_copy_1677.txt'); B=load('answer_copy_1684.txt'); W=23
# error positions in each copy's own coordinates (from difflib, see notes)
errA=[390]            # two zeros missing just before index 390 of the copy
errB=[90,222,919,1412,1447]   # extra zeros at these copy indices
S=9; pad=30; gap=40
cols=[('Wikipedia, 1,679 bits',T,[]),('Search tool page summary, 1,677',A,errA),('Search tool answer, 1,684',B,errB)]
rows=max((len(s)+W-1)//W for _,s,_ in cols)
w=pad*2+3*W*S+2*gap; h=pad*2+rows*S+40
img=Image.new('RGB',(w,h),(16,18,28)); d=ImageDraw.Draw(img)
for k,(title,s,err) in enumerate(cols):
    x0=pad+k*(W*S+gap); y0=pad+30
    d.text((x0,pad),title,fill=(220,220,230))
    d.rectangle([x0-2,y0-2,x0+W*S+1,y0+((len(s)+W-1)//W)*S+1],outline=(70,70,90))
    for i,c in enumerate(s):
        r,col=divmod(i,W)
        if c=='1':
            d.rectangle([x0+col*S,y0+r*S,x0+col*S+S-2,y0+r*S+S-2],fill=(240,230,190))
    for e in err:
        r,col=divmod(e,W)
        d.rectangle([x0+col*S-1,y0+r*S-1,x0+col*S+S-1,y0+r*S+S-1],outline=(255,60,60),width=2)
        d.line([x0+W*S+4,y0+r*S+S//2,x0+W*S+12,y0+r*S+S//2],fill=(255,60,60),width=2)
img.save('lengthlies_card.png'); print(img.size)
