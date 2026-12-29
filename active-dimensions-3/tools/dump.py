import sys,struct
for p in sys.argv[1:]:
    d=open(p,'rb').read()
    print('==',p.split('/')[-1],len(d))
    w=struct.unpack_from('<32I',d,0); f=struct.unpack_from('<32f',d,0)
    print(' hdr',' '.join(f'{x:x}' for x in w[1:17]))
    print(' hdrf',[round(x,3) for x in f[2:5]])
    print(' rec',' '.join(f'{x:x}' for x in w[17:32]))
    _,nf,ns,nv=w[5:9]
    if ns==1:
        v=[tuple(round(c,3) for c in struct.unpack_from('<3f',d,128+12*i)) for i in range(nv)]
        print(' nf',nf,'nv',nv,'v',v[:8] if nv>8 else v)
        if nv>8: print('  xr',min(a[0] for a in v),max(a[0] for a in v),'yr',min(a[1] for a in v),max(a[1] for a in v),'zr',min(a[2] for a in v),max(a[2] for a in v))
        o=128+12*nv
        fs=[struct.unpack_from('<9I',d,o+36*i) for i in range(nf)]
        print('  faces',[(x[:4],x[4:8],hex(x[8])) for x in fs[:4]],'tri',sum(x[7]==0 for x in fs),'quad',sum(x[7]!=0 for x in fs))
