import sys
from PIL import Image, ImageDraw
o=sys.argv[1]; names=sys.argv[2:]
W,H,cols=360,225,3
s=Image.new('L',(W*cols,(H+14)*((len(names)+cols-1)//cols)),160); d=ImageDraw.Draw(s)
for i,f in enumerate(names):
    x,y=(i%cols)*W,(i//cols)*(H+14)
    s.paste(Image.open(f).convert('L').crop((0,0,574,400)).resize((W-4,H),Image.LANCZOS),(x,y+14)); d.text((x+4,y+2),f.split('/')[-1],fill=0)
s.save(o)
