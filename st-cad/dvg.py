#!/usr/bin/env python3
"""dvg.py FILE... - lists what is in an ST-CAD drawing (.dvg, .ptp) of version 0110. Every byte is shown or named."""
import struct,sys,time
ATARI=dict(zip(range(0xb0,0xc2),'ãõØøœŒÀÃÕ¨´†¶©®™ĳĲ'))|{0x9e:'ß',0xdd:'§',0xe1:'β'}
TYPES={31:('construction line',4),1:('line',4),2:('hatch line',4),3:('circle',3),4:('ellipse',5),5:('arc',5),7:('ellipse arc',7),9:('point',2),11:('dim linear',8),12:('dim diameter',8),13:('dim13',8),14:('dim14',8),15:('dim angle',8),32:('solid',8)}
class R:
    def __init__(s,b): s.b=b; s.p=0
    def take(s,n): q=s.b[s.p:s.p+n]; s.p+=n; assert len(q)==n,'file too short'; return q
    def u8(s): return s.take(1)[0]
    def u16(s): return struct.unpack('>H',s.take(2))[0]
    def u32(s): return struct.unpack('>I',s.take(4))[0]
    def i32(s): return struct.unpack('>i',s.take(4))[0]
    def f(s): return round(struct.unpack('>f',s.take(4))[0],5)
    def z(s):
        e=s.b.index(0,s.p); q=s.b[s.p:e]; s.p=e+1; return ''.join(ATARI.get(c) or bytes([c]).decode('cp437') for c in q)
def obj(r,out,ver=110):
    p=r.p; t=r.u8(); z=r.u16(); lay=r.u8(); fl=r.u8() if ver>=110 else None; pen=r.u8(); st=r.u8(); g=r.u16()
    h=f'@{p} type={t} z={z} layer={lay} flags={fl} pen={pen} style={st} group={g}'
    if t in(6,10):
        x,y=r.f(),r.f(); hh,w=(r.i32()/65536,r.i32()/65536) if ver>=110 else (r.u16(),r.u16()); fo,tu,a,b=r.u16(),r.u16(),struct.unpack('>h',r.take(2))[0],r.u16(); s=r.z()
        out.append(h+f'  {"text" if t==6 else "dim text"} at {x},{y} high={hh:.4f} wide={w:.4f} font={fo} turn={tu/10} slant={-a/10} b={b} {s!r}')
    elif t in TYPES: n,k=TYPES[t]; out.append(h+f'  {n} '+' '.join(str(r.f()) for _ in range(k)))
    else: raise ValueError(f'unknown type {t} at {p}: {r.b[p:p+60].hex()}')
def sym(fn,full):
    """a symbol library: the texts, two numbers, then symbols to the end of the file"""
    r=R(open(fn,'rb').read()); print('==',fn,len(r.b)); m=r.take(14); ver=int(m[10:]); print(m,[r.z() for _ in range(6)])
    a,b=r.u32(),r.u32(); print('times',[time.strftime('%Y-%m-%d %H:%M:%S',time.gmtime(t)) if t else 0 for t in (a,b)]); k=0; kinds={}
    while r.p<len(r.b):
        q=r.p; nm=r.z(); x,y=r.f(),r.f(); n=r.u32(); box=[r.f() for _ in range(4)]; k+=1; out=[]
        for _ in range(n): obj(r,out,ver)
        print(f' @{q} symbol {k} {nm!r} base {x},{y} objects {n} box {box}')
        if full: print('\n'.join('   '+o for o in out))
        for o in out: w=o.split()[1:]; kinds[w[0]]=kinds.get(w[0],0)+1
    print('symbols',k,'kinds',kinds,'left',len(r.b)-r.p)
def scrap(fn):
    """the clipboard file: magic, base point, count, objects"""
    r=R(open(fn,'rb').read()); print('==',fn,len(r.b)); print(r.take(14),'base',r.f(),r.f()); n=r.u32(); out=[]
    for _ in range(n): obj(r,out)
    print('objects',n,''); print('\n'.join(out)); print('left',len(r.b)-r.p,'')
def main(fn):
    if open(fn,'rb').read(10)==b'ST-CAD_SYM': return scrap(fn)
    if open(fn,'rb').read(10)==b'ST-CAD-SYM': return sym(fn,len(open(fn,'rb').read())<5000)
    r=R(open(fn,'rb').read()); print('==',fn,len(r.b)); m=r.take(9); ver=int(m[5:]); print(m,[r.z() for _ in range(6)])
    T=[r.u32() for _ in range(3)]; print('times',[time.strftime('%Y-%m-%d %H:%M:%S',time.gmtime(t)) if t else 0 for t in T]); n=r.u32()
    print('objects',n,'place',r.f(),r.f(),'u32',r.u32(),'sheet',r.f(),r.f(),'format',r.u16(),'landscape',r.u16(),'scale',r.f(),'unit',r.u16(),'12:',r.take(12).hex(' ',2),'nextgroup',r.u16())
    if ver<110: print('older version, stopped'); return
    for i in range(r.u16()): q=r.take(38); print(' layer',i,q[:32].split(b'\0')[0].decode('cp437'),'colour',q[33]+q[32]*256,'style',q[35]+q[34]*256,'tail',q[36:].hex())
    print('set45',r.take(45).hex(' ')); print('pens',[(struct.unpack('>H',q[:2])[0],q[2],q[3]) for q in(r.take(4) for _ in range(16))]); print('set19',r.take(19).hex(' ',1))
    out=[]
    try:
        for _ in range(n): obj(r,out)
    except Exception as e: out.append('!! '+str(e))
    print('\n'.join(out)); print('left',len(r.b)-r.p,r.b[r.p:r.p+80].hex())
for f in sys.argv[1:]: main(f)
