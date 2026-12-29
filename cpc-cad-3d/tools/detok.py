#!/usr/bin/env python3
"""detok.py SNAPSHOT.sna BASIC-ROM-FILE  - list the Locomotive BASIC program that is in a CPC snapshot's memory (works for protected programs once loaded)."""
import sys, struct
ram = open(sys.argv[1],'rb').read()[0x100:]; rom = open(sys.argv[2],'rb').read()
ram = ram[:0x10000]
# keyword table in the BASIC ROM: per letter, names with bit 7 set on the last character, each followed by its token
toks = {}
p = rom.index(b'ON\xc5\xda'); letter = ord('Z')      # ZONE; groups run from Z down to A
while letter >= ord('A'):
    if rom[p] == 0: letter -= 1; p += 1; continue
    name = chr(letter)
    while True:
        c = rom[p]; p += 1; name += chr(c & 0x7f)
        if c & 0x80: break
    toks[rom[p]] = name; p += 1
for t,n in zip(range(0xEE,0xFA), ['>','=','>=','<','<>','<=','+','-','*','/','^','\\']): toks.setdefault(t,n)
def name_at(b,i):
    s=''
    while True:
        c=b[i]; i+=1; s+=chr(c&0x7f)
        if c&0x80: return s,i
def detok(b):
    i=0; out=''
    while i < len(b):
        t=b[i]; i+=1
        if t==0: break
        if t==1:
            if i < len(b) and b[i] in (0x97,0xC0): continue
            out+=':'
        elif 2<=t<=0x0D:
            i+=2; s,i=name_at(b,i); out+=s+{2:'%',3:'$',4:'!'}.get(t,'')
        elif 0x0E<=t<=0x18: out+=str(t-0x0E)
        elif t==0x19: out+=str(b[i]); i+=1
        elif t in (0x1A,0x1E): out+=str(struct.unpack_from('<H',b,i)[0]); i+=2
        elif t==0x1B: out+='&X'+bin(struct.unpack_from('<H',b,i)[0])[2:]; i+=2
        elif t==0x1C: out+='&%X'%struct.unpack_from('<H',b,i)[0]; i+=2
        elif t==0x1D:
            a=struct.unpack_from('<H',b,i)[0]; i+=2; out+=str(struct.unpack_from('<H',ram,a+3)[0] if a else 0)   # address of the byte before the line
        elif t==0x1F:
            m=b[i:i+5]; i+=5
            if m[4]==0: out+='0'
            else:
                v=(struct.unpack('<I',bytes(m[:4]))[0] | 0x80000000) / 2**32 * 2**(m[4]-128)
                if m[3]&0x80: v=-v
                out+='%.9g'%v
        elif t==0x22:
            j=i
            while j<len(b) and b[j] not in (0x22,0): j+=1
            out+='"'+''.join(chr(c) if 32<=c<127 else '{%02X}'%c for c in b[i:j])+('"' if j<len(b) and b[j]==0x22 else ''); i=j+1 if j<len(b) and b[j]==0x22 else j
        elif t==0x7C:
            i+=1; s,i=name_at(b,i); out+='|'+s
        elif t==0xFF: out+=toks.get(b[i],'{FF%02X}'%b[i]); i+=1
        elif t>=0x80:
            out+=toks.get(t,'{%02X}'%t)
        else: out+=chr(t)
    return out
a=0x170
while True:
    n,ln=struct.unpack_from('<HH',ram,a)
    if n==0: break
    print(ln, detok(ram[a+4:a+n])); a+=n
