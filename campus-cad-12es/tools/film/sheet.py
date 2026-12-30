#!/usr/bin/env python3
# sheet.py OUT [CUE...]: the picture at the end of each line (or cue:offset seconds) from the take
import json,subprocess,sys
from PIL import Image,ImageDraw
W=__file__.rsplit('/',2)[0]+'/'
d=json.load(open(W+'takes/take.json'));m=d['marks'];nx={a[0]:b[1] for a,b in zip(m,m[1:])};st=dict(map(tuple,m))
want=[]
for a in sys.argv[2:] or [x[0] for x in m[:-1]]:
    c,_,o=a.partition(':'); want.append((a,int(st[c]+float(o)*71.47) if o else nx[c]-8))
sel='+'.join('eq(n\\,%d)'%f for _,f in want)
out=subprocess.run(['ffmpeg','-v','error','-i',W+'takes/take.avi','-vf','select=%s'%sel,'-fps_mode','passthrough','-pix_fmt','gray','-f','rawvideo','-'],capture_output=True).stdout
n=len(out)//256000; cols=3 if n>2 else n
S=Image.new('L',(650*cols,415*((n+cols-1)//cols)),128);D=ImageDraw.Draw(S)
order=sorted(range(len(want)),key=lambda i:want[i][1])
for k in range(n):
    im=Image.frombytes('L',(640,400),out[k*256000:(k+1)*256000]);S.paste(im,(650*(k%cols),415*(k//cols)+14));D.text((650*(k%cols),415*(k//cols)),want[order[k]][0],255)
S.save(sys.argv[1])
