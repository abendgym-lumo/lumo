# PDF-Seiten als Übersichtsbild: python3 pdfz.py KURZ [KURZ …]  (nach pu.js pdf KURZ), Ausgabe /tmp/pu/pdz_KURZ.png
import glob,subprocess,sys,os
from PIL import Image
for k in sys.argv[1:]:
    for f in glob.glob(f'/tmp/pu/pd_{k}-*.png'): os.remove(f)
    subprocess.run(['pdftoppm','-r','84','-png',f'/tmp/pu/{k}.pdf',f'/tmp/pu/pd_{k}'],check=True)
    L=[Image.open(f).convert('RGB') for f in sorted(glob.glob(f'/tmp/pu/pd_{k}-*.png'))]
    sp=3;w,h=L[0].size;z=(len(L)+sp-1)//sp
    o=Image.new('RGB',((w+8)*sp,(h+8)*z),'#888')
    for i,m in enumerate(L):o.paste(m,((i%sp)*(w+8),(i//sp)*(h+8)))
    o.save(f'/tmp/pu/pdz_{k}.png');print(k,len(L),'Seiten',o.size)
