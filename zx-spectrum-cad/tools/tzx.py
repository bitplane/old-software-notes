import sys,struct,os
d=open(sys.argv[1],'rb').read(); out=sys.argv[2] if len(sys.argv)>2 else None
def blocks():
    if d[:7]!=b'ZXTape!':   # .tap
        p=0
        while p+2<=len(d):
            n=struct.unpack_from('<H',d,p)[0]; yield 0x10,d[p+2:p+2+n]; p+=2+n
        return
    p=10
    while p<len(d):
        t=d[p]; p+=1
        if t==0x10: n=struct.unpack_from('<H',d,p+2)[0]; yield t,d[p+4:p+4+n]; p+=4+n
        elif t==0x11: n=int.from_bytes(d[p+15:p+18],'little'); yield t,d[p+18:p+18+n]; p+=18+n
        elif t==0x14: n=int.from_bytes(d[p+7:p+10],'little'); yield t,d[p+10:p+10+n]; p+=10+n
        elif t==0x30: n=d[p]; yield t,d[p+1:p+1+n]; p+=1+n
        elif t==0x32: n=struct.unpack_from('<H',d,p)[0]; yield t,d[p+2:p+2+n]; p+=2+n
        elif t==0x21: n=d[p]; yield t,d[p+1:p+1+n]; p+=1+n
        elif t==0x22: yield t,b''
        elif t==0x20: yield t,d[p:p+2]; p+=2
        else: print('unknown',hex(t),p); return
for i,(t,b) in enumerate(blocks()):
    if t in(0x30,0x32): print(i,hex(t),b); continue
    if len(b)==19 and b[0]==0:
        ty=b[1];name=b[2:12];ln,p1,p2=struct.unpack_from('<HHH',b,12)
        print(i,'HEADER',ty,name,'len',ln,'p1',p1,'p2',p2)
    else:
        x=0
        for c in b:x^=c
        print(i,hex(t),'len',len(b)-2,'flag',b[:1].hex(),'xor',x)
        if out: open(os.path.join(out,'b%02d.bin'%i),'wb').write(b[1:-1])
