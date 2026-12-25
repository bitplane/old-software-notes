"""unarc.py ARCHIVE OUTDIR - unpacks an old ARC archive (methods 1, 2, 3 and 8) and checks each file's CRC."""
import sys,os,struct
def lzw(b):
    mx=b[0]; b=b[1:]; nb=9; free=257; tab={i:bytes([i]) for i in range(256)}; out=[]; old=None; pos=0; grp=0; base=0
    total=len(b)*8
    while pos+nb<=total:
        v=int.from_bytes(b[pos>>3:(pos>>3)+4],'little')>>(pos&7)&((1<<nb)-1); pos+=nb; grp+=1
        def align():
            nonlocal pos,grp,base
            if (pos-base)%(nb*8): pos+=nb*8-(pos-base)%(nb*8)
            base=pos
        if v==256:
            align(); nb=9; free=257; old=None; tab={i:bytes([i]) for i in range(256)}; continue
        if old is None: s=tab[v]; out.append(s); old=s; continue
        if v in tab: s=tab[v]
        elif v==free: s=old+old[:1]
        else: raise ValueError('bad code')
        out.append(s)
        if free<(1<<mx):
            tab[free]=old+s[:1]; free+=1
            if free>(1<<nb)-1 and nb<mx: align(); nb+=1
        old=s
    return b''.join(out)
def rle(b):
    o=bytearray(); i=0
    while i<len(b):
        c=b[i]; i+=1
        if c==0x90 and i<len(b):
            n=b[i]; i+=1
            if n==0: o.append(0x90)
            else: o+=bytes([o[-1]])*(n-1)
        else: o.append(c)
    return bytes(o)
def crc(b):
    c=0
    for x in b:
        c^=x
        for _ in range(8): c=c>>1^(0xA001 if c&1 else 0)
    return c
d=open(sys.argv[1],'rb').read(); os.makedirs(sys.argv[2],exist_ok=True); i=0
while i<len(d) and d[i]==0x1a and d[i+1]:
    m=d[i+1]; n=os.path.basename(d[i+2:i+15].split(b'\0')[0].decode('latin1')); s,dt,tm,cr=struct.unpack('<IHHH',d[i+15:i+25])
    if m==1: l=s; i+=25
    else: l,=struct.unpack('<I',d[i+25:i+29]); i+=29
    b=d[i:i+s]; i+=s
    if m==3: b=rle(b)
    elif m==8: b=rle(lzw(b))
    elif m>2: print(n,'method',m,'not known'); continue
    b=b[:l]; print(n,len(b),l,'CRC ok' if crc(b)==cr else 'CRC BAD'); open(sys.argv[2]+'/'+n,'wb').write(b)
