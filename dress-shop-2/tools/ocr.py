import sys, pickle, os
import numpy as np
from PIL import Image
W=os.path.expanduser('~/work/dress-shop-2')
def cells(im):
    a=np.asarray(im.convert('RGB')).astype(np.int32)
    v=(a[:,:,0]<<16)|(a[:,:,1]<<8)|a[:,:,2]
    cw=v.shape[1]//80; ch=v.shape[0]//25
    def cell(c,r):
        k=v[r*ch:(r+1)*ch, c*cw:c*cw+8]
        u,n=np.unique(k,return_counts=True)
        if len(u)==1: return None
        m=(k!=u[n.argmax()])
        if m.sum()>64: m=~m
        return np.packbits(m).tobytes()
    return cell
def build(png):
    im=Image.open(png).crop((192,184,192+720,584)); m={}; cell=cells(im)
    s=''.join(chr(c) for c in range(33,127))
    for i,ch in enumerate(s):
        r,c=(9,i) if i<47 else (10,i-47)
        k=cell(c,r); assert k, ch
        m[k]=ch
    pickle.dump(m,open(W+'/glyphs.pkl','wb'))
_m=None
def text(im):
    global _m
    if _m is None: _m=pickle.load(open(W+'/glyphs.pkl','rb'))
    cell=cells(im); rows=[]
    for r in range(25):
        s=''
        for c in range(80):
            k=cell(c,r)
            s+=' ' if k is None else _m.get(k,' ')
        rows.append(s.rstrip())
    return rows
if __name__=='__main__':
    if sys.argv[1]=='build': build(sys.argv[2])
    else: print('\n'.join(l for l in text(Image.open(sys.argv[1])) if l.strip()))
