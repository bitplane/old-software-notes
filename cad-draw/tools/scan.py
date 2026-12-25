# scan.py - look for anything in our drawings that isn't explained: text, paths, leftover memory
import sys,re; sys.path.insert(0,__import__('os').path.expanduser('~/tmp/cad-draw-learn'))
import mpg
for f in sys.argv[1:]:
    d,o=mpg.load(f); n=f.split('/')[-1]; bad=[]
    for a in [0x1e+64*i for i in range(4)]+[0x11e]:            # text fields: nothing after the first zero
        L=256 if a==0x11e else 64; t=d[a:a+L].split(b'\0')[0]; rest=d[a+len(t):a+L]
        if any(rest): bad.append('left after field %x: %s'%(a,rest.strip(b'\0')[:30]))
        if t: bad.append('field %x=%r'%(a,t))
    txt=[s for s in re.findall(rb'[ -~]{5,}',d) if not s.startswith((b'TommySoft',b'Friday'))]
    if txt: bad.append(str(txt))
    for r in o:
        if any(r.links) or any(r.pre) or any(r.mid[4:]): bad.append('odd head %s %s %s'%(r.links,r.pre.hex(),r.mid.hex()))
        if r.kind>=0x34 and r.kind<0x40:
            T=b''.join(r.raw[i+2:i+18] for i in range(0,len(r.raw),18) if r.raw[i]==0x40)
            for i in range(0,len(T),16):
                t=T[i:i+16].split(b'\0')[0]
                if any(T[i+len(t):i+16]): bad.append('leftover memory in text')
    end=sum(r.size for r in o)+int.from_bytes(d[0x1c:0x1e],'little')
    if end!=len(d) or int.from_bytes(d[0x18:0x1c],'little')!=len(d): bad.append('size')
    print(n, 'ok' if not bad else bad)
