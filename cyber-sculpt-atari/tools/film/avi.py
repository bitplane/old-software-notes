"""avi.py - the pictures of Hatari's AVI (each one a PNG) straight from the file, without a video player."""
import io,mmap,re,struct
from PIL import Image
class Avi:
    def __init__(s,path):
        s.f=open(path,'rb'); s.d=mmap.mmap(s.f.fileno(),0,access=mmap.ACCESS_READ); s.at=[]; n=len(s.d); p=0
        while True:
            p=s.d.find(b'00dc',p)
            if p<0: break
            z=struct.unpack('<I',s.d[p+4:p+8])[0]
            if s.d[p+8:p+12]==b'\x89PNG' and p+8+z<=n: s.at.append((p+8,z)); p+=8+z
            else: p+=4
    def __len__(s): return len(s.at)
    def raw(s,i): p,z=s.at[min(max(int(i),0),len(s.at)-1)]; return s.d[p:p+z]
    def __getitem__(s,i): return Image.open(io.BytesIO(s.raw(i))).convert('L')
