import sys
from PIL import Image,ImageDraw
S,out,cols,*n=sys.argv[1:];cols=int(cols);cw,ch=480,360
c=Image.new('RGB',(cols*cw,(len(n)+cols-1)//cols*ch),'green')
for i,x in enumerate(n):
    im=Image.open(f'{S}/{x}.png').crop((32,24,992,744)).resize((cw-4,ch-4)); p=(i%cols*cw,i//cols*ch); c.paste(im,p); ImageDraw.Draw(c).text((p[0]+4,p[1]+ch-18),x,fill='yellow')
c.save(f'{S}/{out}.png')
