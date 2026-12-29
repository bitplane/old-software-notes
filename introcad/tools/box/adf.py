import sys,struct
d=open(sys.argv[1],'rb').read(); ffs=d[3]&1
for n in range(len(d)//512):
    b=d[n*512:(n+1)*512]
    if struct.unpack('>I',b[:4])[0]==2 and struct.unpack('>i',b[508:])[0]==-3 and b[433:433+b[432]].lower()==sys.argv[2].lower().encode():
        size=struct.unpack('>I',b[324:328])[0]; hi=struct.unpack('>I',b[8:12])[0]; out=b''
        for i in range(hi):
            p=struct.unpack('>I',b[308-4*i:312-4*i])[0]; q=d[p*512:(p+1)*512]; out+=q if ffs else q[24:24+struct.unpack('>I',q[12:16])[0]]
        open(sys.argv[3],'wb').write(out[:size]); print(sys.argv[3],size)
