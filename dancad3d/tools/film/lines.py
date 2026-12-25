# the work for each line of the script
def a0(): new(); s.edit(); color(10)                    # off camera: empty drawing, colour of the ground
def b1(): zoom(60,(5,-1,0))
def b2():
    s.root(); s.k('d',.7); s.k('m',.6); s.ask(1,.8); mark('x'); s.k('Right Right Right Right',.45); mark('z'); s.k('3 3 3 3',.45); mark('y'); s.k('Up Up Up Up',.55); time.sleep(1); s.k('z',.8); s.k('m',.6); s.ask(.1,.8); s.k('Escape',.6)
def b3():
    s.root(); s.k('d',.6); s.go(-4,1.5,11); s.k('Delete')
    for q in((14,1.5,11),(14,-1.5,-11),(-4,-1.5,-11),(-4,1.5,11)): s.go(*q); s.k('Insert')
    s.go(-4,0,0); s.k('Delete'); s.go(14,0,0); s.k('Insert'); s.root()
def c1(): color(14)
def c2(): s.root(); s.k('3 c',.7); s.k('Return',.6); s.go(-.75,-5.5,-.25); s.k('Escape',.7); s.k('Return',.6); s.go(-.25,2.5,.25); s.k('Escape',1)
def c3(): s.k('Return',1.2); s.k('Return',.6); s.k('Escape',.8); s.root()
def c4(): post2(); s.root()
def d0(): color(15)                                     # off camera
def d1(): s.root(); s.k('d',.6); s.k('b',.8); s.k('Return',.6); s.go(0,0,0); s.k('Escape',1.2)
def d2():
    s.go(0,-4.5,0); s.k('Delete')
    for q in((10,-4.5,0),(10,-.5,0),(0,-.5,0),(0,-4.5,0)): s.go(*q); s.k('Insert')
    for y in(-3.5,-2.5,-1.5): s.go(0,y,0); s.k('Delete'); s.go(10,y,0); s.k('Insert')
    s.go(0,-.5,0); s.k('Delete'); s.go(10,-4.5,0); s.k('Insert'); s.root()
def d3(): fence(); s.root(); zoom(42,(5,-1,0))
def e1(): view('t'); time.sleep(1.5); view('i'); time.sleep(1.5)
def e2(): view('s'); zoom(60,(0,-1,0))
def f1(): turn(4,21.5)
def f2(): turn(4,68.5)
def f3(): place(4,(0,-.9,0))
def g1(): place(4,(0,0,.25)); turn(4,-90); s.root()
def g2(): turn(4,-90); s.root()
def g3a(): color(12); view('f'); zoom(130,(.5,-1.5,.25)); s.root()      # off camera
def g3():
    s.root(); s.k('d',.6); s.k('b',.6); s.k('Return',.5); s.go(-.25,0,.25); s.k('Escape',1.2)
    for y in(-4.25,-.75): s.go(-.25,y,.25); s.k('Delete'); s.go(0,y,.25); s.k('Insert')
    s.root()
def g4(): turn(4,90); s.root(); view('f'); zoom(60,(5,-2,0))   # off camera: shut, and seen from the front
def h1(): s.root(); dim(); s.root()
def j1(): s.main(); s.edit(); s.root(); s.k('b',.9); s.k('Escape',.3); s.type('3D\\GATE.3DE\n'); time.sleep(2); s.root()
def i1():
    s.main(); s.k('p',.8); s.k('Return',.9); s.k('n',.5)
    for v in (-20,30,0,70,60,1,-5,1): s.ask(v,.35)
    s.k('Return',1); s.k('n',.5)
    for v in (0,-5,0,1,1,0,0): s.ask(v,.35)
    s.k('Return',1); s.k('c',1.5)
def i2(): [s.k('plus' if 0 else 'KP_Add',.5) for _ in range(12)]; time.sleep(1); [s.k('KP_Subtract',.5) for _ in range(12)]
def j2():
    s.main(); s.k('w',.8); s.k('a',1)
    s.type(open(D+'/OPEN.MAC').read().replace('\r','').rstrip('\n')); time.sleep(1); s.k('F1',.8); s.k('w',.8); s.k('Escape',.3); s.type('MAC\\OPEN.MAC\n'); time.sleep(1)
    if 'overwrite' in ' '.join(screen()): s.k('Return',1)
    s.k('F1',.8); s.k('q',1); s.k('y',1.5)
def j3(): s.main(); s.k('r',.8); s.ask('MAC\\OPEN.MAC',8); s.k('b',.3); time.sleep(8)
def j4(): s.k('Return',1.2); s.k('q',1.5)
def k1():
    s.main(); s.k('h',.8); s.k('p',.8); s.k('p',.8); s.ask('DRIVERS\\DXF.PLT',.8); s.k('Return',.8); s.k('n',.5)
    for v in (0,-90,0,'1E18',60,1,0,0): s.ask(v,.35)
    s.k('Return',2); shot('kk'); s.k('space',1.5); s.k('Return',3); s.main()
def go(*F):
    for f in F.__iter__():
        t=time.time(); f(); d=time.time()-t; shot(f.__name__); L=lines(None,24,25); print('%-4s %5.1f s  %s'%(f.__name__,d,L[0] if L else ''))

def plus():
    for _ in range(12): s.k('KP_Add',.75)
    time.sleep(1.2)
    for _ in range(12): s.k('KP_Subtract',.75)
def round_():
    time.sleep(3)
    for _ in range(20): s.k('KP_Add',.75)
def j1b():
    s.root(); s.k('b',.9); s.k('Escape',.3); s.type('3D\\GATE.3DE\n'); time.sleep(2)
    if 'Overwrite' in ' '.join(lines(None,5,21)): raise Problem('old GATE files are still there')
    s.root()
def play(): s.main(); s.k('r',.8); s.ask('MAC\\OPEN.MAC',7); s.k('b',.3); time.sleep(16)
def out(): s.k('Return',1.2); s.k('q',1.5); s.main()
def closing():
    s.main(); s.k('p',.8); s.k('Return',.9); s.k('Return',1); s.k('Return',1); s.k('c',1.5); time.sleep(4); mark('turn')
    for _ in range(4): s.k('KP_Add',.75)
    time.sleep(2)
    for _ in range(4): s.k('KP_Subtract',.75)
