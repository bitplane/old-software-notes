# grid.py COLS NAMES... - put shots side by side into shots/m.png
import sys
from PIL import Image
S='/tmp/ocad-learn/shots/'
c=int(sys.argv[1]); a=[Image.open(S+n+'.png').convert('RGB') for n in sys.argv[2:]]
w=max(i.width for i in a)+4; rows=[a[i:i+c] for i in range(0,len(a),c)]; hs=[max(i.height for i in r)+4 for r in rows]
W=Image.new('RGB',(w*c,sum(hs)),'red'); y=0
for r,h in zip(rows,hs):
    for k,i in enumerate(r): W.paste(i,(k*w,y))
    y+=h
W.save(S+'m.png'); print(W.size)
