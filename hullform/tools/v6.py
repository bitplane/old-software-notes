"""v6.py - the Hullform 6 demo on top of hf.py"""
from hf import *
class V6(Hand):
    def esc(s,n=3):
        for i in range(n): s.key('Escape'); time.sleep(.2)
    def menu(s,m,*items):
        s.key('Alt_L+'+m); time.sleep(.45)
        for i in items: s.key(i); time.sleep(.5)
    def form(s,*vals,ok=True):
        """fills the boxes one after the other with Tab; None leaves one as it is, and a key name in <> is pressed"""
        for v in vals:
            if v is not None: s.type(str(v)); time.sleep(.1)
            s.key('Tab'); time.sleep(.15)
    def open(s,name):
        s.esc(4); s.menu('f','o'); time.sleep(.4); s.type(name); s.key('Return'); time.sleep(1.2)
    HEAD=dict(f='New',e='New section',v='General',s='Settings',d='Speed',p='Lines',t='Add tank',r='Add program',c='Plotter',h='Using')
    def left(s): return [t for t,x,y in words(None,(0,18,640,480)) if x<20]
    def esc(s,n=0):
        """closes boxes and prompts; the last menu always stays on the left"""
        for i in range(10):
            s.key('Escape'); time.sleep(.3)
            if i and not any('Cancel' in l or 'Enter' in l or 'Redr' in l for l in text()): return
        raise Problem('a box stays open')
    def menu(s,m,*items):
        s.key('Alt_L+'+m); t0=time.time()
        while not any(t.startswith(s.HEAD[m]) or t[1:]==s.HEAD[m][1:] for t in s.left()):
            if time.time()-t0>4: raise Problem('menu '+m+' did not open: %s'%s.left())
            time.sleep(.05)
        for i in items: time.sleep(.25); s.key(i); time.sleep(.35)
    def open(s,name):
        s.esc(); s.menu('f','o'); time.sleep(.5); s.type(name); s.key('Return'); t0=time.time()
        while not any(t.replace('  ',' ')==f'HULL: {name}' for t in s.left()):
            if time.time()-t0>6: raise Problem(f'{name} did not open: {s.left()}')
            time.sleep(.05)
        time.sleep(.3)
