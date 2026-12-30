import pickle,zlib,sys
from PIL import Image
import os; W=os.path.expanduser('~/work/home-plan-dos/')
ims=[]
for c in sys.argv[3:]:
    fr,ev=pickle.load(open(W+f'take/{c}.pkl','rb')); n=int(sys.argv[2])
    for k in range(n): ims.append(Image.frombytes('RGB',(640,480),zlib.decompress(fr[min(len(fr)-1,round((k+.999)*len(fr)/n)-1)])))
c=4 if len(ims)>6 else 3; h=(len(ims)+c-1)//c; o=Image.new('RGB',(c*484,h*364))
for i,m in enumerate(ims): o.paste(m.resize((480,360),Image.LANCZOS),(i%c*484,i//c*364))
o.save(W+'shots/'+sys.argv[1])
