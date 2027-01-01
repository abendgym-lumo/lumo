import sys
from PIL import Image, ImageChops
# zus.py ZIEL BREITE bilder… : Bilder untereinander, leerer Rand rechts weg, bei über 2000 px Höhe in zwei Spalten
L=[Image.open(f).convert('RGB') for f in sys.argv[3:]]
def knapp(i):
    b=ImageChops.difference(i,Image.new('RGB',i.size,'#fff')).getbbox();return i.crop((0,0,min(i.width,b[2]+6),min(i.height,b[3]+6))) if b else i
L=[knapp(i) for i in L];H=sum(i.height for i in L);sp=1
if H>1900:sp=2
col=[[] for _ in range(sp)];h=[0]*sp
for i in L:
    k=h.index(min(h));col[k].append(i);h[k]+=i.height+8
w=[max([i.width for i in c] or [1])+10 for c in col];o=Image.new('RGB',(sum(w),max(h)),'#fff');x=0
for c,b in zip(col,w):
    y=0
    for i in c:o.paste(i,(x,y));y+=i.height+8
    x+=b
f=min(1,2000/o.width,2000/o.height);o=o.resize((int(o.width*f),int(o.height*f)));o.save(sys.argv[1]);print(sys.argv[1],o.size)
