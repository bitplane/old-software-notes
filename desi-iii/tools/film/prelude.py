def show(q=''): print(q,'|',s.say(),'|',s.menu()[:14],where() and where()[2],flush=True)
def new(n):
    s.open(new=n); s.switch('ortholong',False)
def dm(*a,**k):
    s.dim(*a,**k); print(a,k)
    for q in s.asked: print('    ',q,flush=True)
def con(*p):
    for q in p:
        if '\\' in q: s.at(q)
        else: s.pick(q)
        time.sleep(.45)
def step(n): print(n,'|',s.say(),'|',s.menu()[:3],where() and where()[2],flush=True)
def both(name): s.export('ascii',name.upper()+'.ASC',which=name); s.export('binary',name.upper()+'.DIN',which=name); print('exported',name,flush=True)
def num(q): s.go(-14,9); time.sleep(.3); s.type('n\n'); time.sleep(.4); s.type(q+'\n'); time.sleep(.5)
def off():
    if s.say().rstrip().endswith(':') and not s.menu(): s.type('m\n'); time.sleep(.4)
    for i in range(8):
        m=s.menu()
        if ' or [' in s.say() and i<2:  s.key('Return'); time.sleep(.6); print('list end:',s.say(),s.menu()[:12]); continue
        if 'No modification' in m: s.pick('No modification'); time.sleep(.6); print('no mod:',s.say(),s.menu()[:12]); continue
        if not m and 'BEGIN POINT of the L' in s.say(): return
        if 'Ok' in m or where() and 'Cancel' in m: s.press_on('Cancel',nth=m.count('Cancel')-1)
        elif 'Cancel' in m and not where(): s.pick('Cancel')
        elif m and not where() and i%2==0: s.press()
        else: s.press(3)
        time.sleep(.6)
    print('off:',s.say(),s.menu()[:6])
def go(c,*steps,name=None):
    print('==',c,flush=True)
    try:
        if c: s.cmd(c); time.sleep(.8)
        for q in steps:
            if isinstance(q,tuple) and len(q)==2: s.on_item(*q)
            elif q=='yes': s.press()
            elif q=='ok': s.ok()
            elif q[:4]=='box ': s.press_on(q[4:])
            elif q=='no': s.press(3)
            elif q[:2] in ('xr','yr'): num(q)
            elif '\\' in q or q[0]=='x': s.at(q)
            elif q.startswith('key'): s.type(q[4:]+'\n')
            else: s.pick(q)
            time.sleep(.7); print('  ',q,'->',s.say(),'|',s.menu()[:12],where() and where()[2],flush=True)
        shot(name or c or 'go')
    except Problem as e: print('  !!',str(e)[:200]); shot((name or c)+'_bad')
    try: off()
    except Problem as e: print('  !!off',str(e)[:120])
def grp(a,b,origin,n='11',angle='30',then='0.001\\0',one=None):
    """copies turned round a point: box a to b, or one item at the place one"""
    pos=dict(translate=(305,408),copy=(305,434),rotate=(305,459),repeated=(346,483))
    s.cmd('group'); time.sleep(.6)
    if one: s.pick('One item'); time.sleep(.4); s.on_item(*one); s.press(); time.sleep(.6)
    else: s.pick('One area'); time.sleep(.4); area(a,b)
    if 'No mod' in ' '.join(s.menu()): s.pick('No mod')
    time.sleep(.6); s.at(origin); s.until('MANIPULATIONS'); s.calm()
    for k in ('translate','copy','rotate','repeated'):
        s.click(*pos[k]); time.sleep(.5)
        if k=='copy':
            s.click(538,434); time.sleep(.5)
            if n=='11': s.pick('Other'); time.sleep(.5); s.type('11\n'); time.sleep(.4)
            else: s.pick(n); time.sleep(.3)
        if k=='rotate': s.click(520,459); time.sleep(.5); s.pick(angle,scroll=True); time.sleep(.5); s.key('Return'); time.sleep(.4)
    print(s.menu()); shot('grpwin'); s.ok(); time.sleep(.6); s.at(then); time.sleep(.8); step('grp')

def area(a,b,wait=.4):
    """a box from a to b: there is no pointer while it is stretched, so it looks where the corner is and corrects"""
    a,b=(s.px(*(float(v) for v in q.split('\\'))) for q in (a,b)); s.move(*a,near=3); s.press(); time.sleep(.6)
    if 'OPPOSITE' not in s.say(): print('first corner again:',s.say(),s.menu()[:3]); s.move(*a,near=3); s.press(); time.sleep(.6)
    print('after the first corner:',s.say())
    c=(14,64,920,740); base=np.asarray(grab().crop(c)).astype(int); at=a; s.go((b[0]-a[0])*.72,(b[1]-a[1])*.72,1,0)
    for i in range(9):
        time.sleep(.25); d=np.abs(np.asarray(grab().crop(c)).astype(int)-base).sum(2)>60; r=np.where(d.any(1))[0]; k=np.where(d.any(0))[0]
        if not len(r): s.go(4,4,2,0); continue
        x0,x1,y0,y1=k[0]+14,k[-1]+14,r[0]+64,r[-1]+64; at=(x1 if abs(x1-a[0])>=abs(x0-a[0]) else x0,y1 if abs(y1-a[1])>=abs(y0-a[1]) else y0)
        if abs(at[0]-b[0])<4 and abs(at[1]-b[1])<4: break
        s.go((b[0]-at[0])*.72,(b[1]-at[1])*.72,2,0)
    print('box',[round(v) for v in a],'to',at,'wanted',[round(v) for v in b]); time.sleep(wait); s.press(); time.sleep(.9)
def w(q): time.sleep(.7); step(q); print('   ',s.menu()[:12],where(),flush=True)
def itm(x,y): s.on_item(x,y); time.sleep(.4); q=s.say(); s.press(); time.sleep(.8); print('   item',q,'->',s.say(),s.menu()[:6],flush=True)

s.view=(14.5+1.535*198.12,744.5-1.535*208.28,1.535*5.08)
def dlg(name,title,*fs,ok=True):
    s.window(s.top(name),37,title); time.sleep(.3); s.calm()
    for f,v in fs:
        s.field(f); time.sleep(.5)
        if not where(): s.pick(v,scroll=True); time.sleep(.4)
        if s.menu() and not where(): s.key('Return'); time.sleep(.4)
    if ok: s.ok()
def params(mode=None,angle=None,width=None,dist=None,shift=None):
    s.until('HATCHING PARAMETERS')
    for f,v in (('Mode',mode),('Angle',angle),('Line width',width),('Distance',dist),('Shift',shift)):
        if v: s.field(f); time.sleep(.5); s.pick(v,nth=0,scroll=True); time.sleep(.4)
    s.ok(); time.sleep(.5)
def closed(x,y,**k):
    if 'CLOSED ITEM' not in s.say(): s.back('Cross','Closed')
    s.on_item(x,y); time.sleep(.3)
    if 'indicated' in s.say(): s.press(); time.sleep(.6)
    params(**k); step((x,y,k))
def curve(n,kind='Sin'):
    if 'CURVE TYPES' not in s.menu(): s.back('Curves'); s.until('CURVE TYPES')
    s.pick(kind); time.sleep(.6); print(s.menu())
    if where(): s.field('Intermediate'); time.sleep(.5)
    s.pick(n,nth=-1); time.sleep(.6)
    if not where(): s.press(); time.sleep(.5)
    s.ok(); step('curve '+n)
def ring(r,x='0',y='0'):
    if 'CENTRE' not in s.say(): s.back('Circle arcs','Centre + Point')
    con(f'{x}\\{y}',f'{float(x)+r:g}\\{y}','Circle')
def bar(x,y):
    """moves the bar of the open list to the line at this height, by eye"""
    for i in range(40):
        lit=[b for a,b in s.rows()[1] if abs(a-x)<40]
        if lit and abs(lit[0]-y)<7: time.sleep(.15); s.press(); time.sleep(.4); return
        s.go(0,(y-lit[0])*.45 if lit else 12,2,0); time.sleep(.12)
    raise Problem(f'the bar does not get to {y}')
def refresh():
    s.press(3) if s.menu() and not where() else None
    s.aid('zoom'); time.sleep(.7); s.pick('Refresh',scroll=True); time.sleep(1); s.go(-200,-40,2); time.sleep(.4)
_t0=time.time()
def mark(n): print(f'@ {time.time()-_t0:.2f} {n}',flush=True)
def close():
    """leaves a menu that comes back by itself"""
    for i in range(16):
        if s.menu(): break
        time.sleep(.4)
    for i in range(6):
        s.press(3); time.sleep(.6)
        if not s.menu(): return

def fill(x,y,width,dist):
    s.back('Cross','Closed'); s.on_item(x,y); s.press() if 'indicated' in s.say() else 0; time.sleep(.3)
    s.until('HATCHING PARAMETERS'); s.calm()
    for f,v in (('Angle','0'),('Line width',width),('Distance',dist)): s.field(f); time.sleep(.4); s.pick(v,nth=-1 if f!='Angle' else 0,scroll=True); time.sleep(.3)
    s.ok(); time.sleep(.4)
def path(t):
    """positions written as 'x,y x,y ...', typed one after another"""
    s.at(*(q.replace(',','\\') for q in t.split())); time.sleep(.3)
def turn(box,n,angle):
    a,b=(q.replace(',','\\') for q in box.split()); grp(a,b,'0\\0',n=n,angle=angle); close()
def look(n): time.sleep(.6); print(n,"|",s.say(),"|",s.menu()[:24],where(),flush=True); shot(n)
RED='0,19 4.4,17 7,21.5 4.6,27 0,30 -4.6,27 -7,21.5 -4.4,17 0,19'
YEL='0,9.6 2.4,11.4 3.3,13.8 0,16.4 -3.3,13.8 -2.4,11.4 0,9.6'
GRN='-4.2,35 4.2,35 3.8,31.8 -3.8,31.8 -4.2,35'
AMB='5,34.9 13.1,32.7 11.9,29.7 4.6,31.7 5,34.9'
def style(size=None,font=None,way=None):
    s.window(s.top('text'),37,'TEXT'); time.sleep(.4)
    for f,v in (('Size',size),('Font',font),('Direction',way)):
        if v:
            y=[t for t in s.rows()[0] if same(t[0],f)][0][2]
            if any(same(t[0],v) for t in s.rows()[0] if abs(t[2]-y)<5): continue
            s.field(f); time.sleep(.5); s.pick(v,nth=0,scroll=True) if not where() else 0; time.sleep(.5)
    s.ok(); time.sleep(.4)
def size(*a,**k): s.dim(*a,**k); print(a[0],s.asked[-1],flush=True)
EDGE=2      # a disc loses about one pixel at each side in the test for solid blue
def view():
    """after a zoom: finds where 0,0 is and how many pixels an inch has, from the outer blue panes (29 inches each way)"""
    a=np.asarray(grab().crop((14,64,920,740))).astype(int); d=np.abs(a-(0,204,255)).sum(2)<20; d=d[:-10,5:-5]&d[10:,5:-5]&d[5:-5,:-10]&d[5:-5,10:]&d[5:-5,5:-5]; r=np.where(d.any(1))[0]+5; k=np.where(d.any(0))[0]+5
    x0,x1,y0,y1=k[0]+14,k[-1]+14,r[0]+64,r[-1]+64; s.view=((x0+x1)/2,(y0+y1)/2,(x1-x0+1+EDGE)/58); print('view',s.view,'other way',(y1-y0+1)/58,flush=True)
def settle(quiet=1.6,limit=60):
    """waits until the drawing on the screen stays the same"""
    t=time.time(); last=None; since=t
    while time.time()-t<limit:
        a=grab().crop((14,64,920,740)).tobytes()
        if a!=last: last=a; since=time.time()
        elif time.time()-since>quiet: return
        time.sleep(.3)
_refresh=refresh
def refresh(): _refresh(); settle()

def carry(box,to):
    """one copy of what the box touches, moved by the distance to"""
    a,b=(q.replace(',','\\') for q in box.split()); s.cmd('group'); time.sleep(.6); s.pick('One area'); time.sleep(.4); area(a,b)
    if 'No mod' in ' '.join(s.menu()): s.pick('No mod')
    time.sleep(.6); s.at('0\\0'); s.until('MANIPULATIONS'); s.calm()
    s.click(305,408); time.sleep(.4); s.click(305,434); time.sleep(.4); s.click(538,434); time.sleep(.5); s.pick('1'); time.sleep(.4); shot('grpwin1'); s.ok(); time.sleep(.6); s.at(to); time.sleep(.6); close(); settle()
def carry1(x,y,to,n=''):
    """one copy of the object at x,y with Group, One item. Its own point goes to the place typed"""
    s.cmd('group'); time.sleep(.6); s.pick('One item'); time.sleep(.5); s.on_item(x,y); time.sleep(.4); print('item:',s.say()); s.press(); time.sleep(.9); print('then:',s.say(),s.menu()[:4])
    if 'No mod' in ' '.join(s.menu()): s.pick('No mod'); time.sleep(.6)
    if 'ORIGIN' in s.say(): print('it asks for an origin'); s.at('0\\19')
    s.until('MANIPULATIONS'); s.calm(); s.click(305,408); time.sleep(.4); s.click(305,434); time.sleep(.4); s.click(538,434); time.sleep(.5); s.pick('1'); time.sleep(.4); shot('one'+n); s.ok(); time.sleep(.6); print('asks:',s.say()); s.at(to); time.sleep(1); print('after:',s.say(),s.menu()[:4]); close(); settle()
