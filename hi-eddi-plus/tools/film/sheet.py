# sheet.py OUT.png STEP SEG...  contact sheet straight from the recordings
import sys; from cut import *
from PIL import ImageDraw
out,st,segs=sys.argv[1],float(sys.argv[2]),sys.argv[3:]; ims=[]
for n in segs:
    j=json.load(open(f'{W}/rec/{n}.json')); fr=load(n)
    for k in range(0,len(fr),int(st*30)):
        im=Image.frombytes('RGB',(1920,1080),draw((fr[k],tuple(camat(j['ev'],k/30))))).resize((480,270)); ImageDraw.Draw(im).text((4,4),f'{n} {k/30:.0f}',fill='red',stroke_width=2,stroke_fill='white'); ims.append(im)
c=int(os.environ.get('C',5)); s=Image.new('RGB',(484*c,274*((len(ims)+c-1)//c)))
for i,m in enumerate(ims): s.paste(m,(484*(i%c),274*(i//c)))
s.save(out); print(len(ims))
