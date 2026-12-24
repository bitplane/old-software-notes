# pvi.py FILE [all] - prints a .PVI file's records as texts (Python run with -I)
import sys,struct
def load(p):
    d=open(p,'rb').read(); return d,[d[i:i+384] for i in range(0,len(d),384)]
def texts(r): return [r[i*16:i*16+16] for i in range(24)]
def clean(b): return b.split(b'\0')[0].decode('cp437').strip()
def show(p,every=False):
    d,R=load(p); print(p,len(d),'bytes',len(R),'records', d[:14].hex(' '), 'parts',struct.unpack_from('<I',d,14)[0],'details',struct.unpack_from('<I',d,18)[0],'ints',struct.unpack_from('<12I',d,22))
    np,nd,a=struct.unpack_from('<I',d,14)[0],struct.unpack_from('<I',d,18)[0],struct.unpack_from('<I',d,30)[0]
    first=10+2*-(-a//5)
    for i,r in enumerate(R):
        if i<first and not every: continue
        print(f'rec {i}:',' | '.join(f'{j+1}={clean(t)}' for j,t in enumerate(texts(r)) if clean(t)))
if __name__=='__main__': show(sys.argv[1],len(sys.argv)>2)
