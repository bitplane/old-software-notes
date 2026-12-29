import struct,sys,collections
def res(path):
    d=open(path,'rb').read()
    pe=struct.unpack_from('<I',d,0x3c)[0]
    n=struct.unpack_from('<H',d,pe+6)[0]; opt=struct.unpack_from('<H',d,pe+20)[0]
    secs=[struct.unpack_from('<8sIIII',d,pe+24+opt+40*i) for i in range(n)]
    rva=struct.unpack_from('<I',d,pe+24+96+16)[0]
    def off(r):
        for s in secs:
            if s[2]<=r<s[2]+max(s[1],s[3]): return r-s[2]+s[4]
    base=off(rva) if rva else None
    if base is None: return []
    out=[]
    def name(v):
        if v&0x80000000:
            o=base+(v&0x7fffffff); l=struct.unpack_from('<H',d,o)[0]; return d[o+2:o+2+2*l].decode('utf-16le')
        return v
    def walk(o,path):
        a,b=struct.unpack_from('<HH',d,o+12)
        for i in range(a+b):
            nm,ch=struct.unpack_from('<II',d,o+16+8*i)
            if ch&0x80000000: walk(base+(ch&0x7fffffff),path+[name(nm)])
            else:
                r,sz=struct.unpack_from('<II',d,base+ch); p=off(r); out.append((path+[name(nm)],d[p:p+sz]))
    walk(base,[])
    return out
