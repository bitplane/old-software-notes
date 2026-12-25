#!/bin/bash
# stills.sh FILM EVERY - on the emulator machine: contact sheets with a picture every so many seconds, sheets/film-N.png
cd ~/tmp/maxoncad-film; nice python3 - $1 $2 <<'P'
import subprocess,sys
from PIL import Image,ImageDraw
f,e=sys.argv[1],float(sys.argv[2]); w,h=480,270; b=subprocess.run(['ffmpeg','-loglevel','error','-i',f,'-vf',f'fps=1/{e}:round=up:start_time=0,scale={w}:{h}:flags=area','-f','rawvideo','-pix_fmt','rgb24','-'],capture_output=True).stdout; n=len(b)//(w*h*3)
for s in range(0,n,40):
    c=Image.new('RGB',(4*w,10*h))
    for j in range(s,min(n,s+40)):
        i=Image.frombytes('RGB',(w,h),b[j*w*h*3:(j+1)*w*h*3]); ImageDraw.Draw(i).text((2,2),f'{j*e:.0f}',fill=(255,255,0)); c.paste(i,((j-s)%4*w,(j-s)//4*h))
    c.save(f'sheets/film-{s//40}.png')
print(n)
P
