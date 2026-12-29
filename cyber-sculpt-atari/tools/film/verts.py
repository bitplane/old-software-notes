"""verts.py FILE.3D2 - each object's points and faces (big-endian; 256 bytes, then objects)"""
import struct,sys
def load(p):
    d=open(p,'rb').read(); n=struct.unpack('>H',d[2:4])[0]; q=256; o={}
    while q<len(d):
        name=d[q:q+9].split(b'\0')[0].decode('latin1'); q+=9
        k=struct.unpack('>H',d[q:q+2])[0]; q+=2; v=[struct.unpack('>3h',d[q+6*i:q+6*i+6]) for i in range(k)]; q+=6*k
        k=struct.unpack('>H',d[q:q+2])[0]; q+=2; f=[(struct.unpack('>3H',d[q+8*i:q+8*i+6]),d[q+8*i+6],d[q+8*i+7]) for i in range(k)]; q+=8*k
        o[name]=(v,f)
    return o
if __name__=='__main__':
    for n,(v,f) in load(sys.argv[1]).items(): print(n,len(v),len(f),sorted(v,key=lambda a:(a[1],a[2]))[-6:],sorted(v,key=lambda a:a[1])[:16],set(a[1] for a in f))
