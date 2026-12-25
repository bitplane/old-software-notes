#!/usr/bin/env python3
"""supercad.py FILE... - reads files of SuperCAD (Atari ST, 1987): .ZNG drawings, .BID layers and .SMD symbol files, and lists or draws them.
  -v       also what is left over behind names, and the numbers whose meaning is unknown
  -o PNG   draw it (needs Pillow); -s UNITS per pixel, 4 as in the program's normal view
  -l LIST  only these layers, such as 1,2,4
Every word is read. Anything not seen in a file of ours is reported with '??'. A .BID alone has no symbol definitions; give the
.SMD files after it, and they become its symbol files 1, 2 and 3."""
import struct,sys,math
FIELDS={1:'x1 y1 x2 y2 begin end type width',2:'x1 y1 x2 y2 type width',3:'x y r a1 a2 begin end type width',4:'x y rx ry a1 a2 begin end type width',
 5:'x y pattern',7:'x1 y1 x2 y2 pattern',8:'x y r a1 a2 pattern',9:'x y rx ry a1 a2 pattern',10:'file symbol x y w h turn mirror scale'}
NAME={1:'line',2:'box',3:'arc',4:'earc',5:'seed',6:'text',7:'fbox',8:'fpie',9:'fepie',10:'place'}
def cstr(b):
    a,_,rest=b.partition(b'\0'); return a.decode('cp437'),rest
def words(b): return struct.unpack('>%dh'%(len(b)//2),b)
def records(b,bad):
    w=words(b); i=0; out=[]
    while i<len(w):
        k=w[i]
        if k==6 and i+8<len(w):
            n=9+w[i+1]//2
            r=dict(zip('len x y style high turn'.split(),w[i+1:i+7])); r['text'],r['left']=cstr(b[2*i+14:2*(i+n)-4])
            if w[i+1]%2 or not 2<=w[i+1]<100: bad.append('text length %d'%w[i+1]); break
            if w[i+n-2]!=w[i+1]: bad.append('text length differs at word %d'%i)
        elif k in FIELDS: f=FIELDS[k].split(); n=len(f)+2; r=dict(zip(f,w[i+1:i+n-1]))
        else: bad.append('unknown kind %d at word %d: %s'%(k,i,w[i:i+12])); break
        if i+n>len(w) or w[i+n-1]!=k: bad.append('kind %d not repeated at the end, word %d'%(k,i)); break
        r['kind']=NAME[k]; out.append(r); check(r,bad); i+=n
    return out
def check(r,bad):
    for k,ok in dict(begin=(0,1,2),end=(0,1,2),type=range(1,7),width=(1,3,5,7),pattern=range(36),turn=(0,900,1800,2700),mirror=(0,1,2,3)).items():
        if k in r and r[k] not in ok: bad.append('%s %s=%d'%(r['kind'],k,r[k]))
def layer(b,bad):
    'a layer: length in words, three names of symbol files, a number that is always 3, how many symbols of each file are placed, two words of 0'
    L,=struct.unpack('>I',b[:4]); n=[cstr(b[4+8*i:12+8*i])[0] for i in range(3)]; w=words(b[28:40])
    if L and L*2!=len(b): bad.append('layer length %d, there are %d words'%(L,len(b)//2))
    if w[0]!=3 or any(w[4:]): bad.append('layer header %s'%(w,))
    r=records(b[40:],bad); c=tuple(sum(q['kind']=='place' and q['file']==i for q in r) for i in(1,2,3))
    if w[1:4]!=c: bad.append('symbols counted %s, found %s'%(w[1:4],c))
    return dict(names=n,records=r,length=L)
def symbols(b,bad):
    L,a,c,count,high=struct.unpack('>IIIHH',b[:16]); s={}; i=40
    if L and L*2!=len(b): bad.append('symbol file length %d, there are %d words'%(L,len(b)//2))
    if a or c or any(b[16:40]): bad.append('symbol file header %s'%b[4:40].hex())
    while i<len(b):
        h=words(b[i:i+24]); n=h[2]*2
        if n<42 or words(b[i+n-2:i+n])[0]!=h[2]: bad.append('symbol at %d: length %d'%(i,h[2])); break
        nm,left=cstr(b[i+24:i+40]); o=dict(number=h[0],page=h[1],cell=h[3:7],w=h[7],h=h[8],mx=h[9],my=h[10],ten=h[11],name=nm,left=left,records=records(b[i+40:i+n-2],bad))
        if h[0] in s: bad.append('symbol number %d twice'%h[0])
        s[h[0]]=o; i+=n
    if len(s)!=count: bad.append('%d symbols counted, %d found'%(count,len(s)))
    if s and max(s)!=high: bad.append('highest number %d, header %d'%(max(s),high))
    return s
def read(d,name,bad):
    out=dict(layers={},files={}); e=name.upper()[-3:]
    if e=='SMD': out['files'][1]=symbols(d,bad); return out
    if e=='BID': out['layers'][1]=layer(d,bad); return out
    h=struct.unpack('>19I',d[4:80]); L,=struct.unpack('>I',d[:4]); used=80
    if L*2!=len(d): bad.append('length %d words, file has %d'%(L,len(d)//2))
    out['count']=h[0]; tail=words(d[76:80])
    for i in range(3):
        a,n=h[7+i]*2,h[16+i]*2
        if n: out['files'][i+1]=symbols(d[a:a+n],bad); used+=n
    for i in range(6):
        a,n=h[1+i]*2,h[10+i]*2
        if n: out['layers'][i+1]=layer(d[a:a+n],bad); used+=n
    if used!=len(d): bad.append('%d bytes not in any part'%(len(d)-used))
    if h[0]!=len(out['files']): bad.append('first number is %d'%h[0])
    return out
def show(r,v,ind):
    s=ind+'%-6s'%r['kind']+' '.join('%s=%s'%(k,repr(x) if k=='text' else x) for k,x in r.items() if k not in('kind','left','len'))
    if v and any(r.get('left',b'')): s+=' left=%r'%r['left']
    print(s)
def turned(p,r):
    'a point of a symbol in the place where it is put'
    x,y=p; q=r['scale']/10
    if r['mirror']&1: y=-y
    if r['mirror']&2: x=-x
    a=math.radians(r['turn']/10); c,s=round(math.cos(a)),round(math.sin(a)); return r['x']+q*(x*c+y*s),r['y']+q*(-x*s+y*c)
DASH={1:'1',2:'1111111111110000',3:'1100000011000000',4:'1111111100011000',5:'1111111100000000',6:'1111000110010001'}
def draw(o,png,s,size=(640,360),only=None,org=(0,0)):
    from PIL import Image,ImageDraw,ImageFont
    W,H=size; im=Image.new('L',(W,H),255); d=ImageDraw.Draw(im); org=org
    P=lambda p:((p[0]-org[0])/s,(p[1]-org[1])/s)
    def stroke(p,typ,w):
        m=DASH.get(typ,'1'); t=0; p=[P(q) for q in p]
        for a,b in zip(p,p[1:]):
            n=max(1,round(max(abs(b[0]-a[0]),abs(b[1]-a[1]))))
            if w>1 or len(m)==1: d.line([a,b],0,w)
            else:
                for i in range(n+1):
                    if m[(t+i)%len(m)]=='1': d.point((round(a[0]+(b[0]-a[0])*i/n),round(a[1]+(b[1]-a[1])*i/n)),0)
            t+=n
        return p
    def tip(a,b,how,w):
        if how==1:
            L=math.hypot(b[0]-a[0],b[1]-a[1]) or 1; u,v=(b[0]-a[0])/L,(b[1]-a[1])/L; z=8+2*w
            d.polygon([a,(a[0]+u*z-v*z/2.4,a[1]+v*z+u*z/2.4),(a[0]+u*z+v*z/2.4,a[1]+v*z-u*z/2.4)],0)
        elif how==2 and w>1: d.ellipse([a[0]-w/2,a[1]-w/2,a[0]+w/2,a[1]+w/2],0)
    def pattern(n):
        t=Image.new('L',(W,H),255); e=ImageDraw.Draw(t)
        if n==8: e.rectangle([0,0,W,H],0)
        elif n>24:
            n-=24; g=16 if n in(7,8,9,10,11) else 8; w=2 if n in(2,8) else 1
            for i in range(-H,W+H,g):
                if n in(1,2,3,7,8,9): e.line([i,H,i+H,0],0,w)
                if n in(3,9): e.line([i,0,i+H,H],0,w)
                if n in(4,6,10): e.line([i,0,i,H],0,w)
                if n in(5,6,11): e.line([0,i,W,i],0,w)
        elif n:
            q=max(2,9-n) if n<8 else 7
            for y in range(0,H,2):
                for x in range((y*q//2)%q,W,q): e.point((x,y),0)
        return t
    def curve(r,rx,ry):
        a,b=r['a1'],r['a2']; b+=3600 if b<=a else 0; n=max(8,(b-a)//40)
        return [(r['x']+rx*math.cos(math.radians((a+(b-a)*i/n)/10)),r['y']-ry*math.sin(math.radians((a+(b-a)*i/n)/10))) for i in range(n+1)]
    def one(r,T,q,a=0):
        k=r['kind']
        if k=='place':
            f=o['files'].get(r['file'],{}).get(r['symbol'])
            if f:
                for c in f['records']: one(c,lambda p,r=r:T(turned(p,r)),q*r['scale']/10,a+r['turn'])
            return
        if k=='text':
            z={5:6,9:8,10:16,16:14,18:18,22:32}.get(r['high'],r['high']*1.4)*4/s
            try: f=ImageFont.truetype('DejaVuSansMono.ttf',max(6,z*.95))
            except OSError: f=ImageFont.load_default()
            t=Image.new('L',(700,60),0); ImageDraw.Draw(t).text((2,40),r['text'],255,f,anchor='ls'); big=Image.new('L',(1400,1400),0); big.paste(t,(698,660))
            big=big.rotate((a+r['turn'])/10); x,y=P(T((r['x'],r['y']))); full=Image.new('L',(W,H),0); full.paste(big,(int(x-700),int(y-700))); im.paste(0,(0,0),full); return
        if k=='seed':
            x,y=map(round,P(T((r['x'],r['y'])))); 
            if not(0<=x<W and 0<=y<H) or im.getpixel((x,y))==0: return
            t=im.point(lambda v:255 if v>127 else 0); ImageDraw.floodfill(t,(x,y),99); im.paste(pattern(r['pattern']),(0,0),t.point(lambda v:255 if v==99 else 0)); return
        if k=='line': p=[(r['x1'],r['y1']),(r['x2'],r['y2'])]
        elif k in('box','fbox'): a,b,c,e=(r[t] for t in('x1','y1','x2','y2')); p=[(a,b),(c,b),(c,e),(a,e),(a,b)]
        else:
            p=curve(r,r.get('rx',r.get('r')),r.get('ry',r.get('r')))
            if k in('fpie','fepie') and (r['a2']-r['a1'])%3600: p=[(r['x'],r['y'])]+p+[(r['x'],r['y'])]
        p=[T(t) for t in p]
        if k in('fbox','fpie','fepie'):
            m=Image.new('L',(W,H),0); ImageDraw.Draw(m).polygon([P(t) for t in p],255); im.paste(pattern(r['pattern']),(0,0),m); stroke(p,1,1); return
        g=stroke(p,r['type'],r['width'])
        if 'begin' in r: tip(g[0],g[1],r['begin'],r['width']); tip(g[-1],g[-2],r['end'],r['width'])
    if o['layers']:
        for n,y in sorted(o['layers'].items()):
            if only and n not in only: continue
            for r in y['records']: one(r,lambda p:p,1)
    else:
        for f in o['files'].values():
            for g in f.values():
                x,y,_,_=g['cell']
                for r in g['records']: one(r,lambda p,g=g:(4*(g['cell'][0]+g['mx'])+p[0]*1.5,4*(g['cell'][1]+g['my']-19)+p[1]*1.5),1)
    im.save(png)
def main():
    a=sys.argv[1:]; v='-v' in a; png=None; scale=4; only=None
    if v: a.remove('-v')
    for f in('-o','-s','-l'):
        if f in a:
            i=a.index(f); x=a[i+1]; del a[i:i+2]
            if f=='-o': png=x
            elif f=='-s': scale=float(x)
            else: only=set(map(int,x.split(',')))
    lib={}
    if a and a[0].upper().endswith('BID'):
        for i,f in enumerate([f for f in a[1:] if f.upper().endswith('SMD')]): lib[i+1]=read(open(f,'rb').read(),f,[])['files'][1]
        a=a[:1] if lib else a
    for f in a:
        d=open(f,'rb').read(); bad=[]; o=read(d,f,bad); o['files'].update(lib); print('%s: %d bytes'%(f,len(d)))
        for n,s in o['files'].items():
            print(' symbol file %d: %d symbols'%(n,len(s)))
            for g in s.values():
                print('  symbol %d %r cell=%s size=%dx%d middle=%d,%d ten=%d'%(g['number'],g['name'],g['cell'],g['w'],g['h'],g['mx'],g['my'],g['ten'])+' page=%d'%g['page']+(' left=%r'%g['left'] if v and any(g['left']) else ''))
                for r in g['records']: show(r,v,'    ')
        for n,y in o['layers'].items():
            print(' layer %d names=%s length=%d'%(n,y['names'],y['length']))
            for r in y['records']: show(r,v,'   ')
        for b in bad: print('  ?? '+b)
        if png: draw(o,png,scale,only=only)
if __name__=='__main__': main()
