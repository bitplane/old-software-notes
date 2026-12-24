"""prt.py FILE... - lists what is in CADKEY 7 parts and patterns, by the layout in the formats repo, and prints bytes that page doesn't explain.
   -x also dumps the records that aren't understood"""
import struct,sys
D=lambda b,o,n:[round(v,6)+0 for v in struct.unpack_from('<%dd'%n,b,o)]
NAME={(2,1):'point',(2,2):'line',(2,3):'arc',(2,4):'conic',(2,5):'spline',(2,6):'polygon',(2,19):'hatching',(2,150):'hatch source',(3,15):'text',(4,11):'linear dim',(4,13):'circle dim',(4,17):'arrow',(4,12):'radius dim',(4,14):'angular dim',(4,16):'label',(4,18):'witness line',(2,7):'polyline',(5,129):'view',(10,130):'level name'}
def recs(b):
    o=struct.unpack_from('<I',b,4)[0]
    while o<len(b):
        c,t,f,g,n=struct.unpack_from('<BBBBI',b,o)
        if n<8 or o+n>len(b): print('  !! bad record at',o); return
        yield o,c,t,f,g,b[o+8:o+n]; o+=n
def cz(b): return b.split(b'\0')[0].decode('cp850')
def show(p,dump=0):
    b=open(p,'rb').read(); print('==',p,len(b),b[:4].hex(),b[8:12],struct.unpack_from('<I',b,4)[0])
    for o,c,t,f,g,d in recs(b):
        n=NAME.get((c,t),f'({c},{t})')
        if (c,t)==(5,129): print('  view',struct.unpack_from('<H',d,12)[0],D(d,72,9),repr(d[146:146+struct.unpack_from('<H',d,144)[0]]),'other',d[:72].hex() if dump else ''); continue
        if c not in(2,3,4): print(f'  {n} flags {f},{g} len {len(d)}', d[:80].hex() if dump else ''); continue
        H=struct.unpack_from('<32H',d,0); num=struct.unpack_from('<I',d,0)[0]
        s=f'  #{num} {n}: colour {H[6]} type {H[7]} w {H[8]} pen {H[9]} view {H[12]} level {H[24]} grp {H[4]}/{H[5]} h4={H[2]} h6={H[3]} | rest '+d[20:24].hex()+' '+d[26:52].hex()+' '+d[54:64].hex()+' |'
        if t==1 and c==2: s+=f' {D(d,64,3)} +{len(d)-88}'
        elif t==2 and c==2: s+=f' {D(d,64,3)} {D(d,88,3)} +{len(d)-112}'
        elif t==3 and c==2: s+=f' c {D(d,64,3)} r,start,sweep {D(d,88,3)} +{len(d)-112}'
        elif t==6 and c==2: s+=f' {d[64:70].hex()} '+' '.join(str(D(d,70+24*i,3)) for i in range((len(d)-70)//24))+f' +{(len(d)-70)%24}'
        elif t==5 and c==2: s+=f' ends {D(d,64,6)} {d[112:len(d)-(len(d)-112)//96*96].hex()} len {len(d)}'
        elif t==4 and c==2: s+=f' {d[64:68].hex()} {D(d,68,18)} +{len(d)-212}'
        elif c in(3,4):
            L=struct.unpack_from('<H',d,131)[0]; s+=f' {D(d,64,7)} {d[120:131].hex()} {d[133:133+L]!r} +{len(d)-133-L}: '+d[133+L:133+L+(400 if dump else 45)].hex()
        elif (c,t)==(2,19): s+=f' {struct.unpack_from("<3H",d,64)} {d[70:76].hex()} len {len(d)}'
        else: s+=' '+d[64:].hex()[:200]
        print(s)
if __name__=='__main__':
    a=sys.argv[1:]; x='-x' in a
    for p in a:
        if p!='-x': show(p,x)
