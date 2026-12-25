"""distinct.py FILM OUT.png FROM TO ... - every different picture between the given seconds, so that nothing shown for a single frame is missed"""
import subprocess,sys
import numpy as np
from PIL import Image,ImageDraw
F,O,*S=sys.argv[1:]; out=[]
for a,b in zip(S[::2],S[1::2]):
    p=subprocess.Popen(['ffmpeg','-loglevel','error','-ss',a,'-t',str(float(b)-float(a)),'-i',F,'-vf','scale=480:270','-f','rawvideo','-pix_fmt','rgb24','-'],stdout=subprocess.PIPE); last=None; n=0
    while len(q:=p.stdout.read(480*270*3))==480*270*3:
        x=np.frombuffer(q,np.uint8).reshape(270,480,3)
        if last is None or (abs(x.astype(int)-last)>60).sum()>400: out.append((float(a)+n/30,x)); last=x.astype(int)
        n+=1
c=6; s=Image.new('RGB',(480*c,284*-(-len(out)//c))); d=ImageDraw.Draw(s)
for i,(t,x) in enumerate(out): s.paste(Image.fromarray(x),(i%c*480,i//c*284)); d.text((i%c*480+4,i//c*284+271),f'{t:.2f}',fill='yellow')
s.save(O); print(len(out),s.size)
