#!/usr/bin/env python3
"""readcad.py FILE.CAD... - header and records of a CAD project .CAD file, with the checksum (see ../format.md)."""
import struct,sys
FILL={0:'no fill',1:'black',2:'white',4:'pattern'}
LINE={1:'solid',3:'dotted',4:'dash-dot',5:'dashed'}
TYPES={198:'text, turned',199:'text',200:'group',201:'path',202:'word group',300:'screen file','-201':'vertices',-201:'vertices',-5:'circle',-7:'arc',-8:'rounded rectangle'}
def read(path):
    d=open(path,'rb').read()
    if len(d)<92 or (len(d)-92)%36: raise ValueError(f'{path}: {len(d)} bytes, not 92+36*n')
    o=range(92,len(d),36)
    total=sum(sum(struct.unpack('>6I',d[i:i+24])) for i in o)&0xffffffff
    h={'din':d[0x4a],'portrait':d[0x4b]==0xff,
       'scale':(1+struct.unpack('>I',d[0x44:0x48])[0]/2**31)*2**d[0x49],
       'checksum':struct.unpack('>I',d[88:92])[0],'computed':total}
    recs=[]
    for i in o:
        k,x1,y1,x2,y2,a,b=struct.unpack('>5i2H',d[i:i+24]); t=d[i+24:i+36]
        r=dict(type=k,box=tuple(v/1e5 for v in (x1,y1,x2,y2)),a=a,b=b,tail=t)
        if k in (198,199):
            n=next((j for j,c in enumerate(t) if c in (1,3)),12)
            r.update(text=t[:n].decode('atari-st' if False else 'latin-1'),size=(b>>6)&63,
                     bold=bool(b&0x2000),italic=bool(b&0x8000),draft=bool(b&0x4000),underline=bool(a&1),outline=bool(a&2))
        else:
            r.update(fill=FILL.get((a>>1)&7,f'fill {(a>>1)&7}'),outline=bool(a&1),pattern=(a>>4)&63,transparent=bool(a&0x2000),
                     black=bool(a&0x1000),line=LINE.get((b>>3)&7,f'type {(b>>3)&7}'),pen=((b>>7)&7)+1,
                     arrow1=bool(b&0x1000),arrow2=bool(b&0x2000),rays=bool(b&0x4000) and k==-7,
                     count=struct.unpack('>I',t[:4])[0],angles=tuple(v/10 for v in struct.unpack('>2I',t[:8])) if k in(-5,-7) else None,
                     point=struct.unpack('>I',t[4:8])[0]==999)
        recs.append(r)
    return h,recs
def describe(r):
    k=r['type']; s=f"{TYPES.get(k,'?'):17s} " + '({:g},{:g})-({:g},{:g})'.format(*r['box'])
    if k in (198,199):
        st=[n for n in ('bold','italic','draft','underline','outline') if r[n]]
        return s+f"  {r['text']!r} size {r['size']}"+(' '+' '.join(st) if st else '')
    if k in (-201,200,202): return s+(f"  {r['count']} records" if k!=-201 else '')
    s+=f"  {r['line']} pen {r['pen']}, {r['fill']}"+(f" {r['pattern']}" if r['fill']=='pattern' else '')
    s+=('' if r['outline'] else ', no outline')+(', transparent' if r['transparent'] else '')+('' if r['black'] else ', white')
    s+=(', arrow at start' if r['arrow1'] else '')+(', arrow at end' if r['arrow2'] else '')+(', radius rays' if r['rays'] else '')
    if r['angles']: s+='  {:g} to {:g} degrees'.format(*r['angles'])
    return s+(', point' if r['point'] else '')
if __name__=='__main__':
    for p in sys.argv[1:]:
        h,recs=read(p)
        ok='ok' if h['checksum']==h['computed'] else 'ok in the low 30 bits' if (h['checksum']-h['computed'])%(1<<30)==0 else 'BAD'
        print(f"{p.split('/')[-1]}: A{h['din']} {'portrait' if h['portrait'] else 'landscape'}, scale 1:{h['scale']:g}, {len(recs)} records, checksum {ok}")
        for r in recs[:12]: print('  '+describe(r))
        if len(recs)>12: print(f'  ... {len(recs)-12} more')
