"""Take a GEOS VLIR file out of a .d64 as GEOS Convert (.cvt).  usage: d64cvt.py DISK.d64 NAME OUT.cvt
NAME is compared as ASCII without regard to case, since c1541 can't match GEOS's names."""
import sys
def off(t,s):
    n=0
    for i in range(1,t): n+=21 if i<18 else 19 if i<25 else 18 if i<31 else 17
    return (n+s)*256
def main(disk,name,out):
    d=open(disk,'rb').read()
    sec=lambda t,s:d[off(t,s):off(t,s)+256]
    def chain(t,s):
        b=[];last=0
        while t:
            x=sec(t,s); t,s=x[0],x[1]; b.append(x[2:])
            last=s
        return b,last
    t,s=18,1
    while t:
        x=sec(t,s)
        for i in range(0,256,32):
            e=x[i+2:i+32]
            if len(e)<30 or not e[0]: continue
            n=bytes(c for c in e[3:19] if c!=0xa0).decode('latin1')
            if n.lower()==name.lower():
                entry=e; break
        else:
            t,s=x[0],x[1]; continue
        break
    else: sys.exit('not found')
    info=sec(entry[19],entry[20])[2:]
    index=bytearray(sec(entry[1],entry[2])[2:]); body=b''
    for k in range(0,254,2):
        a,b=index[k],index[k+1]
        if a:
            c,last=chain(a,b); index[k],index[k+1]=len(c),last; body+=b''.join(c)
    head=bytes(entry)+b'PRG formatted GEOS file V1.0'
    head=head+bytes(254-len(head))
    end=len(body)-254+ (last-1) if body else 0
    open(out,'wb').write(head+info+bytes(index)+body[:end])
main(*sys.argv[1:])
