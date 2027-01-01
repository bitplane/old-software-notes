from hf import *; from v3 import *
D_=os.path.expanduser('~/work/hullform')
def ortho_pic(s,name,butt=2,wl=3,sec='y'):
    s.ortho(2,sec=sec,butt=butt,wl=wl); s.still(.5,20); im=grab(); im.save(f'{D_}/pics/{name}.png'); SHOTS.append(im.resize((320,240)))
    s.key('space'); time.sleep(.4); s.main()
def base():
    """the base hull: stem of zeros at -0.001, then sections at 0, 2 and 4; top edge, corner, keel"""
    st=[(0,.3,0,0),(0,-.1,0,1),(0,-.2,0,1)]; m=[(.5,.3,0,0),(.4,-.1,0,1),(0,-.2,0,1)]
    return [[-.001,[list(r) for r in st]]]+[[x,[list(r) for r in m]] for x in (0,2,4)]
def ch(h,sec,line,col,v):
    """one number changed: section sec (1 = stem), line, col 0 out, 1 height, 2 side control, 3 vertical control"""
    r=list(h[sec-1][1][line-1]); r[col]=v; h[sec-1][1][line-1]=r; return h

class Q(V3):
    """V3 without the long fixed waits"""
    def main(s):
        for i in range(14):
            t='\n'.join(text())
            if 'Exit requested' in t: s.say('n'); time.sleep(.3); continue
            if MAIN in t and 'MAIN MENU' in t:
                time.sleep(.15)
                if '\n'.join(text())==t: return
                continue
            s.key('Return'); t0=time.time()
            while time.time()-t0<1.2 and '\n'.join(text())==t: time.sleep(.05)
            time.sleep(.1)
        raise Problem('no main menu: '+t)
    def using(s,name):
        t='\n'.join(text())
        if f'Currently using hull: {name}\n' not in t+'\n': raise Problem(f'{name} is not the open hull:\n{t[:400]}')
    def load(s,name):
        s.main(); s.say(1,'Write hull lines to file'); s.say(1,'Enter file name'); s.say(name); time.sleep(.4); s.main(); s.using(name)
    def save(s,name):
        s.main(); s.say(1,'Write hull lines to file'); s.say(2,'Enter file name'); s.type(name); s.key('Return'); t=''
        t0=time.time()
        while time.time()-t0<10:
            t='\n'.join(text())
            if '(Y/N)' in t: s.say('y'); time.sleep(.3)
            if 'written' in t: break
            time.sleep(.1)
        t='\n'.join(text()); s.main(); return t
    def change(s,sec,values):
        """in the open hull: {'2.4':.5,...} typed into section sec (1 = stem); 0.0 is its position"""
        s.main(); s.say(2,'Re-section hull'); s.say(3,'Edit section parameters directly'); s.say(1,'Enter section number'); s.say(sec,'Current section: '); s.say(4,'Enter index')
        for k,v in values.items(): s.type(f'{k} {num(v)}\n'); time.sleep(.25)
        s.say('','Edit section parameters directly'); s.say('','Re-section hull'); s.main()
def wr(h): return h
