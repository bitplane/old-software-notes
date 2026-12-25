# the film's steps, one function for each line of the script. The hand runs at SPEED 1
def color(c):
    """Lines edit > Line style > Next: the colour of the lines to come"""
    s.root(); s.k('l l n',.5); s.type(str(c)+'\n'); time.sleep(.4); s.k('Return Return Return Return Return Return',.22); s.k('Escape',.4); s.root()
def zoom(n,at):
    s.root(); s.k('d',.5); s.k('s',.6); s.ask(n); s.go(*at); s.k('KP_Multiply',.8); still(); s.k('Escape',.4)
_k=s.k
def k2(keys,wait=.45):
    if keys in('Delete','Insert'): time.sleep(.2)
    _k(keys,wait)
s.k=k2
def el(cmd,n):
    s.root(); s.k('e '+cmd,.6); s.k('e',.6); s.ask(n)
def turn(n,a):
    el('r',n); s.k('c',.6); s.ask(0,.4); s.ask(a,.4); s.ask(0,.6); s.k('Return',.8); still()
def place(n,p,cmd='o'):
    el(cmd,n); s.k('n',.6); s.k('Return',.5); s.go(*p); s.k('Escape',.8); still()
def view(v): s.root(); s.k('v '+v,.8); still()
def ground():
    color(10); s.root(); s.k('d',.6); s.go(-4,1.5,11); s.k('Delete')
    for q in((14,1.5,11),(14,-1.5,-11),(-4,-1.5,-11),(-4,1.5,11)): s.go(*q); s.k('Insert')
    s.go(-4,0,0); s.k('Delete'); s.go(14,0,0); s.k('Insert'); s.root()
def post():
    color(14); s.root(); s.k('3 c',.6); s.k('Return',.5); s.go(-.75,-5.5,-.25); s.k('Escape',.6); s.k('Return',.5); s.go(-.25,2.5,.25); s.k('Escape',.8); s.k('Return',.9); s.k('Return',.5); s.k('Escape',.6)
def post2(): place(2,(10.75,2.5,.25),'c'); s.k('n',.6)
def gate():
    color(15); s.root(); s.k('d',.6); s.k('b',.6); s.k('Return',.5); s.go(0,0,0); s.k('Escape',1.2)
    s.go(0,-4.5,0); s.k('Delete')
    for q in((10,-4.5,0),(10,-.5,0),(0,-.5,0),(0,-4.5,0)): s.go(*q); s.k('Insert')
    for y in(-3.5,-2.5,-1.5): s.go(0,y,0); s.k('Delete'); s.go(10,y,0); s.k('Insert')
    s.go(0,-.5,0); s.k('Delete'); s.go(10,-4.5,0); s.k('Insert'); s.root()
def fence():
    color(14); s.root(); s.k('d',.6); s.k('b',.6); s.k('Return',.5); s.go(-.75,0,0); s.k('Escape',1.2)
    for y in(-4.5,-3,-1.5): s.go(-.75,y,0); s.k('Delete'); s.go(-4,y,0); s.k('Insert')
    s.root(); place(5,(14,0,0),'c'); s.k('n',.6)
def hooks():
    color(12); s.root(); s.k('d',.6); s.k('b',.6); s.k('Return',.5); s.go(-.25,0,.25); s.k('Escape',1.2)
    for y in(-4.25,-.75): s.go(-.25,y,.25); s.k('Delete'); s.go(0,y,.25); s.k('Insert')
    s.root()
def dim():
    s.root(); s.k('c d',.6); s.k('Return',.5); s.go(-.25,-6.5,0); s.k('Escape',.6); s.k('Return',.5); s.go(10.25,-6.5,0); s.k('Escape',.8)
    s.k('y',.6); s.type('11\n'); time.sleep(.4); s.k('Return Return Return Return Return Return',.22); time.sleep(.4)
    s.k('x',.7); s.k('n',.6)
    for v in(.9,.6,.5,0,1): s.ask(v,.35)
    s.k('Return',.7); s.k('Return',.7); s.k('Return',.7); s.k('Return',.7); s.k('Return',.7); still()
def new(): s.main(); s.k('i',1); s.k('y',1.5); s.main()
def lap(f,*a):
    t=time.time(); f(*a); print('%-12s %5.1f s  %s'%(f.__name__,time.time()-t,' '.join(lines(None,24,25)))); shot(f.__name__)
def dxf():
    s.main(); s.k('h',.8); s.k('p',.8); s.k('p',.8); s.ask('DRIVERS\\DXF.PLT',.8); s.k('Return',.8); s.k('n',.5)
    for v in (0,-90,0,'1E18',120,1,0,2): s.ask(v,.4)
    s.k('Return',2)
