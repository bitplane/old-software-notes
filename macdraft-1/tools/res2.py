import sys,struct
sys.path.insert(0,sys.argv[2])
src=open(sys.argv[2]+'/rsrc.py').read().split('\n')
ns={}
exec('\n'.join(src[:src.index(next(l for l in src if l.startswith('def show')))]),ns)
d=open(sys.argv[1],'rb').read()
if d[:4]==b'\x00\x05\x16\x07':
    for i in range(struct.unpack(">H",d[24:26])[0]):
        e,o,l=struct.unpack(">III",d[26+12*i:38+12*i])
        if e==2: d=d[o:o+l];break
def ps(b,p): return b[p+1:p+1+b[p]].decode('mac_roman').replace('\r','/'),p+1+b[p]
for t,rid,name,b in ns['resources'](d):
    if t=='STR ': print(t,rid,name,ps(b,0)[0])
    elif t in('DITL',):
        p=2;out=[]
        for i in range(struct.unpack('>H',b[:2])[0]+1):
            p+=4; p+=8; ty=b[p]; p+=1; ln=b[p]; p+=1; v=b[p:p+ln]; p+=ln+(ln&1)
            if ty&0x7f in(4,5,6,8,16): out.append(v.decode('mac_roman').replace('\r','/'))
        print(t,rid,' | '.join(out))
    elif t=='MENU':
        title,p=ps(b,14);items=[]
        while p<len(b) and b[p]:
            s,p=ps(b,p);ic,key,mk,st=b[p:p+4];p+=4;items.append(s+(f' [{chr(key)}]' if key>32 else ''))
        print(t,rid,title,':',' | '.join(items))
