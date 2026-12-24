# rd.py FILE... - list the objects of a plain SURFCAM .DSN (layout from our own page)
import struct,sys
def recs(d):
    p=94
    while p<len(d):
        k,fl,la,co=d[p:p+4]; q=p
        if k==1:n=32
        elif k==2:n=56
        elif k==5:a,b=struct.unpack_from('<HH',d,p+8);n=88+112*a*b
        elif k==6:n=42
        elif k==7:n=96
        elif k==8:n=52+56*struct.unpack_from('<I',d,p+8)[0]
        elif k==9:n=240
        elif k==11:n=16+8*struct.unpack_from('<H',d,p+10)[0]
        elif k==12:a,b=struct.unpack_from('<HH',d,p+8);n=44+8*(a+b)+32*b
        elif k==13:a,l,b,m=struct.unpack_from('<4H',d,p+8);n=68+8*(a+b+l+m)+32*b*m
        else: yield p,k,fl,la,co,d[p:p+64],b'?';return
        t=b''
        if fl&4: c,=struct.unpack_from('<H',d,p+n); t=d[p+n:p+n+44+20*c]
        yield p,k,fl,la,co,d[p:p+n],t
        p+=n+len(t)
def D(b,o,n): return ' '.join('%.5g'%v for v in struct.unpack_from('<%dd'%n,b,o))
if __name__=='__main__':
    full='-f' in sys.argv
    for f in sys.argv[1:]:
        if f=='-f': continue
        d=open(f,'rb').read(); print('==',f,len(d),d[:94].hex(' ') if full else d[4:94])
        c={}
        for p,k,fl,la,co,b,t in recs(d):
            c[k]=c.get(k,0)+1
            if full or k==11 or t==b'?':
                x=''
                if k==1:x=D(b,8,3)
                if k==2:x=D(b,8,6)
                if k==7:x=D(b,8,11)
                if k in(6,9):x=repr(b[8:42])
                if k==9:x+=D(b,48,24)
                if k==8:x='n=%d '%struct.unpack_from('<I',b,8)[0]+b[12:52].hex(' ')+' | '+D(b,52,min(21,(len(b)-52)//8))
                if k==5:x=str(struct.unpack_from('<HH',b,8))+b[12:88].hex(' ')+' | '+D(b,88,14)
                if k==11:x=b[8:].hex(' ')+' '+str(struct.unpack_from('<%dI'%((len(b)-16)//4),b,16))
                if k==12:x=str(struct.unpack_from('<HH',b,8))+b[12:44].hex(' ')+' | '+D(b,44,(len(b)-44)//8)
                if k==13:x=str(struct.unpack_from('<4H',b,8))+D(b,16,4)+' '+b[48:68].hex(' ')+' | '+D(b,68,(len(b)-68)//8)[:300]
                print(p,'k%d fl%d la%d co%d'%(k,fl,la,co),b[4:8].hex(),x,('T:'+t.hex(' ')) if t else '')
        print(c)
