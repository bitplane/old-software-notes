"""take.py N [dry] - on the other machine: does take N of the film in Varkon on the hidden display :561 and records it: rec/tN.pkl (frames as colour numbers, only those that differ), rec/tN.json (marks, pointer, colours)
take 0: the flat drawing, from an empty job. take 1: the 3D one"""
import ctypes as C,contextlib,json,math,os,pickle,subprocess,sys,threading,time,zlib
D=os.path.expanduser('~/tmp/varkon-film/'); L=os.path.expanduser('~/tmp/varkon-learn/'); os.chdir(L); os.environ['DISPLAY']=':561'
W,H=1280,960; LOG=[]; PTR=[]; CLK=[]; SKIP=[]; LINE=['']; FILM=[True]; POS=[640,560]; nap=time.sleep
def sh(*a): return subprocess.run([str(q) for q in a],capture_output=True,text=True).stdout
class Lost(Exception): pass
# --- the display
class XColor(C.Structure): _fields_=[('pixel',C.c_ulong),('r',C.c_ushort),('g',C.c_ushort),('b',C.c_ushort),('flags',C.c_char),('pad',C.c_char)]
X=C.CDLL('libX11.so.6'); T=C.CDLL('libXtst.so.6'); X.XOpenDisplay.restype=C.c_void_p; X.XDefaultColormap.restype=C.c_ulong
X.XDefaultColormap.argtypes=[C.c_void_p,C.c_int]; X.XQueryColors.argtypes=[C.c_void_p,C.c_ulong,C.c_void_p,C.c_int]; X.XFlush.argtypes=X.XSync.argtypes=[C.c_void_p,C.c_int]; X.XFlush.argtypes=[C.c_void_p]
T.XTestFakeMotionEvent.argtypes=[C.c_void_p,C.c_int,C.c_int,C.c_int,C.c_ulong]; T.XTestFakeButtonEvent.argtypes=[C.c_void_p,C.c_uint,C.c_int,C.c_ulong]
dp=None
def colours(dp=None):
    dp=dp or globals()['dp']; a=(XColor*256)()
    for i in range(256): a[i].pixel=i
    X.XQueryColors(dp,X.XDefaultColormap(dp,0),a,256); X.XSync(dp,0); return [(c.r>>8,c.g>>8,c.b>>8) for c in a]
def put(x,y): T.XTestFakeMotionEvent(dp,0,x,y,0); X.XFlush(dp); PTR.append((time.time(),x,y))
def move(x,y,t=.6):
    x0,y0=POS; d=math.hypot(x-x0,y-y0)
    if FILM[0] and d>2:
        n=max(2,int(min(t,.16+d/1500)*60))
        for i in range(1,n+1): e=i/n; e=e*e*(3-2*e); put(round(x0+(x-x0)*e),round(y0+(y-y0)*e)); nap(1/60)
    else: put(x,y)
    POS[:]=[x,y]
def click(x,y,b=1):
    move(x,y); nap(.14 if FILM[0] else .06); CLK.append((time.time(),b)); T.XTestFakeButtonEvent(dp,b,1,0); X.XFlush(dp); nap(.05); T.XTestFakeButtonEvent(dp,b,0,0); X.XFlush(dp); nap(.42 if FILM[0] else .3)
def right(): click(900,300,3); nap(.2)
def key(*k):
    for q in k: sh('xdotool','key',q); nap(.15)
def typ(s,d=60): sh('xdotool','type','--delay',d,'--',s); nap(.1)
def mark(n): LOG.append((f'{LINE[0]}.{n}',time.time()))
N=[0]
@contextlib.contextmanager
def off():
    "work that's left out of the film"
    mark('cut'); f=FILM[0]; FILM[0]=False; yield
    FILM[0]=f; nap(.25); N[0]+=1; mark(f'on{N[0]}')
def shot(n): sh('import','-window','root','-colors','64',f'png8:{D}shots/{n}.png')
def find(n,t=5,gone=False):
    e=time.time()+t
    while time.time()<e:
        w=sh('xdotool','search','--onlyvisible','--name',n).split()
        if gone and not w: return None
        if w and not gone: return w[-1]
        nap(.03)
    shot('lost'); raise Lost(f'{n} {"still there" if gone else "missing"} in {LINE[0]}')
# --- Varkon
REC=[None]
def title():
    "the menu's heading, from the recording"
    f=REC[0].now; return b''.join(f[y*W+8:y*W+120] for y in range(32,52))
def menu(*n,sure=True):
    "clicks items one after another, each time waiting until the menu or a box has come"
    for i in n:
        for _ in range(3):
            a=title(); click(50,63+25*(i-1)); e=time.time()+(.9 if sure else .3)
            while time.time()<e and title()==a and not sh('xdotool','search','--onlyvisible','--name','^Input$').strip(): nap(.04)
            if time.time()<e or not sure: break
        else: shot('lost'); raise Lost(f'menu item {i} does nothing in {LINE[0]}')
        nap(.16)
def pick(n): menu(n,sure=False)
def inp(*v,d=60):
    a=time.time()-.4; w=find('^Input$'); sh('xdotool','windowmove',w,4,310,'windowraise',w,'windowfocus',w); nap(.12); SKIP.append((a,time.time())); nap(.1); g=dict(q.split('=') for q in sh('xdotool','getwindowgeometry','--shell',w).split()); h=int(g['HEIGHT'])
    for n,s in enumerate(v):
        click(105,332+58+48*n); nap(.12); sh('xdotool','key','End'); nap(.05); sh('xdotool','key','--delay','8',*['BackSpace']*18,*['Delete']*6); nap(.08); typ(s,d)
    nap(.1); click(37,332+h-19)
    for _ in range(60):
        if w not in sh('xdotool','search','--onlyvisible','--name','^Input$').split(): break
        nap(.03)
    nap(.12)
def bar(y,**k): click(316,y)
AUTO,VIEW,RUN,MBS,SHADE=55,143,231,275,319
def tab(): key('Tab'); nap(.15)
def ed(): w=find('^MBS-Edit'); sh('xdotool','windowfocus',w); nap(.45)
def vi(s,d=45):
    """text for the editor; | is Return, ~ is Escape"""
    q=''
    for c in s+'\0':
        if c in '|~\0':
            if q: typ(q,d); q=''
            if c!='\0': sh('xdotool','key','Return' if c=='|' else 'Escape'); nap(.12)
        else: q+=c
def quit_():
    vi(':wq',160); nap(.4); mark('go'); vi('|'); find('^MBS-Edit',4,True); nap(.9)
    if sh('xdotool','search','--onlyvisible','--name','^Alternative').split(): shot('lost'); raise Lost('did not compile in '+LINE[0])
def param(n,v): inp(n); nap(.3); inp(v)
def pe(): tab(); menu(4,2,1,2)
# --- the lines
def a3(): mark('look'); move(50,120,1); nap(.8); move(50,280,1); nap(.8); move(316,90,1); move(316,319,1); nap(1.2)
def b1():
    mark('create'); click(50,63); mark('line'); menu(2); mark('two'); menu(1); mark('abs'); menu(1); mark('first'); inp('-6','75'); mark('second'); menu(1); inp('34','75'); mark('done'); nap(1)
def b2():
    mark('low'); menu(1); inp('0','0'); menu(1); mark('long'); inp('28','0'); nap(.3); mark('high'); menu(1); inp('0','0.75'); menu(1); inp('28','0.75'); nap(.3); mark('fit'); right(); tab(); bar(AUTO); nap(.9)
def c1(): mark('button'); move(316,275); nap(.5); bar(MBS); ed(); mark('open'); nap(2.5)
def c2(): mark('still'); nap(3)
def d1(): mark('still'); nap(2)
def d2():
    mark('type'); vi('ggjo'); mark('decl'); vi('  INT i;|  FLOAT y;~'); mark('out'); vi('/#2|'); nap(.25); vi('dd',250); nap(.35); vi('dd',250); nap(.35); mark('body'); vi('ko  y:=0;|'); mark('for'); vi('  for i:=1 to 14 do|    lin_free(#2,vec(0,y),vec(28,y));|    lin_free(#3,vec(0,y+0.75),vec(28,y+0.75));|    y:=y+11.5;|  endfor;~'); nap(.6)
def d3(): mark('still'); nap(2)
def d4(): mark('still'); nap(2)
def d5(): mark('quit'); quit_(); mark('drawn'); nap(.5); mark('auto'); bar(AUTO); nap(1.2); mark('all'); move(640,560); nap(1)
def e1():
    with off(): bar(MBS); ed(); vi('gg/FOR i|')
    mark('type'); vi('o    if y+0.75<=75 then~'); mark('endif'); vi('/#3|o    endif;~'); mark('still'); nap(2)
def e2(): mark('quit'); quit_(); mark('drawn'); nap(.6); mark('auto'); bar(AUTO); move(640,560); nap(1.2); mark('still'); nap(1)
def f1():
    mark('need'); nap(.6); tab(); mark('var'); menu(4); mark('act'); menu(2); mark('par'); menu(1); mark('new'); menu(1); mark('name'); inp('rows'); mark('ask'); inp('Shelves of beans',d=40); mark('int'); menu(1); mark('three'); inp('3'); tab(); mark('done'); nap(.8)
def f2():
    with off(): bar(MBS); ed(); vi('gg/11.5|')
    mark('type'); vi('ddko    if i<=rows then y:=y+11.5;|'); mark('else'); vi('    else y:=y+6; endif;~'); mark('still'); nap(2)
def f3(): mark('quit'); quit_(); mark('drawn'); nap(1.5)
def f4():
    with off(): bar(MBS); ed(); vi('gg/FLOAT|f;i,top~/#3|o      top:=y+0.75;~/ENDFOR|',20)
    mark('type'); vi('o  lin_free(#4,vec(0,0),vec(0,top));|'); mark('two'); vi('  lin_free(#5,vec(28,0),vec(28,top));'); nap(.5)
    with off(): vi('|  lin_free(#6,vec(-0.75,0),vec(-0.75,top));|  lin_free(#7,vec(28.75,0),vec(28.75,top));|  lin_free(#8,vec(-0.75,0),vec(28.75,0));|  lin_free(#9,vec(-0.75,top),vec(28.75,top));~:wq',20); nap(.3)
    mark('go'); vi('|'); find('^MBS-Edit',4,True); nap(1.3)
    if sh('xdotool','search','--onlyvisible','--name','^Alternative').split(): shot('lost'); raise Lost('did not compile in f4')
def g1():
    mark('attr'); menu(8); mark('dim'); menu(7); nap(.3); mark('dec'); menu(3); inp('2'); mark('set'); nap(.5)
    with off(): menu(1); inp('2'); menu(2); inp('1'); tab(); menu(8,6,1); inp('2'); tab(); menu(8,1); inp('4'); tab()
def g2():
    mark('size'); menu(1,6,1,2); mark('choose'); pick(5); mark('click'); click(904,700); mark('end2'); pick(5); click(904,100); mark('put'); pick(3); click(1010,466); mark('done'); nap(.8)
def g3():
    with off():
        for a in ((650,746),(650,646),(560,740),(650,311),(650,261),(560,143)): pick(3 if a[0]==560 else 5); click(*a)
        right(); tab(); menu(1,6,1,1); pick(5); click(650,746); pick(5); click(880,746); menu(1); inp('9.1','-5'); right(); tab(); menu(1,6,1,2)
    mark('gap'); pick(5); click(900,90); pick(5); click(950,51); pick(3); click(1010,30); nap(.2); mark('fit'); right(); tab(); bar(AUTO); mark('gapdone'); move(1090,640); nap(1.5)
    mark('word'); menu(1,5,1,1); inp('0','76.3'); inp('0'); mark('typing'); inp('"Beam"'); mark('there'); nap(1); right(); tab(); move(1090,640); nap(1)
def h1(): mark('still'); nap(2)
def h2(): mark('par'); pe(); mark('rows'); inp('rows'); mark('five'); inp('5'); mark('wait'); nap(1.6); move(316,231); mark('run'); nap(.3); bar(RUN); nap(.4); move(1090,640); nap(1.2)
def h3(): mark('still'); nap(2)
def h4(): mark('par'); pe(); inp('rows'); mark('four'); inp('4'); nap(.3); move(316,231); mark('run'); nap(.3); bar(RUN); nap(.4); move(1090,640); nap(1.4)
def h5(): mark('still'); nap(2); tab(); nap(1)
def i1(): mark('still'); nap(4)
def i2(): mark('shade'); move(316,319); nap(.3); bar(SHADE); nap(1.5); mark('front'); nap(1.5)
def tall(v): pe(); inp('small'); inp(v)
def i3(): mark('par'); tall('5.5'); mark('typed'); nap(.6)
def i4():
    mark('run'); bar(RUN); nap(1); bar(SHADE); nap(2.3); move(1090,640); mark('grew'); nap(1.5)
    mark('back'); tall('4'); mark('run2'); bar(RUN); nap(1); bar(SHADE); nap(2.3); move(1090,640); mark('small'); nap(1.5); tab()
TAKES=[[a3,b1,b2,c1,c2,d1,d2,d3,d4,d5,e1,e2,f1,f2,f3,f4,g1,g2,g3,h1,h2,h3,h4,h5],[i1,i2,i3,i4]]
class Pal(threading.Thread):
    "the colour table, whenever it changes"
    def run(s):
        s.P=[]; s.go=True; d=C.c_void_p(X.XOpenDisplay(b':561'))
        while s.go:
            c=colours(d)
            if not s.P or c!=s.P[-1][1]: s.P.append((time.time(),c))
            nap(.03)
class Rec(threading.Thread):
    def run(s):
        s.F=[]; s.go=True; s.now=bytes(W*H); s.n=0; last=None
        s.p=subprocess.Popen(['ffmpeg','-loglevel','error','-f','x11grab','-framerate','30','-video_size',f'{W}x{H}','-draw_mouse','0','-i',':561','-f','rawvideo','-pix_fmt','rgb8','-'],stdout=subprocess.PIPE,stdin=subprocess.DEVNULL,bufsize=W*H*2)
        while s.go:
            b=s.p.stdout.read(W*H)
            if len(b)<W*H: break
            s.n+=1
            s.now=b
            if b!=last: s.F.append((time.time(),zlib.compress(b,1))); last=b
        s.p.stdout.close(); s.p.terminate(); s.p.wait()
if __name__=='__main__':
    n=int(sys.argv[1]); os.makedirs(D+'rec',exist_ok=True); os.makedirs(D+'shots',exist_ok=True); tag=sys.argv[2] if len(sys.argv)>2 else 'put'
    print(sh('tools/fresh',f'film-{tag}') if n==0 else sh('tools/run','unit','-GEOMETRY','-LOCAL'),end=''); dp=C.c_void_p(X.XOpenDisplay(b':561')); assert dp; find('^VARKON-3D'); nap(1); FILM[0]=False; move(640,560)
    if n==1:            # the view from the corner, before the recording
        bar(VIEW); w=find('^View$'); g=sh('xwininfo','-id',w); a,b=[int(next(q for q in g.splitlines() if 'Absolute upper-left '+k in q).split()[-1]) for k in 'XY']; click(a+34,b+21+90); nap(.6); bar(AUTO); nap(.8); move(1090,640)
    R=Rec(); REC[0]=R; R.start(); Q=Pal(); Q.start(); nap(1); FILM[0]=True; ok=False; put(*POS)
    try:
        for f in TAKES[n]: LINE[0]=f.__name__; mark('start'); f(); mark('end'); print(f.__name__,'%.1f'%(time.time()-LOG[0][1]),flush=True)
        LOG.append(('end',time.time())); shot(f't{n}-end'); nap(.5); ok=True
    except Lost as e: print('LOST',e)
    finally:
        c=colours(); R.go=Q.go=False; Q.join(3); R.join(5); t0=R.F[0][0]; pickle.dump([(t-t0,b) for t,b in R.F],open(f'{D}rec/t{n}.pkl','wb')); json.dump(dict(ok=ok,marks=[(k,round(t-t0,3)) for k,t in LOG],ptr=[(round(t-t0,3),x,y) for t,x,y in PTR],skip=[(round(a-t0,3),round(b-t0,3)) for a,b in SKIP],clicks=[(round(t-t0,3),b) for t,b in CLK],colours=c,tables=[(round(t-t0,3),q) for t,q in Q.P],frames=R.n),open(f'{D}rec/t{n}.json','w')); print('RECORDED',ok,R.n,'frames',len(R.F),'different',os.path.getsize(f'{D}rec/t{n}.pkl')>>10,'KB')
    if ok:          # save everything and leave
        FILM[0]=False; tab(); nap(.3); menu(10,7,1,sure=False); nap(2)
