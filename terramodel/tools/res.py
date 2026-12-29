import sys,struct
def resources(p):
    d=open(p,'rb').read()
    pe=struct.unpack_from('<I',d,0x3c)[0]
    ns=struct.unpack_from('<H',d,pe+6)[0]; os_=struct.unpack_from('<H',d,pe+20)[0]; opt=pe+24
    secs=[struct.unpack_from('<4I',d,opt+os_+40*i+8) for i in range(ns)]
    def off(r):
        for vs,va,rs,rp in secs:
            if va<=r<va+max(vs,rs): return r-va+rp
    base=off(struct.unpack_from('<I',d,opt+96+16)[0])
    def walk(o,path):
        nn,ni=struct.unpack_from('<HH',d,base+o+12)
        for i in range(nn+ni):
            name,dat=struct.unpack_from('<II',d,base+o+16+8*i)
            if name&0x80000000:
                so=base+(name&0x7fffffff); l=struct.unpack_from('<H',d,so)[0]; name=d[so+2:so+2+2*l].decode('utf-16le')
            if dat&0x80000000: yield from walk(dat&0x7fffffff,path+[name])
            else:
                rva,size=struct.unpack_from('<II',d,base+dat); a=off(rva); yield path+[name],d[a:a+size]
    yield from walk(0,[])
def sz(b,o):
    v=struct.unpack_from('<H',b,o)[0]
    if v==0: return None,o+2
    if v==0xffff: return struct.unpack_from('<H',b,o+2)[0],o+4
    e=o
    while b[e:e+2]!=b'\0\0': e+=2
    return b[o:e].decode('utf-16le','replace'),e+2
def dialog(b):
    ex=b[:4]==b'\x01\x00\xff\xff'
    if ex: style,n=struct.unpack_from('<I',b,12)[0],struct.unpack_from('<H',b,16)[0]; o=26
    else: style,n=struct.unpack_from('<I',b,0)[0],struct.unpack_from('<H',b,8)[0]; o=18
    menu,o=sz(b,o); cls,o=sz(b,o); title,o=sz(b,o)
    if style&0x40: o+=6 if ex else 2; _,o=sz(b,o)
    items=[]
    for i in range(n):
        o=(o+3)&~3
        o+=24 if ex else 18
        c,o=sz(b,o); t,o=sz(b,o)
        x=struct.unpack_from('<H',b,o)[0]; o+=2+x
        items.append((c,t))
    return title,items
def menu(b):
    out=[]; 
    ver=struct.unpack_from('<H',b,0)[0]
    if ver!=0: return out
    o=4
    def lv(o,depth):
        while o<len(b):
            fl=struct.unpack_from('<H',b,o)[0]; o+=2
            mid=None
            if not fl&0x10: mid=struct.unpack_from('<H',b,o)[0]; o+=2
            e=o
            while b[e:e+2]!=b'\0\0': e+=2
            t=b[o:e].decode('utf-16le','replace'); o=e+2
            out.append((depth,mid,t))
            if fl&0x10: o=lv(o,depth+1)
            if fl&0x80: return o
        return o
    lv(o,0); return out
def strtab(name,b):
    o=0
    for i in range(16):
        l=struct.unpack_from('<H',b,o)[0]; o+=2
        if l: yield (name-1)*16+i, b[o:o+2*l].decode('utf-16le','replace'); o+=2*l
if __name__=='__main__':
    what=sys.argv[1]
    for f in sys.argv[2:]:
        try:
            for path,b in resources(f):
                t=path[0]
                if what=='custom' and t==5:
                    ti,it=dialog(b)
                    cu=[(c,x) for c,x in it if isinstance(c,str) and c.lower() not in ('button','edit','static','listbox','combobox','scrollbar')]
                    if cu: print(f.split('/')[-1],path[1],repr(ti),cu)
                if what=='menu' and t==4:
                    print('== ',f.split('/')[-1],path[1])
                    for dp,i,s in menu(b): print('  '*dp+s.replace('\t','  [')+('  #%d'%i if i else ''))
                if what=='str' and t==6:
                    for i,s in strtab(path[1],b): print(i,repr(s))
                if what=='dlg' and t==5:
                    ti,it=dialog(b); print(f.split('/')[-1],path[1],repr(ti),[x for c,x in it if isinstance(x,str) and x])
        except Exception as e: print('ERR',f,e,file=sys.stderr)
