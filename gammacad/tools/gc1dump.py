#!/usr/bin/env python3
# gc1dump.py FILE [-x] - list the records of a GammaCAD drawing (.GC1, .SYM), plain or inside an OLE file. -x adds hex.
import sys,struct
def ole(d):
    if d[:8]!=bytes.fromhex('d0cf11e0a1b11ae1'): return None
    ss=1<<struct.unpack_from('<H',d,30)[0]; ms=1<<struct.unpack_from('<H',d,32)[0]
    sec=lambda n:d[(n+1)*ss:(n+2)*ss]
    nf,dirs=struct.unpack_from('<II',d,44); cut,mf,nmf,dif,ndif=struct.unpack_from('<5I',d,56)
    fl=list(struct.unpack_from('<109I',d,76)); 
    while dif<0xfffffffa: b=struct.unpack('<%dI'%(ss//4),sec(dif)); fl+=b[:-1]; dif=b[-1]
    fat=[x for n in fl[:nf] for x in struct.unpack('<%dI'%(ss//4),sec(n))]
    def chain(n,f,get):
        o=b''
        while n<0xfffffffa: o+=get(n); n=f[n]
        return o
    D=chain(dirs,fat,sec); ents={}
    for i in range(0,len(D),128):
        e=D[i:i+128]; n=struct.unpack_from('<H',e,64)[0]
        if n: ents[e[:n-2].decode('utf-16le')]=(e[66],struct.unpack_from('<I',e,116)[0],struct.unpack_from('<I',e,120)[0])
    mini=chain(ents['Root Entry'][1],fat,sec); m=chain(mf,fat,sec); mfat=struct.unpack('<%dI'%(len(m)//4),m) if m else ()
    out={}
    for k,(t,s,z) in ents.items():
        if t==2: out[k]=(chain(s,mfat,lambda n:mini[n*ms:(n+1)*ms]) if z<cut else chain(s,fat,sec))[:z]
    return out
def load(p):
    d=open(p,'rb').read(); o=ole(d); return (o['Contents'],o) if o else (d,None)
if __name__=='__main__':
    d,o=load(sys.argv[1])
    if o: print('OLE streams',{k:len(v) for k,v in o.items()},'OcDocument',o.get('OcDocument',b'').hex())
    print(d[:30], 'header length',struct.unpack_from('<H',d,30)[0]); h=struct.unpack_from('<H',d,30)[0]
    v3=d[13:14]=='3'.encode() if d[9:12]==b'PRO' else False
    for a in range(0,h,16): print('%04x'%a,d[a:a+16].hex(' ',2),''.join(chr(c) if 31<c<127 else '.' for c in d[a:a+16]))
    print(len(d)); i=h
    print('rest',d[h:h+400].hex(' ',2))
