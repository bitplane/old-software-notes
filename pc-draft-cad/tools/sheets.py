# sheets.py - on the emulator machine: makes the plain test drawings, each with a few objects at known places. Positions are drawing units (1/16 inch); x goes right, y goes DOWN
import time
def style(s,n): s.keys('F6','l',wait=.4); s.ask(n)
def width(s,n): s.keys('F6','w',wait=.4); s.key('Control_L+End'); s.type(f'{n*s.unit:.4f}'); s.key('Return'); time.sleep(.3); s.key('Escape')
def new(s,name,at): s.go2(*at); s.key('n'); time.sleep(.35); s.type(name); s.key('Return'); time.sleep(.35)
def dline(s,a,b,e1,e2): s.pts('Alt_L+l',a,b); time.sleep(.25); s.ask(e1); s.ask(e2)
def text(s,at,t,angle=0,scale=1): s.go2(*at); s.key('t'); time.sleep(.35); s.type(t); s.key('Return'); time.sleep(.3); s.ask(angle); s.ask(scale)
def multi(s,k,*p): s.pts(k,*p); s.key('Escape'); time.sleep(.4)
def shapes(s):
    s.pts('l',(14800,13100),(15000,13200)); s.pts('b',(15100,13100),(15300,13200)); s.pts('c',(15500,13160),(15580,13160)); s.pts('i',(15700,13200),(15780,13120),(15860,13200))
    s.pts('a',(16000,13200),(16100,13200),(16000,13100)); s.pts('Alt_L+a',(16300,13200),(16380,13200),(16300,13100)); s.pts('e',(16500,13100),(16800,13200))
    s.pts('y',(14800,13500),(15100,13500),(14900,13400)); multi(s,'m',(15200,13400),(15300,13500),(15400,13400),(15500,13500)); multi(s,'Control_L+v',(15600,13400),(15700,13500),(15800,13400),(15900,13500))
    s.pts('l',(16000,13400),(16200,13500)); s.go2(16100,13400); s.keys('F2','p',wait=.4)
def ends(s):
    for i in range(16): x,y=14800+i%4*500,13160+i//4*200; dline(s,(x,y),(x+300,y),i//4,i%4)
    for i in range(4): dline(s,(14800+300*i,14000),(14800+300*i,14300),i,i)
    dline(s,(16100,14000),(16400,14300),1,2)
def styles(s):
    for i in range(1,8): style(s,i); s.pts('l',(14800,13000+100*i),(15600,13000+100*i))
    style(s,2); s.pts('b',(14800,13900),(15000,14100)); s.pts('c',(15200,14000),(15300,14000)); style(s,3); s.pts('a',(15600,14000),(15700,14000),(15600,13900)); style(s,1)
    for i,w in enumerate((1,2,4,8,16,32)): width(s,w); s.pts('l',(15800,13100+100*i),(16600,13100+100*i))
    s.pts('b',(15800,13900),(16000,14100)); s.pts('c',(16300,14000),(16400,14000)); width(s,1)
def texts(s):
    text(s,(14800,13200),'ABCDEFGHIJKLMNOPQRSTUVWXYZ',0,.8); text(s,(14800,13300),'abcdefghijklmnopqrstuvwxyz',0,.8); text(s,(14800,13400),'0123456789 !"#$%&\'()*+,-./',0,.8); text(s,(14800,13500),':;<=>?@[\\]^_`{|}~',0,.8)
    text(s,(14800,13700),'Half',0,.5); text(s,(15000,13700),'One',0,1); text(s,(15200,13700),'Three',0,3)
    for i,a in enumerate((0,45,90,180,270,-30)): text(s,(14960+320*i,14200),'Turn',a,1)
def dims(s):
    s.dim('h',(14800,13100),(15200,13200),(15000,13400),'1'); s.dim('v',(15500,13100),(15600,13500),(15800,13300),'.5'); s.dim('h',(16000,13400),(16160,13400),(16000,13200),'.6')
    s.pts('l',(14800,13800),(15120,13960)); s.go2(14900,14200); s.keys('d','h','e',wait=.4); s.ask('1'); s.pts('l',(15600,13800),(15920,13960)); s.go2(16100,13900); s.keys('d','v','e',wait=.4); s.ask('1')
def fills(s):
    """two tiles of our own, used as patterns"""
    new(s,'tile',(14800,13100)); s.pts('l',(14800,13100),(14840,13140)); s.pts('l',(14840,13100),(14800,13140)); time.sleep(.2)
    new(s,'ring',(15000,13100)); s.pts('c',(15020,13120),(15036,13120)); s.pts('b',(15000,13100),(15040,13140)); time.sleep(.2)
    new(s,'areas',(14800,13400))
    for i,(a,b) in enumerate((((14800,13400),(15200,13700)),((15400,13400),(15810,13690)))):
        s.pts('Alt_L+f',a,b); time.sleep(.6)
        w=[(r,c,l) for r,c,l in s.rows() if 'tile' in l or 'ring' in l]; print(w)
        for _ in range(i): s.key('Down'); time.sleep(.2)
        s.key('Return'); time.sleep(.6)
    s.pts('b',(14800,13400),(15200,13700))
def layers(s):
    s.pts('b',(14800,13100),(15200,13300)); time.sleep(.2)
    s.keys('F3','d',wait=.6); s.type('layertst'); s.key('Tab'); time.sleep(.2); s.type('first'); s.key('Return'); time.sleep(.2); s.keys('Escape',wait=.5)
    s.go2(15400,13100); s.key('Alt_L+n'); time.sleep(.4); s.type('hidden'); s.key('Return'); time.sleep(.4); s.type('disc'); s.key('Return'); time.sleep(.4); s.pts('c',(15600,13200),(15700,13200)); time.sleep(.2)
    s.keys('F3','d',wait=.6); s.key('Tab'); s.key('Return'); time.sleep(.2); s.key('Up'); time.sleep(.2); print(s.base()[3:5]); s.keys('Escape',wait=.5)
    s.go2(16000,13100); s.key('Alt_L+n'); time.sleep(.4); s.type('third'); s.key('Return'); time.sleep(.4); s.type('slope'); s.key('Return'); time.sleep(.4); s.pts('l',(16000,13100),(16400,13300)); text(s,(16000,13500),'Layer 3')
    s.keys('F6','e',wait=.4); s.ask('.125'); time.sleep(.4)
    s.keys('Shift_L+F3',wait=.6); s.keys('z',wait=.4); s.ask('.5'); time.sleep(.4)
def objects(s):
    new(s,'arrow',(15000,13300)); s.pts('l',(15000,13300),(15000,13100)); s.pts('l',(15000,13100),(15080,13180)); s.pts('l',(15000,13100),(14960,13140)); s.pts('a',(15100,13300),(15160,13300),(15100,13240)); text(s,(15000,13360),'Go',0,.5)
    for x,y,a,k in ((15400,13300,30,None),(15800,13300,90,None),(16200,13300,None,2),(16600,13300,-45,.5),(15000,13900,180,1.25)):
        s.go2(x,y); s.obj('c'); time.sleep(.5)
        if a is not None: s.obj('r'); s.ask(a)
        if k: s.obj('s'); s.ask(k)
        time.sleep(.4)
    s.go2(15800,13900); s.obj('l'); time.sleep(.4); s.type('mirrored'); s.key('Return'); time.sleep(.5); s.obj('x'); time.sleep(.5)
SHEETS=dict(SHAPES=shapes,DBLENDS=ends,STYLES=styles,TEXT=texts,DIMS=dims,FILLS=fills,LAYERS=layers,OBJECTS=objects)
def make(s,name,shot=None):
    s.keys('Escape','Escape',wait=.3); s.clear(); s.keys('Shift_L+F1',wait=.4); t=time.time(); SHEETS[name](s); time.sleep(.5)
    if shot: shot(name)
    s.file('d','s',f'DWG\\{name}.DWG'); s.file('c','s',f'{name}.CAV'); s.file('o','s',f'LIB\\{name}.LIB'); print(name,round(time.time()-t),'s')
def curves(s):
    s.pts('y',(14800,14400),(16600,14400),(15400,13200)); s.pts('y',(14800,14600),(15600,14600),(16400,14500))
    multi(s,'Control_L+v',(14800,13200),(15000,13600),(15300,13300),(15360,13900),(15900,13700),(16200,13100),(16500,13400))
    multi(s,'Control_L+v',(14900,13900),(15100,14200),(15200,13900)); multi(s,'Control_L+v',(16500,13700),(16800,13900))
SHEETS['CURVES']=curves
def slants(s):
    for i,(dx,dy) in enumerate(((400,100),(300,300),(100,400),(-100,400),(-400,100),(300,-200))): dline(s,(15000+300*i,13500),(15000+300*i+dx,13500+dy),i%4,(i+1)%4)
SHEETS['SLANTS']=slants
