#!/usr/bin/env python3
"""aii.py FILE.AII... - list what is in an Athena II 1.80 drawing (see ../format.md). Python 3, no dependencies."""
import struct,sys
NAMES={1:'line',2:'circle',4:'point',6:'arc',8:'ellipse',9:'elliptical arc'}
def parse(b):
    p=0; out=[]
    while p+72<=len(b):
        t=struct.unpack_from('>H',b,p)[0]
        if t==99: break
        layer,style,width=struct.unpack_from('>IHH',b,p+2)
        d=struct.unpack_from('>6d',b,p+12); n=72; text=None
        if t in (3,10):                          # fill, B-spline: 72-byte record followed by (x,y) doubles
            k=struct.unpack_from('>H',b,p+(14 if t==10 else 12))[0]+1; n=72+16*k   # spline: +14, +12 can be larger
            pts=[struct.unpack_from('>2d',b,p+72+16*i) for i in range(k)]
            out.append(dict(type=t,name='fill' if t==3 else 'spline',layer=layer,style=style,width=width,values=d,text=None,off=p,size=n,
                            points=pts,pattern=struct.unpack_from('>H',b,p+18)[0])); p+=n; continue
        if t not in NAMES:                       # text: 72-byte record followed by the string and a NUL
            e=b.find(b'\0',p+72); s=b[p+72:e]
            if not (s and all(32<=c<127 for c in s)): raise ValueError('unknown entity type %d at offset %d'%(t,p))
            text=s.decode('ascii'); n=e+1-p
        out.append(dict(type=t,name=NAMES.get(t,'text'),layer=layer,style=style,width=width,values=d,text=text,off=p,size=n)); p+=n
        if text is not None: out[-1]['textgeo']=tuple(struct.unpack_from('>d',b,out[-1]['off']+o)[0] for o in (14,22,30,38))
    if b[p:p+2]!=b'\0\x63': raise ValueError('no end word at offset %d'%p)
    return out,p
if __name__=='__main__':
    for f in sys.argv[1:]:
        b=open(f,'rb').read(); recs,p=parse(b)
        print('%s: %d bytes, %d entities, end word at %d, %d bytes of settings'%(f.split('/')[-1],len(b),len(recs),p,len(b)-p-2))
        for r in recs:
            v=r['values']; k=r['name']
            if k in ('fill','spline'): s=('pattern %d '%r['pattern'] if k=='fill' else '')+' '.join('(%g,%g)'%q for q in r['points'])
            elif k=='line': s='(%g,%g)-(%g,%g)'%v[:4]
            elif k=='point': s='(%g,%g)'%v[:2]
            elif k=='text': s='%r at (%g,%g) height %g angle %g'%((r['text'],)+r['textgeo'])
            else: s='centre (%g,%g) radii %g,%g angles %g..%g'%v
            ly=r['layer']>>16
            print('  type %d %s style=%d width=%d layer=%s %s'%(r['type'],k,r['style'],r['width'],'row %s col %s'%(chr(65+ly//16),chr(65+ly%16)),s))
