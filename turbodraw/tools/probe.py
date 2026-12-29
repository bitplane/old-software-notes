import struct,sys,os
W=sys.argv[1]+'/'   # folder holding VW_11.DRW (testdata/fine); hand-made probe files are written there, so use a copy
head=open(W+'VW_11.DRW','rb').read()[:16]
def rec(t,w,last,sty=0x80):
    w=list(w)+[0]*(6-len(w)); return struct.pack('<HBB6H',0 if last else 0x3000,t,sty,*w)
def put(n,rs):
    open(W+n+'.DRW','wb').write(head+b''.join(rec(t,w,i==len(rs)-1) for i,(t,w) in enumerate(rs)))
put('PR8',[(8,(757,700,1869,700)),(8,(1869,1400,757,1800)),(3,(2500,1600,2900,1100,3300,1600))])
for t in (9,11,12,14,15,16): put('PR%d'%t,[(1,(400,300,600,300)),(t,(1000,1000,2000,1000,2000,1600))])
put('PQ12',[(12,(2000,1400,500,0)),(1,(2000,1400,2500,1400))])
put('PQ12B',[(12,(2000,1400,300,900)),(1,(2000,1400,2500,1400))])
put('PQ11',[(11,(2000,1400,2800,1900,3000,1000))])
put('PQ9',[(9,(2000,1400)+struct.unpack('<4H',b'HELLO12\0'))])
