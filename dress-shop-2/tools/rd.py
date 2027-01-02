import struct
def rd(p):
    b=open(p,'rb').read(); n,h,r=struct.unpack('<IHH',b[4:12]); f=[];o=32
    while b[o]!=13:
        f.append((b[o:o+11].split(b'\0')[0].decode(),chr(b[o+11]),b[o+16],b[o+17]));o+=32
    rows=[]
    for i in range(n):
        rec=b[h+i*r:h+(i+1)*r];o=1;d={}
        for a,t,l,dc in f: d[a]=rec[o:o+l].decode('cp437').strip();o+=l
        rows.append(d)
    return f,rows
