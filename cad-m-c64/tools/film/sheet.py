"sheet.py SCENE STEP : small contact sheet of a raw scene, one frame every STEP seconds"
import sys,struct,zlib; import numpy as np; from PIL import Image
n,st=sys.argv[1],float(sys.argv[2]); P=np.array(eval(open('pal.txt').read())[:16],np.uint8); f=open('raw/%s.raw'%n,'rb'); fr=[]
while (h:=f.read(4)) and len(h)==4: fr.append(f.read(struct.unpack('<I',h)[0]))
t=[P[np.frombuffer(zlib.decompress(z),np.uint8).reshape(232,368)] for z in fr[::int(st*30)] if z]; c=5
while len(t)%c: t.append(t[0]*0)
Image.fromarray(np.vstack([np.hstack(t[i:i+c]) for i in range(0,len(t),c)])).save('shots/sheet.png'); print(len(fr)/30)
