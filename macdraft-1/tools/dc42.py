import sys,struct
for src,dst in zip(sys.argv[1::2],sys.argv[2::2]):
    d=open(src,'rb').read()
    n=struct.unpack('>I',d[64:68])[0]
    open(dst,'wb').write(d[84:84+n])
