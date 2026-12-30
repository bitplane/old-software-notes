import numpy as np,sys,os
from PIL import Image
W=os.path.expanduser(os.environ.get('WORK','~/work/athena-ii')); out=sys.argv[1]; L=[]
for a in sys.argv[2:]:
    c,_,f=a.partition('@'); t=np.load(f'{W}/takes/{c}.npz'); s=t['seq']; L.append(255-np.unpackbits(t['imgs'][s[min(len(s)-1,int(float(f or 1)*len(s)))]],axis=1)*255)
k=3; r=-(-len(L)//k); M=np.full((r*406,k*646),128,np.uint8)
for i,a in enumerate(L): M[i//k*406:i//k*406+400,i%k*646:i%k*646+640]=a
Image.fromarray(M).save(f'{W}/shots/{out}.png')
