#!/usr/bin/env python3
"""jwcread.py [-v] FILE... - lists what is in a drawing of Jw_cad for DOS (.JWC). -v shows the settings and all bytes that aren't explained"""
import struct,sys
PAPER={0:1189,1:841,2:594,3:420,4:297,20:1682,30:2378,40:3364,50:4756,100:10000,500:50000,1000:100000}      # width in mm of each paper size
def rd(p):
    b=open(p,'rb').read(); u=struct.unpack_from; d=dict(name=p,b=b)
    if b[:13]!=b'jw_cad(c)data': raise SystemExit(p+': not a JWC file')
    d['mark']=b[:40]; d['memo']=[b[o:o+32].split(b'\0')[0].decode('cp932','replace').rstrip() for o in range(40,200,32)]
    s=[]; o=200
    while o<800:
        e=b.find(b'\n',o)
        if e<0 or e>=1731: break
        s.append((o,b[o:e].split(b'\0')[0].decode('cp932','replace'))); o=e+1
    d['set']=s; f=d['f']=b[22:23]==b'f'; k=32 if f else 0
    d['wid'],d['hei'],d['third']=[u('<11H',b,o) for o in(1731,1753,1775)]
    d['scale']=u('<16f' if f else '<16H',b,1797); d['between']=b[1829+k:2373+k]; d['cur']=b[2373+k:2389+k]; o=2389+k
    q=s[0][1].split(','); nl,na,nt,np=map(int,q[:4]); z=[int(x.split(':')[1],16) for x in s[2][1].split(',')[:2]]; ns=z[1]-z[0]
    d['paper']=int(q[11]); dots=int(q[30]) if len(q)>30 else 518; w=PAPER.get(d['paper']); m=d['mm']=w/dots if w else 1      # positions are in screen dots of the whole sheet, 518 across; m makes them mm on paper
    d['n']=(nl,na,nt,np,ns); d['lines']=[]; d['arcs']=[]; d['texts']=[]; d['points']=[]
    for i in range(nl): l=u('<4f6B',b,o); d['lines'].append(tuple(x*m for x in l[:4])+l[4:]); o+=22
    for i in range(na): l=u('<3fH3i6B',b,o); d['arcs'].append(tuple(x*m for x in l[:3])+l[3:]); o+=32
    t=[]
    for i in range(nt): t.append(u('<4f2H4B',b,o)); o+=24
    st=b[o:o+ns]; o+=ns; d['strings']=st
    for x in t: d['texts'].append(tuple(v*m for v in x[:4])+(st[x[4]:].split(b'\0')[0].decode('cp932','replace'),)+x[4:])
    for i in range(np): l=u('<2f4B',b,o); d['points'].append((l[0]*m,l[1]*m)+l[2:]); o+=12
    d['laynames']=[b[o+i*8:o+i*8+8].split(b'\0')[0].decode('cp932','replace').strip() for i in range(256)]; o+=2048
    d['grpnames']=[b[o+i*16:o+i*16+16].split(b'\0')[0].decode('cp932','replace').strip() for i in range(16)]; o+=256
    d['rest']=b[o:]; d['end']=o; return d
def show(d,v=False):
    print('==',d['name'],len(d['b']),'bytes; float scales' if d['f'] else 'bytes; whole scales','| left over',len(d['rest']))
    print('   memo',d['memo']); print('   scales',[round(x,4) for x in d['scale']],'current layers',d['cur'].hex(' '))
    print('   paper A%s, %.6f mm for one unit; positions below are mm on paper'%(d['paper'],d['mm']))
    if v:
        for o,l in d['set']: print('   at',o,l)
        print('   widths',d['wid'],'heights',d['hei'],'third',d['third']); [print('   states %3d'%i,d['between'][i:i+32].hex(' ')) for i in range(0,len(d['between']),32) if set(d['between'][i:i+32])!={1} or i>=256]
    print('   counts: lines, arcs, texts, points, bytes of strings =',d['n'])
    r=lambda q:' '.join(f'{x:.4f}'.rstrip('0').rstrip('.') for x in q)
    for l in d['lines']: print('   line ',r(l[:4]),'| type',l[4],'pen',l[5],'layer %02X'%l[6],'more',*l[7:])
    for l in d['arcs']: print('   arc   c',r(l[:2]),'r',r(l[2:3]),'flat',l[3],'angles',r(x/65536 for x in l[4:7]),'| type',l[7],'pen',l[8],'layer %02X'%l[9],'more',*l[10:])
    for l in d['texts']: print('   text ',r(l[:4]),repr(l[4]),'| at',l[5],'mem %04x'%l[6],'size',l[7],'layer %02X'%l[8],'more',*l[9:])
    for l in d['points']: print('   point',r(l[:2]),'| bytes',*l[2:])
    for i,n in enumerate(d['laynames']):
        if n: print('   layer %02X'%i,repr(n))
    for i,n in enumerate(d['grpnames']):
        if n: print('   group %X'%i,repr(n))
if __name__=='__main__':
    a=sys.argv[1:]; v='-v' in a
    for p in a:
        if p!='-v': show(rd(p),v)
