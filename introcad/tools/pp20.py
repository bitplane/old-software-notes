#!/usr/bin/env python3
"""pp20.py FILE - prints a text packed with PowerPacker (PP20)"""
import sys
def unpack(d):
    assert d[:4]==b'PP20'; eff=d[4:8]; n=int.from_bytes(d[-4:-1],'big'); skip=d[-1]; src=d[8:-4]; pos=len(src); buf=0; left=0; out=bytearray(n); o=n
    def bits(k):
        nonlocal buf,left,pos
        r=0
        for _ in range(k):
            if not left: pos-=4; buf=int.from_bytes(src[pos:pos+4],'big'); left=32
            r=r<<1|buf&1; buf>>=1; left-=1
        return r
    bits(skip)
    while o>0:
        if not bits(1):
            c=1
            while True:
                x=bits(2); c+=x
                if x!=3: break
            for _ in range(c):
                o-=1; out[o]=bits(8)
            if o<=0: break
        x=bits(2); w=eff[x]; l=x+2
        if x==3:
            if not bits(1): w=7
            off=bits(w)
            while True:
                y=bits(3); l+=y
                if y!=7: break
        else: off=bits(w)
        for _ in range(l):
            o-=1; out[o]=out[o+off+1]
    return bytes(out)
if __name__=='__main__': sys.stdout.write(unpack(open(sys.argv[1],'rb').read()).decode('latin1'))
