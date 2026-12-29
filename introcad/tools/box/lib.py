import shutil
def box1(h): h.tool('box'); h.two((1,1),(3,2))
def line(h): h.tool('line'); h.line((1,1),(3,2))
def linecol(h): h.color(6); line(h)
def linethk(h): h.ltype(7); line(h)
def linedash(h): h.ltype(2); line(h)
def linerev(h): h.tool('line'); h.line((3,2),(1,1))
def two0(h): h.tool('box'); h.two((1,1),(2,2)); h.two((3,1),(4,2))
def two1(h): two0(h); h.group((.5,.5),(4.5,2.5))
def boxpt(h): box1(h); h.edit('point'); h.pick(1,1); h.c(.5,.5)
def dot(h): h.tool('line'); h.at(2,2); h.pause(); [(h.down(),time.sleep(.08),h.up(),time.sleep(.12)) for _ in (1,2)]
def arc90(h): h.tool('arc'); h.c(3,3); h.c(5,3); h.c(3,5)
def arcfull(h):
    h.tool('arc'); h.c(3,3); h.c(5,3)
    for a in range(20,360,20): h.goto(*h.px(3+2*math.cos(math.radians(a)),3+2*math.sin(math.radians(a)))); time.sleep(.12)
    h.c(5,3)
def letter(h): h.text(1,2,'A')
def punct(h):
    for i,c in enumerate('=;:!?"'): h.text(1+i*.5,2,c)
def lower(h): h.text(1,3,'abc'); h.text(1,2,'012')
def bksp(h): h.text(1,2,'AB'); h.key('BackSpace'); time.sleep(.3); h.type('C')
def empty_tool(h): pass
def go(n,prn=False,exports=True,adr=True):
    h.fresh(); globals()[n](h); time.sleep(.5); h.rclick(320,250); time.sleep(.5); shot('d-'+n)
    h.saveas(n+'.cad')
    if exports: h.adraw(n+'.adraw'); h.plot(n+'.hpgl')
    if prn: h.prnt(n+'.prn')
    shot('a-'+n)
    print(n,sorted(f for f in os.listdir(D+'/w2') if f.startswith(n+'.')),flush=True)

def words(): return ' '.join(t[0] for t in read(None,(0,0,640,400)))
def opendlg(h,item):
    for k in range(4):
        h.menu('project',item)
        for _ in range(12):
            time.sleep(.4)
            if 'PATTERN' in words(): return
    raise Problem('no file window')
def save(h,n,item=3):
    opendlg(h,item); time.sleep(1); h.home()
    for k in range(5):
        h.goto(430,178); time.sleep(.3); h.goto(430,178); h.click_(); time.sleep(1)
        if any(t[0].startswith('DH1:') and 144<t[2]<162 and t[1]<300 for t in read(None,(0,0,640,400))): break
    else: raise Problem('not on DH1')
    h.field(150,167,n,22); time.sleep(.3); shot('f-'+n); h.click(125,190)
    for _ in range(40):
        time.sleep(.5)
        if os.path.exists(D+'/w2/'+n) and 'PATTERN' not in words(): break
    else: raise Problem('not saved '+n)
    time.sleep(3)
def go(n,exports=False):
    h.fresh(); globals()[n](h); time.sleep(.5); h.rclick(320,250); time.sleep(.5); shot('d-'+n)
    save(h,n+'.cad')
    if exports: save(h,n+'.adraw',4); h.plot(n+'.hpgl'); time.sleep(3)
    shot('a-'+n)
    print(n,sorted(f for f in os.listdir(D+'/w2') if f.startswith(n+'.') and not f.endswith(('uaem','info'))),flush=True)
def gos(*a,**k):
    for n in a:
        try: go(n,**k)
        except Problem as e: print(n,'PROBLEM',e,flush=True); shot('p-'+n)

def longline():
    h.fresh(); h.tool('line')
    P=[]
    for r in range(14):
        xs=[1+.5*i for i in range(19)]
        P+=[(x,.5+.5*r) for x in (xs if r%2==0 else xs[::-1])]
    P=P[:262]
    for i,p in enumerate(P[:-1]):
        h.goto(*h.px(*p)); time.sleep(.05); h.down(); time.sleep(.09); h.up(); time.sleep(.12)
        if i+1 in (253,254,255,256,258): time.sleep(.5); shot(f'long{i+1}'); print('clicked',i+1,h.xy(),flush=True)
    h.dclick(*h.px(*P[-1])); time.sleep(1); shot('d-long'); print('last',P[-1],flush=True)
    h.rclick(320,250); time.sleep(.5); save(h,'long.cad'); shot('a-long'); print('long',os.path.getsize(D+'/w2/long.cad'),flush=True)
def savetest():
    h.fresh(); line(h); h.rclick(320,250); save(h,'saved.cad'); shutil.copy(D+'/w2/saved.cad',D+'/w2/saveas.cad')
    h.tool('box'); h.two((4,4),(6,5)); h.rclick(320,250); h.menu('project',2); time.sleep(6); shot('a-saved')
    print('save',os.path.getsize(D+'/w2/saveas.cad'),os.path.getsize(D+'/w2/saved.cad'),flush=True)

def plot2(h,name,row):
    h.menu('project',5,1); time.sleep(2); h.goto(230,row); h.click_(); time.sleep(.5); h.goto(125,190); h.click_(); time.sleep(2)
    for p in ((315,160),(415,180)): h.goto(*p); h.click_(); time.sleep(.4)
    h.field(330,204,'DH1:'+name,20); h.key('Return'); time.sleep(.4); h.goto(205,225); h.click_(); time.sleep(4)
    f=D+'/w2/'+name; print(name,os.path.getsize(f) if os.path.exists(f) else 'MISSING',flush=True)

def reopen(n):
    h.fresh(); h.menu('options',4); time.sleep(1.5); opendlg(h,1); time.sleep(1); h.home()
    for k in range(5):
        h.goto(430,178); time.sleep(.3); h.goto(430,178); h.click_(); time.sleep(1.5)
        if any(t[0].startswith('DH1:') and 144<t[2]<162 and t[1]<300 for t in read(None,(0,0,640,400))): break
    else: raise Problem('not on DH1')
    h.field(150,167,n+'.cad',22); time.sleep(.5)
    f=[t[0] for t in read(None,(0,0,640,400)) if 158<t[2]<174]
    if not any(n+'.cad' in t for t in f): raise Problem(f'name field reads {f}')
    shot('f-'+n); h.goto(125,190); h.click_()
    for _ in range(40):
        time.sleep(.5)
        if 'PATTERN' not in words(): break
    time.sleep(4); h.goto(620,390); time.sleep(.5); shot('r-'+n)
    print(n,'reopened',flush=True); return
    if os.path.exists(D+'/w2/r-'+n+'.cad'): os.remove(D+'/w2/r-'+n+'.cad')
    save(h,'r-'+n+'.cad')
    a=open(D+'/w2/'+n+'.cad','rb').read(); b=open(D+'/w2/r-'+n+'.cad','rb').read(); print(n,'reopened; saved again',len(a),len(b),'same' if a==b else 'DIFFERS',flush=True)
def reopens(*a):
    for n in a:
        try:
            try: reopen(n)
            except Problem as e: print(n,'retry',e,flush=True); time.sleep(3); reopen(n)
        except Problem as e: print(n,'PROBLEM',e,flush=True); shot('p-'+n)
