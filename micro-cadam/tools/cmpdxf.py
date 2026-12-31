#!/usr/bin/env python3
"""cmpdxf.py NATIVE_FOLDER DXF_FOLDER: does read_mc.py find the lines, circles, arcs and texts that the program's own DXF export has?"""
import sys,os,glob,math,struct
import read_mc as R
def dxf(p):
    v=[x.strip('\r') for x in open(p,encoding='latin1').read().split('\n')]; sec=''; out=[]; cur=None; blk=None
    for i in range(0,len(v)-1,2):
        c=int(v[i]); t=v[i+1]
        if c==0: cur=[t.strip(),{},sec,blk]; out.append(cur)
        elif cur:
            if cur[0]=='SECTION' and c==2: sec=t
            if cur[0]=='BLOCK' and c==2: blk=t.strip()
            if cur[0]=='ENDBLK': blk=None
            cur[1].setdefault(c,t if c==1 else t.strip())
    for e in out:
        if e[2] in('BLOCKS','ENTITIES') and e[1].get(8)!='999': yield e
def key(*v): return tuple(v)
def fromdxf(p):
    r=[]; other=[]
    for n,d,s,b in dxf(p):
        f=lambda c: float(d.get(c,0))
        if n=='CIRCLE' and s=='BLOCKS' and (f(10),f(20),f(40))==(0,0,1): continue   # the block ellipses are made of
        if n=='VERTEX': r[-1][1].append((f(10),f(20)))
        if n=='POLYLINE': r.append(('poly',[])); continue
        if n=='LINE': r.append(('line',f(10),f(20),f(11),f(21)))
        elif n=='CIRCLE': r.append(('circle',f(10),f(20),f(40)))
        elif n=='ARC': r.append(('arc',f(10),f(20),f(40),f(50),f(51)))
        elif n=='TEXT': r.append(('text',f(10),f(20),f(40),f(50),d.get(1,'').strip().replace('%%D','\u00b0')))
        elif n=='INSERT': r.append(('insert',f(10),f(20),float(d.get(41,1)),f(50)))
        elif n not in('VERTEX','SEQEND','ENDSEC','EOF','SECTION','BLOCK','ENDBLK'): other.append(n)
    return r,other
def fromnative(p):
    r=[]; other=[]
    for ref,fl,kind,st,col,ends,own,attr,b in R.read(open(p,'rb').read()):
        f=struct.unpack('<%df'%(len(b)//4),b[:len(b)//4*4])
        if not fl&0x2000 and kind!=3099: continue
        if kind==2 or(kind==2002 and fl>>8&15==7):
            a,bb,c,t1,t2=f[:5]; t1+=0.1 if ends>>8==5 else 0; q=lambda t:(a*c+bb*t,bb*c-a*t); r.append(('line',)+q(t1)+q(t2))
        elif kind==3 and abs(f[4]-f[3]-2*math.pi)<1e-4: r.append(('circle',)+f[:3])
        elif kind==3: r.append(('arc',)+f[:3]+(math.degrees(f[3]),math.degrees(f[4])))
        elif kind==1000: r.append(('text',)+R.note(b))
        elif kind==2001: r.append(('insert',f[0],f[1],f[4],math.degrees(math.atan2(f[3],f[2]))))
        elif kind==15 and fl>>8&15!=1: r.append(('poly',R.curve(b,fl)[0]))
        elif kind==21: r.append(('poly',list(zip(f[1::2],f[2::2]))[:int(f[0])]))
        elif kind==2002 and fl>>8&15==6: r.append(('poly',list(zip(f[1::2],f[2::2]))[:5]))
        elif kind<3000 and kind not in(1,2000): other.append((kind,fl>>8&15))
    return r,other
def near(p,v):
    m=9e9
    for (x,y),(u,w) in zip(v,v[1:]):
        l=(u-x)**2+(w-y)**2; t=max(0,min(1,((p[0]-x)*(u-x)+(p[1]-y)*(w-y))/l)) if l else 0
        m=min(m,math.hypot(p[0]-x-t*(u-x),p[1]-y-t*(w-y)))
    return m
def same(a,b):
    if a[0]!=b[0]: return False
    if a[0]=='poly' and len(a[1])==5==len(b[1]) and a[1][0]==a[1][4]: return all(min(math.dist(p,q) for q in b[1])<2e-3 for p in a[1])
    if a[0]=='poly': return all(near(p,b[1])<0.01 for p in a[1]) and math.dist(a[1][0],b[1][0])<2e-3 and math.dist(a[1][-1],b[1][-1])<2e-3
    if a[0]=='arc': return all(abs(x-y)<2e-3 for x,y in zip(a[1:4],b[1:4])) and all(abs((x-y+180)%360-180)<2e-2 for x,y in zip(a[4:],b[4:]))
    if len(a)!=len(b): return False
    if a[0]=='text' and '$' in a[5]: return math.dist(a[1:3],b[1:3])<3e-3 and a[5].startswith(b[5])
    if a[0]=='line' and a[0]==b[0]=='line' and all(abs(x-y)<2e-3 for x,y in zip(a[1:],b[3:]+b[1:3])): return True
    return all(x==y if isinstance(x,str) else abs(x-y)<=2e-3*max(1,abs(x)/100) for x,y in zip(a,b))
good=bad=0
for p in sorted(glob.glob(sys.argv[1]+'/MC*.XXX')):
    n=open(p,'rb').read()[0x18:0x28].decode().strip().lower(); q=sys.argv[2]+'/%s.dxf'%n
    if not os.path.exists(q): print(n,'no dxf'); continue
    N,no=fromnative(p); D,do=fromdxf(q); L=list(D); miss=[]
    for a in N:
        for b in L:
            if same(a,b): L.remove(b); good+=1; break
        else: miss.append(a)
    fm=lambda e:'[%s]'%' '.join('%d points'%len(x) if isinstance(x,list) else x if isinstance(x,str) else '%.4g'%x for x in e)
    if miss or L or do or no: bad+=bool(miss); print(n,'| not in DXF:',*map(fm,miss[:4]),'| only in DXF:',*map(fm,L[:5]),'| other native',no[:5],'| other DXF',do[:6])
print('matched',good,'drawings with something not matched',bad)
