"""look.py FILM OUT.png COLUMNS TIME... - frames of the film at these seconds, side by side; TIME may be LINE+SECONDS"""
import sys,subprocess,io,os
sys.path.insert(0,os.path.expanduser('~/tmp/pc-dogs-film/film')); import plan,stills
from PIL import Image,ImageDraw
f,o,c,*T=sys.argv[1:]; c=int(c); w=1920//c; h=w*9//16; tl,v,_=stills.whole_film()
def sec(q): return float(q) if '+' not in q else stills.when(v,q.split('+')[0],float(q.split('+')[1]))
S=Image.new('RGB',(c*w,-(-len(T)//c)*(h+16)),(90,90,90)); d=ImageDraw.Draw(S)
for i,q in enumerate(T):
    b=subprocess.run(['ffmpeg','-loglevel','error','-ss',f'{sec(q):.2f}','-i',f,'-frames:v','1','-f','image2pipe','-c:v','png','-'],capture_output=True).stdout; x,y=i%c*w,i//c*(h+16); S.paste(Image.open(io.BytesIO(b)).resize((w-4,h),Image.LANCZOS),(x,y+14)); d.text((x+3,y+1),f'{q} {sec(q):.1f}',fill=(255,255,255))
S.save(o)
