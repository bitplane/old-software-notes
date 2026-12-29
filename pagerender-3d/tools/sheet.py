# sheet.py out name... : several shots on one picture
import sys,subprocess
from PIL import Image,ImageDraw
o=sys.argv[1]; ns=sys.argv[2:]
cols=3 if len(ns)>4 else 2; rows=(len(ns)+cols-1)//cols
S=Image.new('RGB',(cols*430,rows*345),'white'); d=ImageDraw.Draw(S)
for i,n in enumerate(ns):
    im=Image.open(f'amiga/shots/{n}.png').crop((82,43,936,728)).resize((427,342))
    x,y=(i%cols)*430,(i//cols)*345; S.paste(im,(x,y)); d.text((x+200,y+5),n,fill='black')
S.save(o)
