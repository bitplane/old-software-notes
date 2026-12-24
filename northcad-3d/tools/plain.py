import time
P=1000
D1={'EMPTY':lambda s:None}
def one(s): s.lines((100,200,300),(1100,-400,700))
def axes(s):
    for c,p in((1,(1000,0,0)),(2,(0,2000,0)),(3,(0,0,3000))): s.color(c); s.lines((0,0,0),p)
def colors(s):
    for c in range(16): s.color(c); s.lines((-1500+200*c,0,-1000),(-1500+200*c,0,1000))
def cube(s):
    s.color(6); s.lines((-500,-500,-500),(500,-500,-500),(500,500,-500),(-500,500,-500),(-500,-500,-500),(-500,-500,500),(500,-500,500),(500,500,500),(-500,500,500),(-500,-500,500))
    s.color(12)
    for x,y in((500,-500),(500,500),(-500,500)): s.lines((x,y,-500),(x,y,500))
def limits(s):
    s.color(1); s.lines((0,0,0),(1,0,0)); s.color(2); s.lines((0,0,0),(0,0,0)); s.color(3); s.lines((123,-456,789),(-987,654,-321))
    s.color(5); s.lines((-7000,0,0),(7000,0,0)); s.lines((0,-7000,0),(0,7000,0)); s.lines((0,0,-7000),(0,0,7000))
def view(s,rot,tip,by=10):
    """turns the view to rot, tip from what it is now"""
    s.item('XYZ VP'); 
    if by!=10: s.k('F9'); s.type(f'{by}\n')
    w=s.screen(); r=int(w[w.index('Rotation:')+1]); t=int(w[w.index('Tip:')+1])
    dr=(rot-r)//by; dt=(tip-t)//by
    if dr: s.k(f"{'Right' if dr>0 else 'Left'}*{abs(dr)}",wait=.2)
    if dt: s.k(f"{'Up' if dt>0 else 'Down'}*{abs(dt)}",wait=.2)
    print(s.screen()); s.k('Return'); time.sleep(.5)
def palette(s):
    for n,(c,steps) in enumerate(((1,1),(2,2),(3,-3),(8,10))):
        s.color(c); s.lines((-1000,0,500*n),(1000,0,500*n)); s.item('COLORS'); s.item('COLR-FORE'); s.item(str(c)); s.k(f"{'Right' if steps>0 else 'Left'}*{abs(steps)}"); s.k('Return'); s.item('Cancel')
    s.item('COLORS'); s.item('COLR-BACK'); s.item('11'); s.item('MODEL')
def settings(s):
    s.color(9); s.lines((0,0,0),(1000,0,0),(1000,1000,0),(1000,1000,1000)); s.k('F8'); s.item('LINES'); s.k('F2','d','o','t'); s.unit(37) if 0 else s.k('F9'); s.type('37\n'); s.k('Escape')
    view(s,30,20); s.k('z'); s.k('4','Right','Up','Escape',wait=.4)
    s.item('MOVE'); s.item('SPEC'); s.type('77\n'); s.item('SCALE'); s.item('SPEC'); s.type('.8\n'); s.item('MODEL')
def moved(s):
    s.color(1); s.lines((-1000,-1000,-1000),(1000,1000,1000)); s.item('MOVE'); s.item('200')
    for d in('RIGHT','FORWARD','UP'): s.item(d)
    s.item('MODEL')
def scaled(s):
    s.color(1); s.lines((-1000,-1000,-1000),(1000,1000,1000)); s.item('SCALE'); s.item('.50'); s.item('WIDTH'); s.item('SMALLER'); s.item('LENGTH'); s.item('LARGER'); s.item('.75'); s.item('HEIGHT'); s.item('SMALLER'); s.item('MODEL')
