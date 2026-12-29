import struct,sys
d=open(sys.argv[1],'rb').read()
pe=struct.unpack_from('<I',d,0x3c)[0]; n=struct.unpack_from('<H',d,pe+6)[0]; opt=struct.unpack_from('<H',d,pe+20)[0]
rsrc_rva=struct.unpack_from('<I',d,pe+24+96+16)[0]
secs=[struct.unpack_from('<8sIIII',d,pe+24+opt+40*i) for i in range(n)]
def off(r):
    for nm,vs,va,rs,rp in secs:
        if va<=r<va+max(vs,rs): return r-va+rp
base=off(rsrc_rva)
def ents(o):
    nn,ni=struct.unpack_from('<HH',d,base+o+12)
    for i in range(nn+ni):
        a,b=struct.unpack_from('<II',d,base+o+16+8*i)
        if a&0x80000000:
            p=base+(a&0x7fffffff); a=d[p+2:p+2+2*struct.unpack_from('<H',d,p)[0]].decode('utf-16le')
        yield a,b
def walk(o,path):
    for k,v in ents(o):
        if v&0x80000000: yield from walk(v&0x7fffffff,path+[k])
        else:
            rva,sz=struct.unpack_from('<II',d,base+v); yield path+[k],d[off(rva):off(rva)+sz]
def wsz(b,p):
    e=p
    while b[e:e+2]!=b'\0\0': e+=2
    return b[p:e].decode('utf-16le'),e+2
def menu(b):
    out=[];p=4
    def lvl(depth):
        nonlocal p
        while True:
            fl=struct.unpack_from('<H',b,p)[0];p+=2;mid=''
            if not fl&0x10: mid=struct.unpack_from('<H',b,p)[0];p+=2
            s,p=wsz(b,p)
            out.append('  '*depth+(s.replace('\t',' <tab> ') if s else '---')+('' if fl&0x10 or not s else f'  [{mid}]')+(' (grayed)' if fl&3 else '')+(' (checked)' if fl&8 else ''))
            if fl&0x10: lvl(depth+1)
            if fl&0x80: return
    lvl(0); return out
def sz_or(b,p):
    v=struct.unpack_from('<H',b,p)[0]
    if v==0xffff: return struct.unpack_from('<H',b,p+2)[0],p+4
    return wsz(b,p)
CLS={128:'btn',129:'edit',130:'static',131:'list',132:'scroll',133:'combo'}
def dialog(b):
    ex=struct.unpack_from('<HH',b,0)==(1,0xffff)
    if ex: style=struct.unpack_from('<I',b,12)[0]; cnt=struct.unpack_from('<H',b,16)[0]; p=26
    else: style=struct.unpack_from('<I',b,0)[0]; cnt=struct.unpack_from('<H',b,8)[0]; p=18
    _,p=sz_or(b,p); _,p=sz_or(b,p); title,p=sz_or(b,p)
    if style&0x40:
        p+=6 if ex else 2; _,p=wsz(b,p)
    out=[f'"{title}"']
    for i in range(cnt):
        p=(p+3)&~3
        if ex: st=struct.unpack_from('<I',b,p+8)[0]; cid=struct.unpack_from('<I',b,p+20)[0]; p+=24
        else: st=struct.unpack_from('<I',b,p)[0]; cid=struct.unpack_from('<H',b,p+16)[0]; p+=18
        cls,p=sz_or(b,p); t,p=sz_or(b,p)
        extra=struct.unpack_from('<H',b,p)[0]; p+=2+extra
        c=CLS.get(cls,cls)
        if c=='btn': c={0:'button',1:'button',2:'check',3:'check',4:'radio',7:'group',9:'radio'}.get(st&15,'button')
        out.append(f'  {c} {cid} {t!r}')
    return out
for path,b in walk(0,[]):
    t,name=path[0],path[1]
    if t==4: print(f'== MENU {name}'); print('\n'.join(menu(b)))
    elif t==5:
        print(f'== DIALOG {name} ','\n'.join(dialog(b)))
    elif t==6:
        p=0;j=0
        while p<len(b):
            l=struct.unpack_from('<H',b,p)[0];p+=2
            if l: print(f'STR {(name-1)*16+j}: {b[p:p+2*l].decode("utf-16le")!r}')
            p+=2*l;j+=1
    elif t==9:
        for i in range(0,len(b),8):
            fl,key,cmd=struct.unpack_from('<HHH',b,i); print(f'ACCEL flags={fl:x} key={key} cmd={cmd}')
    elif t==241:
        c=struct.unpack_from('<H',b,6)[0]; print('TOOLBAR', name, list(struct.unpack_from('<%dH'%c,b,8)))
    else: pass
