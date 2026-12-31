import sys,os
from PIL import Image,ImageDraw
o=sys.argv[1]; f=sys.argv[2:]; n=5
s=Image.new('RGB',(n*384,-(-len(f)//n)*240),'blue')
for i,p in enumerate(f):
    im=Image.open(p).convert('L').crop((0,56,640,428)).point(lambda v:255 if v>30 else 0).resize((380,221),Image.LANCZOS).point(lambda v:min(255,v*3)).convert('RGB'); s.paste(im,(i%n*384,i//n*240+14)); ImageDraw.Draw(s).text((i%n*384+3,i//n*240+1),os.path.basename(p)[:-4],fill='yellow')
s.convert('P',palette=Image.ADAPTIVE,colors=16).save(o)
