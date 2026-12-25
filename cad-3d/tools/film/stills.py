"""stills.py FILM - on the machine with the emulator: one picture from the middle of every piece of the voice, in sheets final/s0.png ..., in order"""
import json,subprocess,sys,os
from PIL import Image,ImageDraw,ImageFont
V=json.load(open('timeline.json')); F=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf',22); P=[(l,t+(b-a)*.75) for l,a,b,t in V['voice']]+[('end',V['length']-5.5),('card',V['length']-2)]; k=0
for i in range(0,len(P),28):
    s=Image.new('RGB',(4*644,7*392),(60,60,60)); d=ImageDraw.Draw(s)
    for j,(l,t) in enumerate(P[i:i+28]):
        b=subprocess.run(['ffmpeg','-loglevel','error','-ss',f'{t:.2f}','-i',sys.argv[1],'-frames:v','1','-vf','scale=640:360','-f','rawvideo','-pix_fmt','rgb24','-'],capture_output=True).stdout
        x,y=j%4*644,j//4*392; s.paste(Image.frombytes('RGB',(640,360),b),(x,y)); d.text((x+4,y+362),'%s %d:%04.1f'%(l,*divmod(t,60)),font=F,fill='white')
    s.save(f'final/s{k}.png'); k+=1
print(k)
