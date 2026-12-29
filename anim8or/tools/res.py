# list the menus, dialogs and strings of a PE file:  python3 -I res.py file.exe
import struct, sys
d=open(sys.argv[1],'rb').read()
u16=lambda o:struct.unpack_from('<H',d,o)[0]; u32=lambda o:struct.unpack_from('<I',d,o)[0]
pe=u32(0x3c); ns=u16(pe+6); opt=pe+24; so=opt+u16(pe+20)
secs=[struct.unpack_from('<8sIIII',d,so+40*i) for i in range(ns)]
def off(rva):
    for n,vs,va,rs,rp in secs:
        if va<=rva<va+max(vs,rs): return rva-va+rp
rsrc=off(u32(opt+96+16))
def entries(o):
    n=u16(o+12)+u16(o+14)
    for i in range(n):
        a,b=struct.unpack_from('<II',d,o+16+8*i); yield a,b
def leaves(o,path=()):
    for a,b in entries(o):
        name=a
        if a&0x80000000:
            p=rsrc+(a&0x7fffffff); name=d[p+2:p+2+2*u16(p)].decode('utf-16le')
        if b&0x80000000: yield from leaves(rsrc+(b&0x7fffffff),path+(name,))
        else: yield path+(name,), off(u32(rsrc+b)), u32(rsrc+b+4)
def wstr(o):
    if u16(o)==0xffff: return '#%d'%u16(o+2), o+4
    e=o
    while u16(e): e+=2
    return d[o:e].decode('utf-16le','replace'), e+2
for path,o,size in leaves(rsrc):
    t=path[0]
    if t==4:
        print('== MENU',path[1]); p=o+4+u16(o+2); end=o+size
        def items(p,depth):
            while p<end:
                f=u16(p); p+=2
                if f&0x10: s,p=wstr(p); print('  '*depth+s+' >'); p=items(p,depth+1)
                else:
                    i=u16(p); s,p=wstr(p+2); print('  '*depth+(s.replace('\t','  [')+(']' if '\t' in s else '') if s else '---')+('' if not s else '  (%d)'%i))
                if f&0x80: return p
            return p
        items(p,1)
    elif t==5:
        ex=u16(o+2)==0xffff
        if ex: style=u32(o+12); n=u16(o+16); p=o+26
        else: style=u32(o); n=u16(o+8); p=o+18
        _,p=wstr(p); _,p=wstr(p); title,p=wstr(p)
        if style&0x40: p+=2; p+= 4 if ex else 0; _,p=wstr(p)
        out=[]
        for i in range(n):
            p=(p+3)&~3
            if ex: st=u32(p+8); cid=u32(p+20); p+=24
            else: st=u32(p); cid=u16(p+16); p+=18
            cls,p=wstr(p); txt,p=wstr(p); ex_=u16(p); p+=2+ex_
            cl={'#128':'btn','#129':'edit','#130':'static','#131':'list','#133':'combo','#132':'scroll'}.get(cls,cls)
            if cl=='btn': cl={0:'button',1:'button',2:'check',3:'check',4:'radio',7:'group',9:'radio'}.get(st&15,'button')
            out.append('%s:%s'%(cl,txt) if not txt.startswith('#') else cl)
        print('== DIALOG',path[1],repr(title),'|',', '.join(out))
    elif t==6:
        p=o
        for i in range(16):
            L=u16(p); p+=2
            if L: print('STR',(path[1]-1)*16+i, repr(d[p:p+2*L].decode('utf-16le','replace')))
            p+=2*L
