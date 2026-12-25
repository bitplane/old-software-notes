import gvf; NAME='OVEN'
t0=time.time()
def tick(n): print(f'{time.time()-t0:6.1f}s',n)
def newest(n=6): b=open(f'{D}/c/COPY/{NAME}.GVF','rb').read(); R=[(k,F,r) for k,F,r in gvf.read(b) if k in(30,31)]; return R[-n:]
def ext(n):
    P=[p for k,F,r in newest(n) for q in r for p in q[2]]; return [round(f(p[i] for p in P),2) for f in(min,max) for i in range(3)]
def zoom(z,P): s.cad('z','l'); s.wait('level','evel'); s.type(z); time.sleep(.3); s.key('Return'); s.still(); s.at(P); s.still(20,.4); s.out(); s.cad('r','a'); s.still(20,.4)
def turn(edge,sides,angle,a,b):
    s.cad('s','r'); s.still(); s.key('s'); s.still(); s.type(f'{sides}\n'); s.still(); s.key('e'); s.still(); s.type(f'{angle}\n'); s.still(); s.key('c'); s.still(); s.snap(edge); s.at(a,b); s.still(20,.5); s.out()
at0=PC.at; HOW=['a']
def at1(s,*P,how=None): at0(s,*P,how=how or HOW[0])
PC.at=at1
def undo(n):
    s.cad('m','d')
    for i in range(n): s.key('f'); s.still()
    s.key('Return'); s.still(20,.4); s.out()
def side(): s.view('i','y')
def outline(a,b,q):
    """the dome's outline in the plane x=0 seen from the right: angles a to b, and the end line at the angle q"""
    for r in (24,20): s.curve('r',(0,0,40),(0,r,40),s=round((b-a)/22.5),t=a,e=b)
    c,d=math.cos(math.radians(q)),math.sin(math.radians(q)); s.line((0,round(24*c,4),round(40+24*d,4)),(0,round(20*c,4),round(40+20*d,4))); s.last('o',(0,0,40))
def outline(a,b,q):
    """the dome's outline in the plane x=0 seen from the right: angles a to b, and the end line at the angle q"""
    for r in (24,20): s.curve('r',(0,0,40),(0,r,40),s=round((b-a)/22.5),t=a,e=b)
    c,d=math.cos(math.radians(q)),math.sin(math.radians(q)); s.line((0,round(24*c,4),round(40+24*d,4)),(0,round(20*c,4),round(40+20*d,4))); s.last('o',(0,0,40))
def layer(n): s.cad('a','c'); s.type(n+'\n'); s.still(); print(top())
def recs(n): print([(k,F['layer'],F['fg'],len(r)) for k,F,r in newest(n)])
UP=((0,0,0),(0,0,1)); DN=((0,0,1),(0,0,0))
def sel(i,name):
    s.cad('a','s'); s.still()
    for k in range(12): s.key('Up'); time.sleep(.08)
    for k in range(i-1): s.key('Down'); time.sleep(.08)
    s.key('Return'); s.still(); print(top())
    if name not in top(): shot('sel')
TOP=(0,-15.556,55.556)
def tube(a,b,z,h,edge):
    x0,y0=a; x1,y1=b; s.line(*[(x,y,z) for x,y in((x0,y0),(x1,y0),(x1,y1),(x0,y1),(x0,y0))]); s.line(*[(x,y,z) for x,y in((-4,-27),(4,-27),(4,-23),(-4,-23),(-4,-27))]); s.last('c',(0,y0+1,z)); s.thick(edge,h); print(ext(10))
def busy(n=170):
    e=time.time()+n
    while time.time()<e and 'La=' not in top(): time.sleep(.3)
    s.still()
def hid(cmd):
    s.cad('r',cmd); s.wait('Newsort'); s.key('n'); s.still(); s.key('t'); time.sleep(1); busy()
def pix(P):
    w=gvf.header(open(f'{D}/c/COPY/{NAME}.GVF','rb').read())['windows'][0]; sys.path.insert(0,D); from proj import flat,turn; q=flat(turn([P],w['rot']),w)[0]; return round(q[0]),round(q[1])
def box3(P,Q):
    s.wait('orner'); p,q=P,Q; w=s.where(); print('cursor',w,'to',p,q); s.go(w,p); s.still(); s.key('Return'); s.wait('pposite'); s.still(); s.go(p,q); s.still(); s.key('Return')
def lock(*rows):
    s.cad('a','l'); s.still()
    for r in rows:
        for k in range(8): s.key('Up'); time.sleep(.08)
        for k in range(r-1): s.key('Down'); time.sleep(.08)
        s.key('Return'); s.still(); print(top())
    shot('lk'); s.key('Escape'); s.still(20,.5); print(top())
def top6(): s.line((0,0,64),(0,-9.184,62.173),(0,-16.971,56.971),(0,-14.142,54.142),(0,-7.654,58.478),(0,0,60)); s.last('o',(0,0,64))
def arcs():
    for r in (24,20): s.curve('r',(0,0,40),(0,r,40),s=4,t=0,e=90)
    s.last('o',(0,0,40))
CUT=[(24,40),(22.173,49.184),(16.971,56.971),(9.184,62.173),(0,64),(-9.184,62.173),(-16.971,56.971),(-14.142,54.142),(-7.654,58.478),(0,60),(7.654,58.478),(14.142,54.142),(18.478,47.654),(20,40),(24,40)]
def cut(): s.line(*[(0,y,z) for y,z in CUT]); s.last('c',(0,22,41))
def fx(x,z): return round(311.5+3.765*x),round(247.5-3.765*(z-42))
def world(): s.rotate(*iso(30,25)); zoom('1.1',(0,0,42))
def loadn(i):
    s.k('Alt_L+f',.4); s.still(); s.key('l'); s.still(20,.4); s.key('Return'); s.still(20,.4)
    for k in range(12): s.key('Up'); time.sleep(.06)
    for k in range(i): s.key('Down'); time.sleep(.06)
    s.key('Return'); s.still(20,.5); time.sleep(1); print('loaded',text()[-1:]); s.edit()
def run_(): s.dos(); s.type('PRCAD\n'); time.sleep(1.5); s.start(); s.key('Escape'); s.still()
