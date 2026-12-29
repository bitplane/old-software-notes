# sheet.py OUT name... : put shots/NAME.png side by side, two to a row
import sys
from PIL import Image, ImageDraw
import os
W=os.environ.get('W',os.path.expanduser('~/tmp/oldcad-box/oc-learn-ai-cad'))+'/shots/'
n=sys.argv[2:]; s=Image.new('RGB',(1280,400*((len(n)+1)//2)),'red')
for i,v in enumerate(n):
    s.paste(Image.open(W+v+'.png').convert('RGB'),((i%2)*640,(i//2)*400)); ImageDraw.Draw(s).text(((i%2)*640+2,(i//2)*400+385),v,fill='yellow')
s.save(W+sys.argv[1]+'.png')
