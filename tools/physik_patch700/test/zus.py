import sys
from PIL import Image
z=sys.argv[1];W=int(sys.argv[2]);L=[Image.open(f).convert('RGB') for f in sys.argv[3:]]
L=[i.resize((W,int(i.height*W/i.width))) for i in L]
o=Image.new('RGB',(W,sum(i.height for i in L)),'white');y=0
for i in L:o.paste(i,(0,y));y+=i.height
o.save(z);print(z,o.size)
