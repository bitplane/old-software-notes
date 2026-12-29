#!/usr/bin/env python3
"""Dump menus, strings, dialogs and accelerators of a resource DLL or EXE.  lan.py FILE"""
import struct,sys
d=open(sys.argv[1],'rb').read()
u16=lambda o:struct.unpack_from('<H',d,o)[0]; u32=lambda o:struct.unpack_from('<I',d,o)[0]
pe=u32(0x3c); ns=u16(pe+6); opt=u16(pe+20); secs=[]
for i in range(ns):
    o=pe+24+opt+40*i; secs.append((u32(o+12),u32(o+8),u32(o+20),u32(o+16)))
def off(rva):
    for va,vs,ro,rs in secs:
        if va<=rva<va+max(vs,rs): return rva-va+ro
    raise ValueError(rva)
root=off(u32(pe+24+96+16))
def entries(o):
    n=u16(o+12)+u16(o+14)
    for i in range(n):
        a,b=u32(o+16+8*i),u32(o+20+8*i)
        if a&0x80000000:
            p=root+(a&0x7fffffff); a=d[p+2:p+2+2*u16(p)].decode('utf-16le')
        yield a,b
def res(t):
    for tid,b in entries(root):
        if tid!=t: continue
        for name,c in entries(root+(b&0x7fffffff)):
            for lang,e in entries(root+(c&0x7fffffff)):
                p=root+e; o=off(u32(p)); yield name,d[o:o+u32(p+4)]
                break
def wz(b,o):
    e=o
    while b[e:e+2]!=b'\0\0': e+=2
    return b[o:e].decode('utf-16le','replace'),e+2
for name,b in res(4):
    print('\n=== MENU',name)
    ver=struct.unpack_from('<H',b,0)[0]; o=4; depth=[0]
    stack=[]; lvl=0; ends=[]
    while o<len(b):
        fl=struct.unpack_from('<H',b,o)[0]; o+=2
        if not fl&0x10: mid=struct.unpack_from('<H',b,o)[0]; o+=2
        else: mid=None
        s,o=wz(b,o)
        print('  '*lvl+(s or '----')+('' if mid is None or not s else f'  [{mid}]'))
        if fl&0x10: ends.append(bool(fl&0x80)); lvl+=1
        elif fl&0x80:
            while ends:
                lvl-=1
                if not ends.pop(): break
strs={}
for name,b in res(6):
    o=0
    for i in range(16):
        if o+2>len(b): break
        n=struct.unpack_from('<H',b,o)[0]; o+=2
        if n: strs[(name-1)*16+i]=b[o:o+2*n].decode('utf-16le','replace'); o+=2*n
print('\n=== STRINGS')
for k in sorted(strs): print(k,strs[k].replace('\n','\\n'))
def szord(b,o):
    w=struct.unpack_from('<H',b,o)[0]
    if w==0xFFFF: return '#%d'%struct.unpack_from('<H',b,o+2)[0],o+4
    return wz(b,o)
print('\n=== DIALOGS')
for name,b in res(5):
    ex=b[:4]==b'\x01\0\xff\xff'
    if ex: style=struct.unpack_from('<I',b,12)[0]; n=struct.unpack_from('<H',b,16)[0]; o=26
    else: style=struct.unpack_from('<I',b,0)[0]; n=struct.unpack_from('<H',b,8)[0]; o=18
    m,o=szord(b,o); c,o=szord(b,o); title,o=wz(b,o)
    if style&0x40:
        o+=6 if ex else 2
        f,o=wz(b,o)
    items=[]
    for i in range(n):
        o=(o+3)&~3
        if ex: iid=struct.unpack_from('<I',b,o+20)[0]; o+=24
        else: iid=struct.unpack_from('<H',b,o+16)[0]; o+=18
        cls,o=szord(b,o); t,o=szord(b,o); extra=struct.unpack_from('<H',b,o)[0]; o+=2+extra
        if t and not t.startswith('#'): items.append(t.replace('\n',' '))
    print(f'DIALOG {name} "{title}": '+' ; '.join(items))
for name,b in res(9):
    print('\n=== ACCEL',name)
    for o in range(0,len(b),8):
        fl,key,cmd=struct.unpack_from('<HHH',b,o)
        print(' ',('Ctrl+' if fl&8 else '')+('Shift+' if fl&4 else '')+('Alt+' if fl&16 else '')+(f'VK_{key:02X}' if fl&1 else chr(key)),cmd)
