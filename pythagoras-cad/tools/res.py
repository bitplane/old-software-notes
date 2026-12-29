# res.py EXE menu|dialog|string : print the Windows resources of a PE file
import struct,sys
d=open(sys.argv[1],'rb').read(); want=sys.argv[2]
pe=struct.unpack_from('<I',d,0x3c)[0]; n=struct.unpack_from('<H',d,pe+6)[0]; osz=struct.unpack_from('<H',d,pe+20)[0]
secs=[struct.unpack_from('<8sIIII',d,pe+24+osz+40*i) for i in range(n)]
def off(rva):
    for _,vs,va,rs,rp in secs:
        if va<=rva<va+max(vs,rs): return rp+rva-va
rs=[s for s in secs if s[0].startswith(b'.rsrc')][0]; base=rs[4]
def ent(o):
    a,b=struct.unpack_from('<HH',d,base+o+12)
    for i in range(a+b):
        nm,v=struct.unpack_from('<II',d,base+o+16+8*i); yield nm&0x7fffffff,v
def leaves(o):
    for nm,v in ent(o):
        if v&0x80000000:
            for x in leaves(v&0x7fffffff): yield (nm,)+x
        else:
            rva,sz=struct.unpack_from('<II',d,base+v); yield (nm,d[off(rva):off(rva)+sz])
def wz(b,p):
    s=''
    while True:
        c=struct.unpack_from('<H',b,p)[0]; p+=2
        if not c: return s,p
        s+=chr(c)
def menu(b):
    p=4
    def items(p,depth):
        while p<len(b):
            f=struct.unpack_from('<H',b,p)[0]; p+=2; i=None
            if not f&0x10: i=struct.unpack_from('<H',b,p)[0]; p+=2
            s,p=wz(b,p)
            print('  '*depth+(s.replace('\t',' [')+(']' if '\t' in s else '') or '---')+('' if i is None or not s else f'  #{i}'))
            if f&0x10: p=items(p,depth+1)
            if f&0x80: return p
        return p
    items(p,0)
def szord(b,p):
    v=struct.unpack_from('<H',b,p)[0]
    if v==0xffff: return f'#{struct.unpack_from("<H",b,p+2)[0]}',p+4
    return wz(b,p)
def dialog(b):
    ex=b[:4]==b'\x01\x00\xff\xff'
    st=struct.unpack_from('<I',b,12 if ex else 0)[0]; c=struct.unpack_from('<H',b,16 if ex else 8)[0]; p=26 if ex else 18
    _,p=szord(b,p); _,p=szord(b,p); t,p=wz(b,p)
    if st&0x40:
        p+=6 if ex else 2; _,p=wz(b,p)
    out=[]
    for i in range(c):
        p=(p+3)&~3; p+=24 if ex else 18
        cl,p=szord(b,p); s,p=szord(b,p); e=struct.unpack_from('<H',b,p)[0]; p+=2+e
        if s and not s.startswith('#'): out.append(s.replace('\n',' '))
        elif cl in('#129',): out.append('[edit]')
        elif cl in('#133','#131'): out.append('[list]')
    print(f'"{t}": '+' | '.join(out))
T={'menu':4,'dialog':5,'string':6}[want]
for leaf in leaves(0):
    if leaf[0]!=T: continue
    name,b=leaf[1],leaf[-1]
    if want=='menu': print(f'== MENU {name}'); menu(b)
    elif want=='dialog':
        print(name,end=' '); dialog(b)
    else:
        p=0
        for i in range(16):
            l=struct.unpack_from('<H',b,p)[0]; p+=2
            if l: print((name-1)*16+i, b[p:p+2*l].decode('utf-16le').replace('\n','\\n'))
            p+=2*l
