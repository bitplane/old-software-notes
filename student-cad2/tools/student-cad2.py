#!/usr/bin/env python3
"""student-cad2.py FILE... - reads drawings of STudent-CAD2 3.x (Atari ST), 110 bytes a record, and lists or draws them.
  -v       also the pointers and what is left over behind names and texts
  -o PNG   draw the drawing (needs Pillow); -s UNITS per pixel, 10 as on the program's screen at factor 1.0
E1 (beta, used for sharp s in the sample files) reads as sharp s too.
Every record is read to its last byte. Anything not seen in a file of ours is reported with '??'."""
import struct,sys,math
KIND='fbox fround fcircle fellipse pie epie arc earc line polyline free text box round circle ellipse'.split()
WORDS='rechteckf rechteckrf kreisSf ellipsf kreisflf ellipsflf kreisbog ellipsbog linieS linienS frei texte rechteck rechteckr kreisS ellips'.split()
# the Atari ST's letters, 80 to FF. Python has no codec for them, and cp437 gets sharp s and section sign wrong
ATARI=('ÇüéâäàåçêëèïîìÄÅ' 'ÉæÆôöòûùÿÖÜ¢£¥ßƒ' 'áíóúñÑªº¿⌐¬½¼¡«»' 'ãõØøœŒÀÃÕ¨´†¶©®™'
       'ĳĲאבגדהוזחטיכלמנ' 'סעפצקרשתןךםףץ§∧∞' 'αßΓπΣσµτΦΘΩδ∮ϕ∈∩' '≡±≥≤⌠⌡÷≈°∙·√ⁿ²³¯')
assert len(ATARI)==128
def atari(b): return ''.join(chr(c) if c<128 else ATARI[c-128] for c in b)
def cstr(b):
    a,_,rest=b.partition(b'\0'); return atari(a).rstrip(),rest.strip(b'\0')
def read(data,say=print):
    if len(data)%110: say('?? length is no multiple of 110')
    out=[]
    for i in range(0,len(data)-109,110):
        r=data[i:i+110]; o={}
        o['y'],o['x'],o['id'],o['up'],o['prev'],o['next'],o['status']=struct.unpack('>hhLLLLH',r[:22])
        o['name'],o['nameleft']=cstr(r[22:35]); o['pad']=r[35]; t,=struct.unpack('>H',r[36:38]); o['type']={1:'macro',2:'symbol'}.get(t,t); bad=[]
        if o['status']&~3: bad.append('status %d'%o['status'])
        if t==1:
            o['ptr']=r[38:42]; o['file'],o['fileleft']=cstr(r[42:54]); o['y2'],o['x2']=struct.unpack('>hh',r[54:58]); o['rest']=r[58:]
        elif t==2:
            o['ptr']=r[38:42]; o['ltype'],o['width'],o['end'],o['begin'],o['border'],o['pattern'],o['colour'],o['fill'],k=struct.unpack('>9h',r[42:60])
            o['kind']=KIND[k] if 0<=k<16 else k; n=0; v=r[60:]
            def w(n): return struct.unpack('>%dh'%n,v[:2*n])
            if k in(0,1,8,12,13): n=2; o['y2'],o['x2']=w(2)
            elif k in(2,14): n=1; o['r'],=w(1)
            elif k in(3,15): n=2; o['ry'],o['rx']=w(2)
            elif k in(4,6): n=3; o['a2'],o['a1'],o['r']=w(3)
            elif k in(5,7): n=4; o['a2'],o['a1'],o['ry'],o['rx']=w(4)
            elif k==11: o['text'],o['textleft']=cstr(v[:40]); o['angle'],o['style'],o['satz'],o['high'],o['wide']=struct.unpack('>5h',v[40:]); n=25
            else: bad.append('kind %d'%k)
            o['rest']=v[2*n:]
        else: bad.append('type %d'%t); o['rest']=r[38:]
        o['bad']=bad; o['n']=i//110; out.append(o)
    return out
def tree(rec):
    """Puts every object under its macro. 'up' is the 'id' of the macro. Ids are old addresses in memory: only those of
    macros have to be different, and they need not agree with 'next' and 'prev'."""
    at={}
    for o in rec:
        if o['type']=='macro':
            if o['id'] in at: o['bad'].append('id %x used twice'%o['id'])
            at[o['id']]=o
        o['sub']=[]
    for o in rec: o['parent']=at.get(o['up']) if o['up'] else None
    for o in rec:
        if o['up'] and not o['parent']: o['bad'].append('macro %x not found'%o['up'])
        if o['parent']: o['parent']['sub'].append(o)
    # 'next' and 'prev' are addresses in the memory of the program. They aren't needed; a chain that doesn't fit is only noted
    for i in range(len(rec)-2):
        a,b=rec[i]['next'],rec[i+2]['prev']
        if a and b and a!=b: rec[i+1]['note']='chain'
    return [o for o in rec if not o['parent']]
def show(o,v,d=0):
    s='  '*d+'%3d %-6s'%(o['n'],o.get('kind',o['type']))+' %d,%d'%(o['x'],o['y'])
    if 'x2' in o: s+=' to %d,%d'%(o['x2'],o['y2'])
    for k in 'r rx ry a1 a2'.split():
        if k in o: s+=' %s=%d'%(k,o[k])
    if o.get('kind')=='text': s+=' %r angle=%d style=%d satz=%d high=%d wide=%d'%tuple(o[k] for k in 'text angle style satz high wide'.split())
    if o['type']=='symbol': s+=' | line %d w%d %d-%d border=%d fill=%d/%d col=%d'%tuple(o[k] for k in 'ltype width begin end border fill pattern colour'.split())
    if o['name']: s+=' name=%r'%o['name']
    if o.get('file'): s+=' file=%r'%o['file']
    s+=' st=%d'%o['status']
    if v: s+=' [id %x up %x prev %x next %x]'%(o['id'],o['up'],o['prev'],o['next'])
    if v:
        for k in 'nameleft fileleft textleft pad'.split():
            if o.get(k): s+=' %s=%r'%(k,o[k])
    if any(o.get('ptr',b'')): s+=' ?? ptr='+o['ptr'].hex()
    if any(o['rest']): s+=' rest='+o['rest'].hex()
    if v and o.get('note'): s+=' (next and prev don\'t fit)'
    for b in o['bad']: s+=' ?? '+b
    print(s)
    for c in o['sub']: show(c,v,d+1)
DASH={1:'1',2:'1111111111110000',3:'1100000011000000',4:'1111111100011000',5:'1111111100000000',6:'1111000110010001'}
def points(o,corner=100):
    'the outline of an object in the units of the file; angles are tenths of a degree, anticlockwise from the right'
    k=o['kind']; x,y=o['x'],o['y']
    if k=='line': return [(x,y),(o['x2'],o['y2'])]
    if k in('box','fbox'): X,Y=o['x2'],o['y2']; return [(x,y),(X,y),(X,Y),(x,Y),(x,y)]
    if k in('round','fround'):
        X,Y=sorted((x,o['x2'])),sorted((y,o['y2'])); r=min(corner,(X[1]-X[0])/2,(Y[1]-Y[0])/2); p=[]
        for cx,cy,a in((X[1]-r,Y[0]+r,0),(X[0]+r,Y[0]+r,90),(X[0]+r,Y[1]-r,180),(X[1]-r,Y[1]-r,270)):
            p+=[(cx+r*math.cos(math.radians(a+t)),cy-r*math.sin(math.radians(a+t))) for t in range(0,91,15)]
        return p+p[:1]
    rx,ry=o.get('rx',o.get('r')),o.get('ry',o.get('r')); a,b=(o['a1'],o['a2']) if 'a1' in o else (0,3600)
    if b<=a: b+=3600
    n=max(8,(b-a)//40); p=[(x+rx*math.cos(math.radians((a+(b-a)*i/n)/10)),y-ry*math.sin(math.radians((a+(b-a)*i/n)/10))) for i in range(n+1)]
    return [(x,y)]+p+[(x,y)] if k in('pie','epie') else p
def draw(rec,png,s,size=None):
    """A plain picture: line types, widths, ends and fills as the Atari's VDI has them, roughly. s units to a pixel."""
    from PIL import Image,ImageDraw,ImageFont,ImageChops
    W,H=size or (618,317); im=Image.new('L',(W,H),255); d=ImageDraw.Draw(im)
    P=lambda p:(p[0]/s,p[1]/s)
    def stroke(p,o):
        m=DASH.get(o['ltype'],'1'); w=max(1,o['width']); t=0
        p=[P(q) for q in p]
        for a,b in zip(p,p[1:]):
            L=math.hypot(b[0]-a[0],b[1]-a[1]); n=max(1,round(max(abs(b[0]-a[0]),abs(b[1]-a[1]))))
            if w>1 or len(m)==1: d.line([a,b],0,w); continue
            for i in range(n+1):
                if m[(t+i)%len(m)]=='1': d.point((a[0]+(b[0]-a[0])*i/n,a[1]+(b[1]-a[1])*i/n),0)
            t+=n
        return p
    def tip(a,b,how,w):
        if how==1:
            L=math.hypot(b[0]-a[0],b[1]-a[1]) or 1; u,v=(b[0]-a[0])/L,(b[1]-a[1])/L; z=8+2*w
            d.polygon([a,(a[0]+u*z-v*z/2.4,a[1]+v*z+u*z/2.4),(a[0]+u*z+v*z/2.4,a[1]+v*z-u*z/2.4)],0)
        elif how==2 and w>1: d.ellipse([a[0]-w/2,a[1]-w/2,a[0]+w/2,a[1]+w/2],0)
    def pattern(o):
        t=Image.new('L',(W,H),255); e=ImageDraw.Draw(t); f,n=o['fill'],o['pattern']
        if f==1: e.rectangle([0,0,W,H],0)
        elif f==3:
            g,w={1:(8,1),2:(8,2),3:(8,1),4:(8,1),5:(8,1),6:(8,1),7:(16,1),8:(16,2),9:(16,1),10:(16,1),11:(16,1),12:(8,1)}.get(n,(8,1))
            for i in range(-H,W+H,g):
                if n in(1,2,3,7,8,9): e.line([i,H,i+H,0],0,w)
                if n in(3,9): e.line([i,0,i+H,H],0,w)
                if n in(4,6,10,12): e.line([i,0,i,H],0,w)
                if n in(5,6,11,12): e.line([0,i,W,i],0,w)
        else:
            if f==2 and n==8: e.rectangle([0,0,W,H],0)
            elif f in(2,4):
                q=max(2,9-n) if n<8 else 7
                for y in range(0,H,2):
                    for x in range((y*q//2)%q,W,q): e.point((x,y),0)
        return t
    def one(o):
        if not o['status']&2: return
        if o['type']=='macro':
            for c in o['sub']: one(c)
            return
        if o.get('kind')=='text':
            z={4:6,9:9,12:13,18:18,24:26,30:32}.get(o['high'],o['high'])*10/s
            try: f=ImageFont.truetype('DejaVuSansMono.ttf',max(6,z*.9))
            except OSError: f=ImageFont.load_default()
            t=Image.new('L',(700,60),0); ImageDraw.Draw(t).text((2,40),o['text'],255,f,anchor='ls'); big=Image.new('L',(1400,1400),0); big.paste(t,(698,660))
            big=big.rotate(o['angle']/10); x,y=P((o['x'],o['y'])); full=Image.new('L',(W,H),0); full.paste(big,(int(x-700),int(y-700))); im.paste(0,(0,0),full); return
        if not isinstance(o.get('kind'),str) or 'free' in o['kind']: return
        p=points(o,10*s)
        if o['kind'] in('fbox','fround','fcircle','fellipse','pie','epie'):
            m=Image.new('L',(W,H),0); ImageDraw.Draw(m).polygon([P(q) for q in p],255); im.paste(pattern(o),(0,0),m)
            if not o['border']: return
        q=stroke(p,o)
        if o['kind'] in('line','arc','earc'): tip(q[0],q[1],o['begin'],max(1,o['width'])); tip(q[-1],q[-2],o['end'],max(1,o['width']))
    for o in rec:
        if not o['parent']: one(o)
    im.save(png)
def main():
    a=sys.argv[1:]; v='-v' in a; png=None; scale=10
    if v: a.remove('-v')
    if '-o' in a: i=a.index('-o'); png=a[i+1]; del a[i:i+2]
    if '-s' in a: i=a.index('-s'); scale=float(a[i+1]); del a[i:i+2]
    for f in a:
        d=open(f,'rb').read(); print('%s: %d records'%(f,len(d)//110)); r=read(d); top=tree(r)
        for o in top: show(o,v)
        if png: draw(r,png,scale)
if __name__=='__main__': main()
