import sys,struct
def res(path):
    d=open(path,'rb').read()
    pe=struct.unpack_from('<I',d,0x3c)[0]; ns=struct.unpack_from('<H',d,pe+6)[0]; ohs=struct.unpack_from('<H',d,pe+20)[0]
    opt=pe+24; dd=opt+96; rva=struct.unpack_from('<I',d,dd+16)[0]
    secs=[struct.unpack_from('<IIII',d,opt+ohs+40*i+8) for i in range(ns)]
    def off(r):
        for vs,va,rs,ro in secs:
            if va<=r<va+max(vs,rs): return r-va+ro
    base=off(rva)
    if base is None: return
    def walk(o,path):
        nn,ni=struct.unpack_from('<HH',d,o+12)
        for i in range(nn+ni):
            n,v=struct.unpack_from('<II',d,o+16+8*i)
            if n&0x80000000:
                p=base+(n&0x7fffffff); l=struct.unpack_from('<H',d,p)[0]; n=d[p+2:p+2+2*l].decode('utf-16le')
            if v&0x80000000: yield from walk(base+(v&0x7fffffff),path+[n])
            else:
                r,s=struct.unpack_from('<II',d,base+v); yield path+[n],d[off(r):off(r)+s]
    yield from walk(base,[])
def wz(b,p):
    s=''
    while True:
        c=struct.unpack_from('<H',b,p)[0]; p+=2
        if not c: return s,p
        s+=chr(c)
def menu(b):
    p=4; out=[]
    def items(p,depth):
        while True:
            f=struct.unpack_from('<H',b,p)[0]; p+=2
            i=None
            if not f&0x10: i=struct.unpack_from('<H',b,p)[0]; p+=2
            s,p=wz(b,p)
            out.append('  '*depth+(s.replace('\t',' | ') or '---')+(f' [{i}]' if i else ''))
            if f&0x10: p=items(p,depth+1)
            if f&0x80: return p
    items(p,0); return out
def dlg(b):
    ex=b[:4]==b'\x01\x00\xff\xff'
    def szord(p):
        v=struct.unpack_from('<H',b,p)[0]
        if v==0xffff: return struct.unpack_from('<H',b,p+2)[0],p+4
        return wz(b,p)
    if ex: style=struct.unpack_from('<I',b,12)[0]; n=struct.unpack_from('<H',b,16)[0]; p=26
    else: style=struct.unpack_from('<I',b,0)[0]; n=struct.unpack_from('<H',b,8)[0]; p=18
    _,p=szord(p); _,p=szord(p); title,p=szord(p)
    if style&0x40:
        p+=6 if ex else 2
        _,p=wz(b,p)
    out=[f'"{title}"']
    cls={0x80:'btn',0x81:'edit',0x82:'static',0x83:'list',0x84:'scroll',0x85:'combo'}
    for i in range(n):
        p=(p+3)&~3
        if ex: st=struct.unpack_from('<I',b,p+8)[0]; cid=struct.unpack_from('<I',b,p+20)[0]; p+=24
        else: st=struct.unpack_from('<I',b,p)[0]; cid=struct.unpack_from('<H',b,p+16)[0]; p+=18
        c,p=szord(p); t,p=szord(p)
        ext=struct.unpack_from('<H',b,p)[0]; p+=2+ext
        k=cls.get(c,str(c).split('.')[-1])
        if k=='btn': k={2:'check',3:'check',4:'radio',7:'group',9:'radio',5:'check',6:'check'}.get(st&0xf,'btn')
        out.append(f'{k}:{t if isinstance(t,str) else "#%s"%t}')
    return out
for f in sys.argv[1:]:
    print('=====',f.rsplit('/',1)[-1])
    for path,b in res(f):
        t,n=path[0],path[1]
        try:
            if t==4: print('MENU',n); print('\n'.join(menu(b)))
            elif t==5: print('DIALOG',n,' ; '.join(x for x in dlg(b) if x not in('static:',)))
            elif t==6:
                p=0
                for i in range(16):
                    l=struct.unpack_from('<H',b,p)[0]; p+=2
                    if l: print('STR',(n-1)*16+i,repr(b[p:p+2*l].decode('utf-16le')))
                    p+=2*l
            elif t==9:
                for i in range(0,len(b),8):
                    fl,key,cmd,_=struct.unpack_from('<HHHH',b,i); print('ACC',('Ctrl+' if fl&8 else '')+('Shift+' if fl&4 else '')+('Alt+' if fl&16 else '')+(chr(key) if 32<key<127 and (key<112 or not fl&1) else 'VK%d'%key),cmd)
            elif t in (241,'TOOLBAR'):
                v,w,h,c=struct.unpack_from('<HHHH',b,0); print('TOOLBAR',n,list(struct.unpack_from('<%dH'%c,b,8)))
        except Exception as e: print('ERR',t,n,e)
