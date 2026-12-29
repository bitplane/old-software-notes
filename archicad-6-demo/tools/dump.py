import sys,struct; sys.path.insert(0,sys.argv[1]); from pe import res
def sz(d,o):
    e=o
    while d[e:e+2]!=b'\0\0' and e+1<len(d): e+=2
    return d[o:e].decode('utf-16le','replace'), e+2
def menu(d):
    ver,hs=struct.unpack_from('<HH',d,0); out=[]
    if ver==0:
        o=4+hs
        def lv(o,depth):
            while o<len(d):
                f=struct.unpack_from('<H',d,o)[0]; o+=2
                i=None
                if not f&0x10: i=struct.unpack_from('<H',d,o)[0]; o+=2
                t,o=sz(d,o); out.append('  '*depth+(t or '---')+('' if i is None else f' [{i}]'))
                if f&0x10: o=lv(o,depth+1)
                if f&0x80: break
            return o
        lv(o,0)
    return out
def dlg(d):
    ex=struct.unpack_from('<HH',d,0)==(1,0xffff)
    if ex: st=struct.unpack_from('<I',d,12)[0]; n=struct.unpack_from('<H',d,16)[0]; o=26
    else: st=struct.unpack_from('<I',d,0)[0]; n=struct.unpack_from('<H',d,8)[0]; o=18
    def ord_or(o):
        v=struct.unpack_from('<H',d,o)[0]
        if v==0xffff: return struct.unpack_from('<H',d,o+2)[0],o+4
        return sz(d,o)
    _,o=ord_or(o); _,o=ord_or(o); title,o=sz(d,o)
    if st&0x40:
        o+=2+(4 if ex else 0); _,o=sz(d,o)
    items=[]
    for i in range(n):
        o=(o+3)&~3
        if o+18>len(d): break
        o+=24 if ex else 18
        cls,o=ord_or(o); t,o=ord_or(o); x=struct.unpack_from('<H',d,o)[0]; o+=2+x
        if isinstance(t,str) and t.strip(): items.append(t)
    return title,items
out=open(sys.argv[3]+'/'+sys.argv[4]+'-menus.txt','w'); dl=open(sys.argv[3]+'/'+sys.argv[4]+'-dialogs.txt','w'); st=open(sys.argv[3]+'/'+sys.argv[4]+'-strings.txt','w')
for p,b in res(sys.argv[2]):
    t=p[0]; lang=p[-1]
    try:
        if t==4: print('== menu',p[1],lang,file=out); print('\n'.join(menu(b)),file=out)
        elif t==5: ti,it=dlg(b); print(f'== dlg {p[1]} "{ti}": '+' | '.join(it),file=dl)
        elif t==6:
            o=0
            for k in range(16):
                l=struct.unpack_from('<H',b,o)[0]; o+=2
                if l: print((p[1]-1)*16+k, b[o:o+2*l].decode('utf-16le').replace('\n','\\n'),file=st)
                o+=2*l
    except Exception as e: print('ERR',p,e,file=sys.stderr)
