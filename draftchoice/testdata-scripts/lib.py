import time
def H(s): s.home()
def cmd(s,keys,*pts,wait=.25): s.home(); s.keys(keys); time.sleep(wait); s.xy(*pts) if pts else None
def line(s,a,b): cmd(s,'dl',a,b); s.home()
def box(s,a,b): cmd(s,'db',a,b); s.home()
def circle(s,c,p): cmd(s,'dcp',c,p); s.home()
def sel(s,keys,a='2,2',b='268,188',w=.4): s.home(); s.keys(keys); time.sleep(.3); s.win(a,b); time.sleep(w)
def save(s,dos):
    s.home(); s.file('fs',dos); time.sleep(.3)
    if s.window(): s.key('y'); time.sleep(.6)
    s.home()
    from studio import text,Problem
    t=' '.join(text()[:2])
    if dos[:7] not in t: raise Problem('not saved as '+dos+': '+t)
def pic(s,name):
    from studio import grab
    s.home(); s.keys('iu'); s.still(.4); s.home(); s.move(600,470,3); time.sleep(.2); grab().crop((3,47,610,452)).save(W+f'/shots/{name}.png')
def style(s,name=None,thick=None,space=None):
    from studio import Problem,words
    s.home(); s.keys('os'); time.sleep(.3)
    if not s.window(): raise Problem('no style window')
    if thick: s.key(thick); time.sleep(.2)
    if name: s.key('l'); time.sleep(.4); s.choose(name,(200,110,380,240),(392,(118,229))); time.sleep(.3)
    if space is not None: s.key('p'); time.sleep(.2); s.type(f'{space}\n'); time.sleep(.2)
    s.key('o'); time.sleep(.3); s.home()
def fill(s,name=None,seethru=None):
    s.home(); s.keys('of'); time.sleep(.4)
    if seethru is not None: s.click(401 if seethru else 297,300); time.sleep(.2)
    if name is None: s.pick('NONE',(400,200,480,260))
    else: s.choose(name,(50,100,150,300),(158,(114,284)))
    time.sleep(.3); s.home()
def hatch(s,name):
    s.home(); s.keys('oh'); time.sleep(.4); s.choose(name,(200,105,380,240),(396,(115,229))); time.sleep(.3); s.home()
def pick(s,*pts):
    s.still()
    if not s.lit('Pk'): s.key('F4'); time.sleep(.3)
    for p in pts: s.pt(*p); time.sleep(.5)
