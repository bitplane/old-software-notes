"""sheet.py TAKE OUT.png [MARK...] - the screen just after each mark (or those named), 5 in a row"""
import json,pickle,zlib,sys,bisect
import numpy as np
from PIL import Image,ImageDraw
n,o,*M=sys.argv[1:]; j=json.load(open(f'rec/t{n}.json')); F=pickle.load(open(f'rec/t{n}.pkl','rb')); T=[t for t,_ in F]
m=[q for q in j['marks'] if (q[0] in M if M else not q[0].endswith(('.start','.cut','.end')))]; C=5 if len(m)>6 else 2; w=384 if C==5 else 640; h=w*3//4
S=Image.new('L',(C*(w+6),-(-len(m)//C)*(h+18)),90); d=ImageDraw.Draw(S)
for i,(k,t) in enumerate(m): a=np.frombuffer(zlib.decompress(F[max(0,bisect.bisect_right(T,t+.25)-1)][1]),np.uint8).reshape(480,640); x,y=i%C*(w+6),i//C*(h+18); S.paste(Image.fromarray(a).resize((w,h),Image.LANCZOS),(x,y+15)); d.text((x+3,y+2),f'{k} {t:.1f}',fill=255)
S.save(o); print(S.size)
