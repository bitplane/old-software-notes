#!/usr/bin/env python3
"""mcdump.py FILE... [-s] [-x] [-q]  lists what is in a MegaCad drawing or macro of version 9, 10 or 11
-s the settings as well, -x the raw bytes of each record, -q only a count of each type and whether the records end at the end of the file"""
import struct,sys,collections,math
CP='cp852'
u16=lambda b,o:struct.unpack_from('<H',b,o)[0]
def fl(b,o,n): return struct.unpack_from('<%df'%n,b,o)
def r(v): return ' '.join(f'{x:.5g}' for x in v)
def txt(b): return repr(b.decode(CP,'replace'))
T={0:'macro-head',1:'text',2:'point',3:'line',4:'circle',5:'arc',6:'dim-x',7:'dim-y',8:'dim-along',9:'dim-angle',10:'dim-diameter',11:'dim-radius',12:'leader',13:'curve',14:'hatch-rows',15:'text-block',16:'macro',18:'hatch',19:'ellipse',20:'ellipse-arc',21:'lines',22:'outline',23:'picture'}
def head(b):
    if b[:4]==b'Vers' or b[:9].lower() in(b'struktur2',b'struktur3'): return (3 if b[8:9]==b'2' else 4 if b[:1] in b'sS' else 5),b[12:444],b'',b'',444
    assert b[:7]==b'MegaCad',b[:10]
    v=int(b[7:9])
    n=u16(b,10); o=12+n; k=u16(b,o); lay=b[o+2:o+2+k]; o+=2+k; k=u16(b,o); grp=b[o+2:o+2+k]
    return v,b[12:12+n],lay,grp,o+2+k
def size(b,o,t,v):
    d=o+6
    if v<5 and t==16: return 6
    if v<8 and t==0: return 14
    if t==0: return 16+u16(b,d+8)                      # x, y, u16 length, text
    if t in(1,15): return 6+(90+u16(b,d+88) if v>=11 else 52+u16(b,d+50))
    if 6<=t<=12: k=146 if v>=11 else 100; return 8+k+u16(b,d+k)
    if t==16: return 104+u16(b,o+102)
    if t==13: return 8+8*u16(b,d)
    if t==21: return 8+16*u16(b,d)
    if t==22: return 8+12*u16(b,d)
    if t==18: return 48+12*u16(b,o+46)
    if t==14:
        p=d+12
        for _ in range(u16(b,d+10)): p+=4+16*u16(b,p+2)
        return p-o
    if t==23: return 166
    return {2:14,3:22,4:18,5:26,19:26,20:34}[t]
def attr(h): return f'style{h[0]&15} pen{(h[0]>>4)+1} width{h[1]>>4} colour{h[1]&15} layer{h[2]} group{h[3]}'
def show(b,o,t,v,n):
    d=o+6
    if v<5 and t==16: return 'head of a group'
    if v<8 and t==0: return f'handle {r(fl(b,d,2))}'
    if t==0: return f'handle {r(fl(b,d,2))} text {txt(b[d+10:o+n])}'
    if t in(1,15):
        if v<11: return f'floats {r(fl(b,d,12))} font {u16(b,d+48)} {txt(b[d+52:o+n])}'
        f=fl(b,d+36,12); return f'font {txt(b[d:d+32].split(bytes(1))[0])} {u16(b,d+32):#x} {u16(b,d+34)} | letter-angle {f[0]:.4g} angle {f[1]:.4g} w {f[2]:.4g} h {f[3]:.4g} gap {f[4]:.4g} f5 {f[5]:.4g} at {r(f[6:8])} along {r(f[8:10])} up {r(f[10:12])} | n {u16(b,d+84)} lines {u16(b,d+86)} {txt(b[d+90:o+n])}'
    if 6<=t<=12:
        if v<11: return f'pts {r(fl(b,d,8))} sizes {r(fl(b,d+32,4))} text {r(fl(b,d+48,12))} {b[d+96:d+100].hex()} {txt(b[d+102:o+n])}'
        f=fl(b,d+92,12); return f'pts {r(fl(b,d,8))} | {r(fl(b,d+32,6))} | {txt(b[d+56:d+88].split(bytes(1))[0])} {b[d+88:d+92].hex()} | {r(f)} | flags {b[d+140:d+146].hex()} {txt(b[d+148:o+n])}'
    if t==16: return f'scale {fl(b,d,1)[0]:.5g} angle {math.degrees(fl(b,d+4,1)[0]):.5g} at {r(fl(b,d+8,2))} rest {b[d+16:o+102].hex()} {txt(b[o+104:o+n])}'
    if t==19: f=fl(b,d,5); return f'centre {r(f[:2])} half axes {r(f[2:4])} tilt {math.degrees(f[4]):.5g}'
    if t==20: f=fl(b,d,7); return f'centre {r(f[:2])} half axes {r(f[2:4])} tilt {math.degrees(f[4]):.5g} from {math.degrees(f[5]):.5g} to {math.degrees(f[6]):.5g} (parametric)'
    if t==13: return f'{u16(b,d)}: {r(fl(b,d+2,min(2*u16(b,d),40)))}'
    if t==21: return f'{u16(b,d)}: {r(fl(b,d+2,min(4*u16(b,d),24)))}'
    if t in(18,22):
        p=d if t==22 else o+46; k=u16(b,p); s=[]
        for i in range(k):
            q=p+2+12*i; s.append(('new ' if b[q:q+4]==b'\xff'*4 else f'[{fl(b,q,1)[0]:.4g}] ')+r(fl(b,q+4,2)))
        return (f'box {r(fl(b,d,4))} base {r(fl(b,d+16,2))} scale {fl(b,d+24,1)[0]:.5g} angle {fl(b,d+28,1)[0]:.5g} {txt(b[d+32:d+40])} ' if t==18 else '')+f'{k}: '+', '.join(s)
    if t==23: return f'box {r(struct.unpack_from("<4d",b,d))} file {txt(b[d+32:d+160].split(bytes(1))[0])}'
    if t==14: return r(fl(b,d,2))+' '+b[d+8:o+n].hex()[:80]
    return r(fl(b,d,(n-6)//4))
def records(b,o,v):
    while o<len(b):
        t=u16(b,o) if v>4 else b[o]; n=size(b,o,t&31,v); yield o,t,n; o+=n
def main():
    fs=[a for a in sys.argv[1:] if a[0]!='-']; opt=set(a for a in sys.argv[1:] if a[0]=='-')
    for f in fs:
        b=open(f,'rb').read()
        try: v,s,lay,grp,o=head(b)
        except Exception as e: print(f,'NOT READ',repr(e)); continue
        c=collections.Counter(); e=''
        if '-q' not in opt: print(f'== {f} version {v}, settings {len(s)}, layers {lay}, groups {grp}, extent {r(struct.unpack_from("<4d",b,0x90))}, records at {o:#x}')
        if '-s' in opt and v>=11:
            q=struct.unpack_from
            print('unit',b[274],'(0 inch 1 mm 2 foot 3 cm 4 yard 5 m 6 own) paper',b[275],'decimals',b[276],'| typed origin',r(q('<2d',b,178)),'second origin',r(q('<2d',b,194)),'| dots',r(q('<2d',b,226)),'snap',r(q('<2d',b,258)))
            print('attributes:',' | '.join(f'{T.get(i,i)}: g{s[4*i]} l{s[4*i+1]} {s[4*i+2]:02x} {s[4*i+3]:02x}' for i in range(33)))
        try:
            for p,t,n in records(b,o,v):
                c[t]+=1; o=p+n
                if '-q' in opt: continue
                print(f'{p:#06x} {T.get(t&31,t)}{"*" if t&32 else ""} {attr(b[p+2:p+6] if v>4 else b[p+1:p+5])}: {show(b,p,t&31,v,n)}')
                if '-x' in opt: print('      ',b[p:p+n].hex(' '))
        except Exception as x: e=f'STOPPED at {o:#x}: {x!r}'
        if '-q' in opt or e or o!=len(b): print(f.split('/')[-1],'v',v,'end',o==len(b),o,len(b),dict(sorted(c.items())),e)
main()
