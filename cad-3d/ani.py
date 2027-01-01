"""ani.py [-v] FILE... - reads an animation of CAD-3D 1.0: flat triangles in screen dots. -v lists them.
A picture is a zero byte and its triangles; FF ends the file. A triangle is the byte 3, a byte with sides (high half) and colour (low half),
then 16-bit numbers: 8 with wires (way of drawing 0), 10 otherwise (top and bottom line, then four corners x, y)."""
import sys,struct
def read(d):
    screen,mode=struct.unpack('>2H',d[:4]); pal=struct.unpack('>16H',d[4:36]); n=8 if mode==0 else 10
    o=36; pics=[]
    while d[o]!=0xff:
        if d[o]==0: pics.append([]); o+=1; continue
        if d[o]!=3: raise ValueError(f'byte {d[o]:02x} at {o}')
        w=struct.unpack(f'>{n}h',d[o+2:o+2+2*n]); pics[-1].append((d[o+1]>>4,d[o+1]&15,w)); o+=2+2*n
    if o!=len(d)-1: raise ValueError(f'{len(d)-1-o} bytes after the end')
    return screen,mode,pal,pics
if __name__=='__main__':
    v='-v' in sys.argv
    for f in [a for a in sys.argv[1:] if a!='-v']:
        s,m,p,pics=read(open(f,'rb').read())
        print(f.split('/')[-1],f'screen {s} way {m} pictures {len(pics)} triangles',[len(q) for q in pics],'sides',sorted({t[0] for q in pics for t in q}),'colours',sorted({t[1] for q in pics for t in q}))
        if v:
            for i,q in enumerate(pics):
                for t in q: print(' ',i,*t[:2],*t[2])
