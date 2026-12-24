"""verify.py A.pmbc B.iff - are these two saved pictures the same, pixel by pixel? Also prints the size. The IFF reader is here, PMBC comes from the pillow-imagemaster plugin (only read, never changed)"""
import sys,glob,os,struct
sys.dont_write_bytecode=True; sys.path[:0]=[os.path.expanduser('~/src/pillow-imagemaster/src'),os.path.expanduser('~/src/pillow-imagemaster')]
import numpy as np
from PIL import Image
def iff(f):
    d=open(f,'rb').read(); i=12; h=b=None
    while i<len(d)-8:
        k,n=d[i:i+4],struct.unpack('>I',d[i+4:i+8])[0]
        if k==b'BMHD': h=struct.unpack('>HHhhBBBB',d[i+8:i+20])
        if k==b'BODY': b=d[i+8:i+8+n]
        i+=8+n+(n&1)
    w,H,_,_,p,mask,comp,_=h; row=(w+15)//16*2; o=bytearray(); j=0
    if comp:
        while j<len(b) and len(o)<row*p*H:
            c=b[j]; j+=1
            if c<128: o+=b[j:j+c+1]; j+=c+1
            elif c>128: o+=b[j:j+1]*(257-c); j+=1
    else: o=b
    a=np.unpackbits(np.frombuffer(bytes(o[:row*p*H]),np.uint8).reshape(H,p,row),axis=2)[:,:,:w]; r=np.zeros((H,w,3),np.uint8)
    for q in range(24): r[:,:,q//8]|=a[:,q]<<(q%8)
    return r
def load(f):
    if open(f,'rb').read(4)==b'FORM' and open(f,'rb').read(12)[8:]==b'ILBM': return iff(f)
    import importlib; [importlib.import_module(m) for m in('pillow_imagemaster','PIL')]
    return np.asarray(Image.open(f).convert('RGB'))
if __name__=='__main__':
    a,b=map(load,sys.argv[1:3]); print(a.shape,b.shape,'same' if a.shape==b.shape and (a==b).all() else 'different' if a.shape!=b.shape else f'{(a!=b).any(axis=2).sum()} pixels differ, by up to {abs(a.astype(int)-b).max()}')
