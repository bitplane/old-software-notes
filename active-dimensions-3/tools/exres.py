# list menus, dialogs, strings, accelerators of a PE file (static, read-only)
import sys,struct
d=open(sys.argv[1],'rb').read()
pe=struct.unpack_from('<I',d,0x3c)[0]
n=struct.unpack_from('<H',d,pe+6)[0]; opt=struct.unpack_from('<H',d,pe+20)[0]
secs=[struct.unpack_from('<8sIIII',d,pe+24+opt+40*i) for i in range(n)]
def off(rva):
    for nm,vs,va,rs,rp in secs:
        if va<=rva<va+max(vs,rs): return rva-va+rp
rsrc=[s for s in secs if s[0].startswith(b'.rsrc')][0]; base=rsrc[4]
def walk(o,path):
    c=struct.unpack_from('<HH',d,base+o+12)
    for i in range(sum(c)):
        nm,p=struct.unpack_from('<II',d,base+o+16+8*i)
        if nm&0x80000000:
            q=base+(nm&0x7fffffff); l=struct.unpack_from('<H',d,q)[0]; nm=d[q+2:q+2+2*l].decode('utf-16le')
        if p&0x80000000: yield from walk(p&0x7fffffff,path+[nm])
        else:
            rva,sz=struct.unpack_from('<II',d,base+p)
            yield path+[nm],d[off(rva):off(rva)+sz]
def wz(b,o):
    e=o
    while e+1<len(b) and b[e:e+2]!=b'\0\0': e+=2
    return b[o:e].decode('utf-16le','replace'),e+2
for path,b in walk(0,[]):
    t=path[0]
    if t==4:
        print('MENU',path[1]); o=4; depth=0; ends=[]
        while o<len(b)-1:
            f=struct.unpack_from('<H',b,o)[0]; o+=2; ident=None
            if not f&0x10: ident=struct.unpack_from('<H',b,o)[0]; o+=2
            s,o=wz(b,o)
            print('  '*(depth+1)+(s or '---'),'' if ident is None else ident)
            if f&0x10: depth+=1; ends.append(bool(f&0x80))
            elif f&0x80:
                depth-=1
                while ends and ends.pop(): depth-=1
    elif t==5:
        ex=struct.unpack_from('<HH',b,0)==(1,0xffff)
        txt=b.decode('utf-16le','ignore')
        import re
        print('DIALOG',path[1],' | '.join(re.findall(r'[ -~]{2,}',txt)))
    elif t==6:
        o=0
        for i in range(16):
            if o>=len(b): break
            l=struct.unpack_from('<H',b,o)[0]; o+=2
            if l: print('STRING',(path[1]-1)*16+i,repr(b[o:o+2*l].decode('utf-16le')))
            o+=2*l
    elif t==9:
        for i in range(0,len(b),8):
            f,k,c=struct.unpack_from('<HHH',b,i); print('ACCEL',f&0x7f,k,c)
    else: print('RES',path[:2],len(b))
# strings in data sections
import re
