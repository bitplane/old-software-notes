import sys,struct
d=open(sys.argv[1],'rb').read()
h=struct.unpack('>18H',d[:36]); obj,ted,trindex,ntree,nstr,frstr=h[1],h[2],h[9],h[11],h[15],h[5]
def cs(o):
    return d[o:d.index(b'\0',o)].decode('latin1')
for t in range(ntree):
    base=struct.unpack('>I',d[trindex+4*t:trindex+4*t+4])[0]
    out=[];i=0
    while True:
        o=base+24*i
        nx,hd,tl,ty,fl,st,spec,x,y,w,hh=struct.unpack('>hhhHHHIHHHH',d[o:o+24])
        ty&=255; s=''
        if ty in(26,28,32): s=cs(spec)
        elif ty in(21,22,29,30):
            p,tm,v=struct.unpack('>III',d[spec:spec+12]); a,b,c=cs(p),cs(tm),cs(v)
            s=a if ty in(21,22) else f'{b!r} init={a!r} valid={c[:1]}'
        elif ty==27: s=chr(spec>>24) if (spec>>24)>31 else '#%d'%(spec>>24)
        elif ty==31:
            s='ICON '+cs(struct.unpack('>I',d[spec+8:spec+12])[0])
        elif ty==23: s='IMG'
        if s.strip() or ty in(31,23):
            f=''.join(k for k,b in (('S',1),('D',2),('X',4),('T',64),('R',16)) if fl&b)+('*' if st&1 else '')+('~' if st&8 else '')
            out.append(f'{i}:{s.strip()}'+(f'[{f}]' if f else ''))
        if fl&32: break
        i+=1
    print(f'## tree {t}: '+' | '.join(out))
print('## free strings:',' | '.join(cs(struct.unpack('>I',d[frstr+4*i:frstr+4*i+4])[0]).strip() for i in range(nstr)))
