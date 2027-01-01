# sheet2.py OUT DIR NAME...: a contact sheet of DIR/NAME.png
import sys
from PIL import Image,ImageDraw
out,d,names=sys.argv[1],sys.argv[2],sys.argv[3:]
cols=5; W,H=320,240
im=Image.new('RGB',(cols*W,((len(names)+cols-1)//cols)*(H+14)),(60,60,60)); dr=ImageDraw.Draw(im)
for i,n in enumerate(names):
    x,y=(i%cols)*W,(i//cols)*(H+14)
    im.paste(Image.open(f'{d}/{n}.png').convert('RGB').resize((W,H),1),(x,y+14)); dr.text((x+3,y+1),n,fill=(255,255,255))
im.save(out)
