# draft.py - on the emulator machine: reads the words on PC-Draft-CAD's screen and gives its commands
import gzip,re
from studio import *
_F=None
def font():
    """the letters of a VGA card, from the Linux console fonts"""
    global _F
    if _F is None:
        b=gzip.open('/usr/share/consolefonts/Lat15-VGA16.psf.gz').read(); _F={}
        if b[:2]==b'\x36\x04': o,n,z=4,512 if b[2]&1 else 256,b[3]; t=o+n*z; tab=[]; e=[]; q=b[t:]; two=1
        else: raise Problem('unknown font file')
        i=0; g=0
        while g<n:
            u=q[i]|q[i+1]<<8; i+=2
            if u==0xffff: g+=1; continue
            if 32<u<127: _F[b[o+g*z:o+g*z+16]]=chr(u)
    return _F
def rows(im=None,x0=0,y0=0,x1=640,y1=480):
    """the words on the screen, on the grid of 80 x 30 letters: [(row, column, words)]"""
    a=np.asarray(im or grab()).astype(np.uint32); a=a[...,0]<<16|a[...,1]<<8|a[...,2]; F=font(); out=[]
    for r in range(y0//16,y1//16):
        l=''
        for c in range(x0//8,x1//8):
            k=a[r*16:r*16+16,c*8:c*8+8]; bg=k[0,0]; bs=np.packbits(k!=bg).tobytes(); ch=F.get(bs)
            if ch is None: ch=F.get(np.packbits(k==bg).tobytes(),' ')
            l+=ch
        if l.strip(): out.append((r,len(l)-len(l.lstrip())+x0//8,l.rstrip()))
    return out
def say(*a,**k):
    for r,c,l in rows(*a,**k): print(f'{r:2} {l}')
class Draft(Hand):
    unit=.0625         # inches in one drawing unit, the scale of the drawing
    mode='d'           # the units the program is set to: d(ecimal inches), needs two answers for a position, or f(eet, inches and fractions), needs six
    def panel(s): return [l.strip() for r,c,l in rows(None,568,16,640,400)]
    def at(s):
        """where the cursor is, from the panel, in drawing units"""
        p=' '.join(s.panel()); return tuple(int(re.search(k+r':\s*(-?\d+)',p).group(1)) for k in 'XY')
    def keys(s,*ks,wait=.25):
        """keys with a pause after each; one that starts with a quote is typed letter by letter"""
        for k in ks:
            s.type(k[1:]) if k[0]=="'" else s.key(k); time.sleep(wait)
    def field(s,v):
        """one offset in the quick move window: feet, inches, 16ths, each ended with Enter, then Esc"""
        if s.mode=='d': s.key('Control_L+End'); s.type(f'{v*s.unit:.4f}'.rstrip('0').rstrip('.')); s.key('Return'); time.sleep(.12); return
        n=-1 if v<0 else 1; v=abs(round(v*s.unit*16)); f,r=divmod(v,192); i,q=divmod(r,16)
        if n<0 and q>9: i,q=i+1,q-16        # the last field has room for two characters only, so -13 can't be typed: one inch more and +3
        for x in (f,i,q): s.key('Control_L+End'); s.type(str(n*x)); s.key('Return')
        s.key('Escape'); time.sleep(.12)
    def go(s,x,y,base=(16000,13300)):
        """puts the cursor at an exact position of the drawing with Q (quick move). Works while something is being drawn too"""
        s.key('q'); time.sleep(.15); s.field(x-base[0]); s.field(y-base[1]); time.sleep(.15)
    def go2(s,x,y):
        """the same, and tries again if the panel shows another position"""
        for i in range(4):
            s.go(x,y); a=s.at()
            if a==(x,y): return
            time.sleep(.2)
        raise Problem(f'wanted {x},{y} but at {a}')
    def clear(s):
        """F9, and Y if the program asks whether to throw the drawing away"""
        s.keys('F9',wait=.5); w=' '.join(l for _,_,l in rows(None,0,16,560))
        if w.strip(): print('F9:',w.strip()); s.keys('y',wait=.5)
    def end(s): s.key('Return'); time.sleep(.25)
    def pts(s,k,*p,last=True):
        """a drawing command: first point, key, then the other points, each ended with Enter"""
        s.go2(*p[0]); s.key(k); time.sleep(.2)
        for i,q in enumerate(p[1:]):
            s.go2(*q)
            if last or i<len(p)-2: s.end()
    def file(s,what,how,name=None):
        """the File menu: what is d(rawing), f(ont), o(bject), m(acro) or c(ave), how is s(ave) or l(oad)"""
        s.keys('F4',what,wait=.4)
        if how: s.keys(how,wait=.4)
        if name is not None: s.key('Home','Control_L+End'); s.type(name); time.sleep(.2); s.key('Return'); time.sleep(.8)
        if any('overwrite' in l for _,_,l in rows(None,0,16,560)): s.keys('y',wait=.8)
    def dim(s,way,a,b,at,scale='1'):
        """a dimension, way is h or v: from point a to point b, with its line through the third point"""
        s.go2(*a); s.keys('d',way,'c',wait=.35); s.go2(*b); s.end(); s.go2(*at); s.end(); time.sleep(.3)
        s.key('Control_L+End'); s.type(scale); s.key('Return'); time.sleep(.4)
    def base(s):
        """the lines of the database window"""
        return [l[1:].strip() if l[0]=='_' else l.strip() for r,c,l in rows(None,248,16,624,280)]
    def load(s,what,name):
        s.keys('F4',what,'l',wait=.45)
        if any('Erase' in l for _,_,l in rows(None,0,16,560)): s.keys('y',wait=.5)
        if not any('load from' in l for _,_,l in rows(None,0,16,560)): raise Problem('no file window')
        s.key('Home','Control_L+End'); s.type(name); time.sleep(.2); s.key('Return'); time.sleep(1.2)
    def els(s,n=30):
        """lists the elements of the current object from the database window"""
        s.keys('F3','d',wait=.6); s.keys('Tab','Tab','Tab',wait=.2); last=None
        for i in range(n):
            q=' | '.join(' '.join(x.split()[:9]) for x in s.base()[7:14])
            if q==last: break
            print(q); last=q; s.key('Prior'); time.sleep(.3)
        s.key('Escape'); time.sleep(.3)
    def ask(s,v):
        """answers a question of the program: clears the field, types, Enter"""
        s.key('Control_L+End'); s.type(str(v)); s.key('Return'); time.sleep(.35)
    def obj(s,k): s.keys('F3',k,wait=.4)
    def units(s,u,p):
        """F6 U: f(eet), m(etres), d(ecimal inches) or e (decimal feet), then how fine"""
        s.keys('F6','u',u,wait=.45); s.ask(p); s.mode=u
    def printer(s,driver,name,cfg=None,scale=None):
        """F8: prints the drawing to a file, through one of the printer programs"""
        for k,v in (('t',driver),('d',name),('c',cfg),('s',scale)):
            if v: s.keys('F8','o',k,wait=.45); s.key('Home'); s.ask(v); s.keys('Escape','Escape',wait=.25)
        s.keys('F8','p',wait=1.5)
    def rows(s): return rows(None,0,16,640)
