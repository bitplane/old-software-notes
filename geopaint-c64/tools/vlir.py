# vlir.py DISK.d64 [NAME [OUTDIR]] - list a D64 directory; dump the records of a GEOS VLIR file
import sys, os
d=open(sys.argv[1],'rb').read()
SPT=[21]*17+[19]*7+[18]*6+[17]*10
def sec(t,s): o=(sum(SPT[:t-1])+s)*256; return d[o:o+256]
def chain(t,s):
    out=b''; seen=set()
    while t and (t,s) not in seen:
        seen.add((t,s)); b=sec(t,s); nt,ns=b[0],b[1]
        out+= b[2:] if nt else b[2:ns+1]; t,s=nt,ns
    return out
def files():
    t,s=18,1
    while t:
        b=sec(t,s)
        for i in range(8):
            e=b[i*32:i*32+32]
            if e[2]: yield e
        t,s=b[0],b[1]
def name(e): return e[5:21].split(b'\xa0')[0].decode('latin1')
if __name__=='__main__':
    if len(sys.argv)<3:
        for e in files(): print(name(e), e[30]+256*e[31], 'structure', e[23], 'geostype', e[24])
    else:
        for e in files():
            if name(e).lower()==sys.argv[2].lower():
                if e[23]==1:
                    idx=sec(e[3],e[4])
                    for r in range(127):
                        t,s=idx[2+2*r],idx[3+2*r]
                        if t==0 and s==0: break
                        data=chain(t,s) if t else b''
                        if len(sys.argv)>3: open('%s/r%03d.bin'%(sys.argv[3],r),'wb').write(data)
                        print(r,len(data),end='; ')
                else:
                    data=chain(e[3],e[4])
                    if len(sys.argv)>3: open(sys.argv[3]+'/seq.bin','wb').write(data)
                    print(len(data))
