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
def grp(a,b,origin,boxes=('copy','rotate','repeated'),n='5',angle='30',then=(),name='grp'):
    def bx(k): x,y=dict(translate=(305,408),copy=(305,434),rotate=(305,459),repeated=(346,483),position=(440,483),scaling=(305,516),symbol=(305,574))[k]; s.click(x,y); time.sleep(.7)
    s.cmd('group'); time.sleep(.8); s.pick('One area'); time.sleep(.5); area(a,b); s.pick('No mod'); time.sleep(.8); s.at(origin); s.until('MANIPULATIONS'); s.calm()
    for k in boxes:
        bx(k)
        if k=='copy' and n:
            s.click(538,434); time.sleep(.6)
            if n=='11': s.pick('Other'); time.sleep(.6); s.type('11\n'); time.sleep(.5)
            else: s.pick(n)
        if k=='rotate' and angle: s.click(520,459); time.sleep(.6); s.pick(angle,scroll=True); time.sleep(.6); s.key('Return'); time.sleep(.6)
    print(s.menu()); s.ok(); time.sleep(1); step('grp')
    for q in then: s.at(q); time.sleep(.8); step(q)
    shot(name)

def area(a,b):
    a,b=(s.px(*(float(v) for v in q.split('\\'))) for q in (a,b)); s.click(*a); time.sleep(.5)
    for i in range(10): s.go((b[0]-a[0])/10,(b[1]-a[1])/10,1,0)
    time.sleep(.4); s.press(); time.sleep(.9)
def w(q): time.sleep(.7); step(q); print('   ',s.menu()[:12],where(),flush=True)
def itm(x,y): s.on_item(x,y); time.sleep(.4); q=s.say(); s.press(); time.sleep(.8); print('   item',q,'->',s.say(),s.menu()[:6],flush=True)
