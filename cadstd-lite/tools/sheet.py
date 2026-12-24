# sheet.py OUT W A B C.. : puts shots side by side, W per row
import sys
from PIL import Image
out,w=sys.argv[1],int(sys.argv[2]); I=[Image.open(f'shots/{n}.png').convert('RGB') for n in sys.argv[3:]]
rows=[I[i:i+w] for i in range(0,len(I),w)]
W=max(sum(i.width+4 for i in r) for r in rows); H=sum(max(i.height for i in r)+4 for r in rows)
o=Image.new('RGB',(W,H),(255,0,255)); y=0
for r in rows:
    x=0
    for i in r: o.paste(i,(x,y)); x+=i.width+4
    y+=max(i.height for i in r)+4
o.save(f'shots/{out}.png')
