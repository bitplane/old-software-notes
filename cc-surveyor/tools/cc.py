"""cc.py - works CC-SURVeyor 4 (COGO.EXE and PLOT.EXE) in DOSBox-X; see hand.py for the mouse and keys. Its menus are 80x25 text, its plots 640x480"""
import json,re
from hand import *
import hand
GL=D+'/glyphs.json'
def grab(): return hand.grab(720,480)
def cells(im=None,rows=25):
    a=np.asarray((im or grab()).crop((0,0,720,16*rows)).convert('RGB')).astype(np.uint32); p=a[...,0]<<16|a[...,1]<<8|a[...,2]
    return p.reshape(rows,16,80,9).transpose(0,2,1,3)
def bits(c):
    """the shape in a cell with the commonest colour of its edge row as background"""
    v,n=np.unique(c,return_counts=True)
    if len(v)==1: return 0
    bg=c[0,0] if c[0,0]==c[0,8] else v[n.argmax()]
    return int(''.join('1' if q else '0' for q in (c!=bg).ravel()),2)
def learn():
    """makes the letter list from the screen after TYPE CH.TXT"""
    c=cells(); G={}
    codes=[chr(i) for i in range(33,127)]
    for r in range(25):
        if bits(c[r,0]) and [bits(c[r+k,16]) for k in range(3)]==[0]*3:
            for i,k in enumerate(codes): G[str(bits(c[r+i//16,i%16]))]=k
            for i,k in enumerate('*°■█'): G[str(bits(c[r+6,i]))]=k
            break
    G.pop('0',None); json.dump(G,open(GL,'w')); return len(G)
_G=None
def lines(im=None,rows=25):
    """the text screen as 25 lines of 80"""
    global _G
    if _G is None: _G={int(k):v for k,v in json.load(open(GL)).items()}
    F=(1<<144)-1; out=[]
    for r in cells(im,rows):
        t=''
        for c in r:
            b=bits(c); t+=' ' if not b else _G.get(b) or _G.get(F^b) or '~'
        out.append(t.rstrip())
    return out
def show(im=None):
    L=[re.sub('~{3,}','~~',l) for l in lines(im)]; print('\n'.join(l for l in L if l.strip('~ ')))
class CC(Hand):
    pass
    def bar(s,im=None):
        """the text on the red menu bar"""
        im=im or grab(); a=np.asarray(im.convert('RGB')).astype(int); out=''
        L=lines(im)
        for r in range(25):
            m=(a[r*16+2,:720]==(170,0,0)).all(-1); xs=np.where(m)[0]
            if len(xs)>20: return L[r][xs[0]//9:xs[-1]//9+1].strip('~ ')
        return None
    @staticmethod
    def moved(a,b):
        """has more changed than the blinking cursor?"""
        w=np.argwhere((a!=b).any(2)); return len(w)>0 and ((w.max(0)-w.min(0))>(3,9)).any()
    def quiet(s,rest=.25,limit=60):
        """waits until the picture stops changing"""
        t0=since=time.time(); last=None
        while time.time()-t0<limit:
            b=np.asarray(grab())
            if last is None or s.moved(b,last): last=b; since=time.time()
            elif time.time()-since>=rest: return round(since-t0,2)
            time.sleep(.03)
        raise Problem('the picture keeps changing')
    def menu(s,sub,item):
        """opens a submenu by its letter and moves the red bar to the item, then Enter"""
        for _ in range(6):
            s.key('Escape'); time.sleep(.15)
            if s.bar() is None and 'Select Function' in '\n'.join(lines()): break
        s.key(sub.lower()); s.quiet(.15); seen=[]
        for _ in range(30):
            b=s.bar()
            if b and b.startswith(item): s.key('Return'); s.quiet(.2); return
            seen.append(b); s.key('Down'); s.quiet(.1)
        raise Problem(f'no {item} in {sub}: {seen}')
    def say(s,*t):
        """types an answer and Return, one after the other"""
        for a in t:
            s.type(str(a)); time.sleep(.12); s.key("Return"); s.quiet(.3)
    def log(s):
        """what was printed since the last look, as clean text"""
        p=D+'/lpt.txt'; o=D+'/lpt.pos'
        try: k=int(open(o).read())
        except (OSError,ValueError): k=0
        t=open(p,'rb').read().decode('cp437') if os.path.exists(p) else ''
        if len(t)<k: k=0
        open(o,'w').write(str(len(t))); t=t[k:].replace('\r','').replace(' \x08',''); print('--- printed'); print(re.sub(r' -( -){5,}',' --',t).rstrip()); print('---')
    def prompt(s): return [l for l in lines()[19:25] if l.strip()]
    def set_prec(s,dist=".0001'",ang='0.1"'):
        for it,w in (('Distance prec',dist),('Angle prec',ang)):
            s.menu('s',it)
            for _ in range(6):
                if (s.bar() or '').strip().startswith(w): break
                s.key('Down'); s.quiet(.1)
            s.key('Return'); s.quiet(.2)
    def file(s,name):
        """Save ccc file under a name"""
        s.menu('f','Save'); print(s.prompt()); s.say(name); s.quiet(.4); print(s.prompt())
    def toggles(s,want='DLP'):
        """sets the toggles to exactly these letters: Azimuth Description Lines Printer Zenith"""
        for _ in range(6):
            s.key('Escape'); time.sleep(.15)
            if s.bar() is None and 'Select Function' in '\n'.join(lines()): break
        now=re.search(r'Toggles:([A-Z ]*?) +Mode',lines()[24]).group(1)
        for k in 'ADLPZ':
            if (k in now)!=(k in want): s.key('Alt_L+'+k.lower()); s.quiet(.1)
    def esc(s,n=1):
        for _ in range(n): s.key('Escape'); s.quiet(.15)
    def points(s,*P):
        """edit/enter Points: (number,north,east,elevation,description), the last two may be ''"""
        s.menu('e','edit/enter')
        for p in P: s.say(*p)
        s.esc(2)
    def draw(s,*L,cmd='Draw'):
        """Draw lines: each a list of point numbers; a curve is '-RP',EC"""
        s.menu('e',cmd)
        for l in L: s.say(*l); s.esc()
        s.esc(2)
    def layer(s,k,a,b):
        """Change layer: points a to b onto layer k (1 to 7)"""
        s.menu('s','Change')
        for _ in range(k-1): s.key('Down')
        s.key('Return'); s.quiet(.15); s.say(a,b); s.esc(3)
    def linetype(s,k,t):
        s.menu('s','linetY')
        for _ in range(k-1): s.key('Down')
        s.key('Return'); s.quiet(.15)
        for _ in range(t-1): s.key('Down')
        s.key('Return'); s.quiet(.15); s.esc(2)
    def plot(s,name):
        s.key('F10'); s.quiet(.6); hand.grab(640,480).save(f'{D}/pics/{name}.png'); s.key('Escape'); s.quiet(.3)
    def save(s,name):
        """plots, saves under the name, and says what was printed"""
        s.plot('cogo-'+name.lower()); s.menu('f','Save'); s.say(name); s.quiet(.5)
        if 'Overwrite' in '\n'.join(lines()): s.key('y'); s.quiet(.5)
        s.log()
        L=lines()
        if name not in L[1]: print('NOT SAVED?',s.prompt())
    def ask(s,*t):
        """like say, but prints each question before the answer"""
        q=''
        for a in t:
            now=' | '.join(l.strip('~ ') for l in s.prompt()[:-1] if l.strip('~ ')); print('?',now[-110:],'->',a)
            if a!='ok': s.type(str(a)); time.sleep(.08)
            s.key('Return'); s.quiet(.15)
        print('?',' | '.join(l.strip('~ ') for l in s.prompt() if l.strip('~ ')))
    def open(s,name):
        """Open ccc file: moves the bar to the file"""
        s.menu('f','Open')
        for _ in range(40):
            b=(s.bar() or '').strip()
            if b.startswith(name+'.'): s.key('Return'); s.quiet(.7); return
            s.key('Down'); s.quiet(.1)
        raise Problem(f'no {name} in the list')
    def pick(s,what,key='Down'):
        """moves the bar in an open box to a line that starts so, then Return"""
        for _ in range(25):
            if (s.bar() or '').strip('* ~').startswith(what): s.key('Return'); s.quiet(.3); return
            s.key(key); s.quiet(.1)
        raise Problem(f'no {what} here')
