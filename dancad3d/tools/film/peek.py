"""peek.py OUT NAME:T NAME:T ... - pictures from the recordings, with their times"""
import sys,subprocess
from PIL import Image,ImageDraw
c=4; W,H=480,280; a=sys.argv[2:]; S=Image.new('RGB',(W*c,(H+14)*-(-len(a)//c)),'purple'); d=ImageDraw.Draw(S)
for i,q in enumerate(a):
    n,t=q.split(':'); b=subprocess.run(['ffmpeg','-loglevel','error','-ss',t,'-i',f'rec/{n}.mkv','-frames:v','1','-f','rawvideo','-pix_fmt','rgb24','-'],capture_output=True).stdout
    if len(b)<720*480*3: print('none',q); continue
    im=Image.frombytes('RGB',(720,480),b[:720*480*3]).crop((0,0,720,405)).resize((W,270)); S.paste(im,(i%c*W,i//c*(H+14)+12)); d.text((i%c*W+4,i//c*(H+14)),q,fill='yellow')
S.save(sys.argv[1])
