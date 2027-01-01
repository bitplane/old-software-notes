#!/usr/bin/env python3
"""aii.py FILE.AII... - list what is in an Athena II 1.80 drawing (see ../format.md). Python 3, no dependencies."""
import struct,sys
NAMES={1:'line',2:'circle',4:'point',5:'part',6:'arc',8:'ellipse',9:'elliptical arc'}
def parse(b):
    p=0; out=[]; inpart=False
    while p+72<=len(b):
        t=struct.unpack_from('>H',b,p)[0]
        if t==99: break
        layer,style,width=struct.unpack_from('>IHH',b,p+2)
        d=struct.unpack_from('>6d',b,p+12); n=72; text=None
        if t in (3,10):                          # fill, B-spline: 72-byte record followed by (x,y) doubles
            k=struct.unpack_from('>H',b,p+(14 if t==10 else 12))[0]+1; n=72+16*k   # spline: +14, +12 can be larger
            pts=[struct.unpack_from('>2d',b,p+72+16*i) for i in range(k)]
            out.append(dict(type=t,name='fill' if t==3 else 'spline',layer=layer,style=style,width=width,values=d,text=None,off=p,size=n,
                            points=pts,pattern=struct.unpack_from('>H',b,p+18)[0],interior=struct.unpack_from('>H',b,p+16)[0],
                            opaque=struct.unpack_from('>H',b,p+20)[0],border=struct.unpack_from('>H',b,p+22)[0])); p+=n; continue
        if t==5:                                 # part: a begin record, the part's entities, an end record
            inpart=not inpart
            out.append(dict(type=5,name='part' if inpart else 'end of part',layer=layer,style=style,width=width,values=d,text=None,off=p,size=72)); p+=72; continue
        if t not in NAMES:                       # text: 72-byte record followed by the string and a NUL
            e=b.find(b'\0',p+72); s=b[p+72:e]
            if not (s and all(32<=c<127 for c in s)): raise ValueError('unknown entity type %d at offset %d'%(t,p))
            text=s.decode('ascii'); n=e+1-p
        out.append(dict(type=t,name=NAMES.get(t,'text'),layer=layer,style=style,width=width,values=d,text=text,off=p,size=n)); p+=n
        if text is not None: out[-1]['textgeo']=tuple(struct.unpack_from('>d',b,out[-1]['off']+o)[0] for o in (14,22,30,38))
    if b[p:p+2]!=b'\0\x63': raise ValueError('no end word at offset %d'%p)
    return out,p

def settings(b,p):
    """the 304 bytes after the end word (format.md); the first 70 are left-over memory"""
    t=b[p+2:]
    if len(t)!=304: return None
    def layers(o): return [chr(65+r)+chr(65+c) for r in range(16) for c in range(16) if struct.unpack_from('>H',t,o+2*r)[0]>>c&1]
    d=lambda o: struct.unpack_from('>d',t,o)[0]
    w=lambda o: struct.unpack_from('>H',t,o)[0]
    return dict(display_text=bool(w(70)&0x10),centre_lines=bool(w(70)&2),current_layer=chr(65+w(138)//16)+chr(65+w(138)%16),
                current_style=w(140),current_width=w(142),selected=layers(74),hidden=[x for x in (chr(65+r)+chr(65+c) for r in range(16) for c in range(16)) if x not in layers(106)],
                text_size=d(148),arrow_size=d(156),magnification=d(164),offset=(d(172),d(180)),grid=(d(188),d(196)),aspect=d(284),
                units=t[292:].split(b'\0')[0].decode('latin-1'))
if __name__=='__main__':
    for f in sys.argv[1:]:
        b=open(f,'rb').read(); recs,p=parse(b)
        print('%s: %d bytes, %d entities, end word at %d, %d bytes of settings'%(f.split('/')[-1],len(b),len(recs),p,len(b)-p-2))
        for r in recs:
            v=r['values']; k=r['name']
            if k=='fill': k='fill' if r['interior']==2 else 'hatch fill'
            if k in ('fill','hatch fill','spline'): s=('pattern %d%s%s '%(r['pattern'],' opaque' if r['opaque'] else '',' border' if r['border'] else '') if k!='spline' else '')+' '.join('(%g,%g)'%q for q in r['points'])
            elif k=='line': s='(%g,%g)-(%g,%g)'%v[:4]
            elif k=='part': s='at (%g,%g)'%v[:2]
            elif k=='end of part': s=''
            elif k=='point': s='(%g,%g)'%v[:2]
            elif k=='text': s='%r at (%g,%g) height %g angle %g'%((r['text'],)+r['textgeo'])
            else: s='centre (%g,%g) radii %g,%g angles %g..%g'%v
            ly=r['layer']>>16
            print('  type %d %s style=%d width=%d layer=%s %s'%(r['type'],k,r['style'],r['width'],'row %s col %s'%(chr(65+ly//16),chr(65+ly%16)),s))
        st=settings(b,p)
        if st: print('  settings: current layer %(current_layer)s style %(current_style)d width %(current_width)d, display text %(display_text)s, centre lines %(centre_lines)s, units %(units)s, text %(text_size)g, arrow %(arrow_size)g, magnification %(magnification).4g, grid %(grid)s, selected layers %(selected)s, hidden %(hidden)s'%st)
