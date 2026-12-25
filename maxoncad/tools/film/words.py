"""words.py - on the emulator machine: a picture at the start of every sentence of the film, with its first words, sheets/words-N.png"""
import json,subprocess,sys
from PIL import Image,ImageDraw
f=sys.argv[1]; J=json.load(open('timeline.json')); L=json.load(open('voice/list.json')); V=J['voice']; w,h=480,270; o=[]
for l,a,b,t in V:
    i,k=l.split('.'); s=L[i][int(k)][0]; n=L[i][int(k)][1]; txt=s[int(len(s)*a/n):int(len(s)*b/n)]
    for q,u in (('',t+.35),('end ',t+b-a-.1)):
        d=subprocess.run(['ffmpeg','-loglevel','error','-ss',f'{u:.3f}','-i',f,'-frames:v','1','-vf',f'scale={w}:{h}:flags=area','-f','rawvideo','-pix_fmt','rgb24','-'],capture_output=True).stdout; m=Image.new('RGB',(w,h+16)); m.paste(Image.frombytes('RGB',(w,h),d),(0,16)); ImageDraw.Draw(m).text((3,2),f'{l} {q}{u:.1f} {txt}'[:78],fill=(255,255,0)); o.append(m)
for s in range(0,len(o),32):
    c=Image.new('RGB',(4*w,8*(h+16)))
    for j,m in enumerate(o[s:s+32]): c.paste(m,(j%4*w,j//4*(h+16)))
    c.save(f'sheets/words-{s//32}.png')
print(len(o))
