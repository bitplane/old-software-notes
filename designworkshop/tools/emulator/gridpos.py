import sys
from PIL import Image
for f in sys.argv[1:]:
    im=Image.open(f).convert('L'); W,H=im.size; p=im.load()
    x0,x1,y0,y1=72,790,62,735
    cols=[x for x in range(x0,x1) if sum(p[x,y]<235 for y in range(y0,y1))>250]
    rows=[y for y in range(y0,y1) if sum(p[x,y]<235 for x in range(x0,x1))>250]
    print(f,'x',cols,'y',rows)
