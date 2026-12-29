#!/usr/bin/env python3
# res.py FILE.exe - print menus, dialogs, string tables and accelerators of a PE file
import struct,sys
d=open(sys.argv[1],'rb').read()
pe=struct.unpack_from('<I',d,0x3c)[0]
ns=struct.unpack_from('<H',d,pe+6)[0]; opt=struct.unpack_from('<H',d,pe+20)[0]
secs=[struct.unpack_from('<8sIIII',d,pe+24+opt+40*i) for i in range(ns)]
def off(rva):
    for n,vs,va,rs,rp in secs:
        if va<=rva<va+max(vs,rs): return rva-va+rp
base=off(struct.unpack_from('<I',d,pe+24+96+16)[0])
def entries(o):
    nn,ni=struct.unpack_from('<HH',d,base+o+12)
    for i in range(nn+ni):
        a,b=struct.unpack_from('<II',d,base+o+16+8*i)
        yield a&0x7fffffff, b&0x7fffffff, b>>31
def walk(o,path=()):
    for n,c,isdir in entries(o):
        if isdir: yield from walk(c,path+(n,))
        else:
            rva,sz=struct.unpack_from('<II',d,base+c)
            yield path+(n,), d[off(rva):off(rva)+sz]
def wz(b,p):
    s=''
    while True:
        c=struct.unpack_from('<H',b,p)[0]; p+=2
        if not c: return s,p
        s+=chr(c)
def menu(b):
    p=4
    def items(p,depth):
        while True:
            f=struct.unpack_from('<H',b,p)[0]; p+=2
            i=None
            if not f&0x10: i=struct.unpack_from('<H',b,p)[0]; p+=2
            s,p=wz(b,p)
            print('  '*depth+(s or '---')+('' if i is None else f'  [{i}]'))
            if f&0x10: p=items(p,depth+1)
            if f&0x80: return p
    items(p,0)
def orsz(b,p):
    c=struct.unpack_from('<H',b,p)[0]
    if c==0xffff: return '#%d'%struct.unpack_from('<H',b,p+2)[0],p+4
    return wz(b,p)
def dialog(b):
    ex=b[:4]==b'\x01\x00\xff\xff'
    if ex:
        st=struct.unpack_from('<I',b,12)[0]; n=struct.unpack_from('<H',b,16)[0]; p=26
    else:
        st=struct.unpack_from('<I',b,0)[0]; n=struct.unpack_from('<H',b,8)[0]; p=18
    _,p=orsz(b,p); _,p=orsz(b,p); title,p=orsz(b,p)
    print('  title:',title)
    if st&0x40: p+=6 if ex else 2; _,p=wz(b,p)
    out=[]
    for _ in range(n):
        p=(p+3)&~3
        if ex: style=struct.unpack_from('<I',b,p+8)[0]; cid=struct.unpack_from('<I',b,p+20)[0]; p+=24
        else: style=struct.unpack_from('<I',b,p)[0]; cid=struct.unpack_from('<H',b,p+16)[0]; p+=18
        cls,p=orsz(b,p); t,p=orsz(b,p)
        e=struct.unpack_from('<H',b,p)[0]; p+=2+e
        cls={'#128':'button','#129':'edit','#130':'text','#131':'list','#133':'combo','#132':'scroll'}.get(cls,cls)
        out.append(f'{cls}:{t!r}[{cid}]'+('' if style&0x10000000 else '(hidden)'))
    print('  '+'; '.join(out))
for path,b in walk(0):
    t=path[0]
    if t==4: print('MENU',path[1]); menu(b)
    elif t==5: print('DIALOG',path[1]); dialog(b)
    elif t==6:
        p=0
        for k in range(16):
            L=struct.unpack_from('<H',b,p)[0]; p+=2
            if L: print('STR',(path[1]-1)*16+k, repr(b[p:p+2*L].decode('utf-16le')))
            p+=2*L
    elif t==9:
        for k in range(len(b)//8):
            f,key,i=struct.unpack_from('<HHH',b,8*k); print('ACCEL',f,key,i)

# Delphi forms (RCDATA "TPF0"): component tree with captions, hints, shortcuts and item lists
def dfm(b):
    p=[4]
    def u(n):
        v=b[p[0]:p[0]+n]; p[0]+=n; return v
    def sstr(): n=u(1)[0]; return u(n).decode('latin1')
    def val():
        t=u(1)[0]
        if t==1:
            l=[]
            while b[p[0]]: l.append(val())
            u(1); return l
        if t==2: return struct.unpack('<b',u(1))[0]
        if t==3: return struct.unpack('<h',u(2))[0]
        if t==4: return struct.unpack('<i',u(4))[0]
        if t==5: u(10); return 'float'
        if t in(6,7): return sstr()
        if t in(8,9): return t==9
        if t in(10,12): return u(struct.unpack('<I',u(4))[0]).decode('latin1') if t==12 else (u(struct.unpack('<I',u(4))[0]) and 'bin')
        if t==11:
            l=[]
            while True:
                s=sstr()
                if not s: return set(l) if l else '[]'
                l.append(s)
        if t==13: return None
        if t==14:
            l=[]
            while b[p[0]]:
                if b[p[0]] in(2,3,4): val()
                u(1); pr={}
                while b[p[0]]: k=sstr(); pr[k]=val()
                u(1); l.append(pr)
            u(1); return l
        if t==15: u(4); return 'single'
        if t==18: return u(2*struct.unpack('<I',u(4))[0]).decode('utf-16le')
        raise ValueError(t)
    def comp(depth):
        if b[p[0]]&0xf0==0xf0:
            f=u(1)[0]
            if f&2: val()
        cls=sstr(); name=sstr(); pr={}
        while b[p[0]]: k=sstr(); pr[k]=val()
        u(1)
        keep={k:v for k,v in pr.items() if k.split('.')[0] in('Caption','Hint','ShortCut','Items','Lines','Text','Filter','Title','DefaultExt','Visible','Enabled','Checked','Strings','Panels','Columns','Tabs','FileName')}
        print('  '*depth+f'{name}:{cls} '+(str(keep) if keep else ''))
        while b[p[0]]: comp(depth+1)
        u(1)
    comp(0)
for path,b in walk(0):
    if path[0]==10 and b[:4]==b'TPF0':
        print('FORM',path[1]); dfm(b)
