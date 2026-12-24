"""studio.py - drives DrawStudio Lite with the mouse on the hidden display. Notes when it was waiting, so the film can skip that.
Positions given to at() are points on the A5 landscape page, seen at View > full page."""
import json,math,os,re,signal,subprocess,sys,time
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0,os.path.join(os.path.dirname(os.path.abspath(__file__)),'lib')); from palette import C,G
from hand import Hand,POS
from PIL import ImageGrab,ImageChops,Image
E=os.path.expanduser('~/tmp/drawstudio-re/church/emu/'); D='97'; TIP=(0,0); BOX=(320,88,1600,1112)
MENU={'Project':35,'Edit':93,'View':142,'Layout':198,'Object':262,'Effects':330,'Text':390,'Bezier':446,'Settings':518}
ITEM={'New':15,'Open':24,'Place':33,'Save':48,'Save as':57,'Close':72,'Export':102,'About':117,'Info':126,
 'Undo':15,'Redo':24,'Cut':39,'Copy':48,'Paste':57,'Delete':66,'Clone':81,'Duplicate':90,'Select all':105,
 'View':15,'50%':30,'Actual size':39,'200%':48,'Full width':57,'Full page':66,'Selected':75,'Redraw level':90,'Bitmaps':105,'Show grid':120,'Show rulers':129,
 'Grid':15,'Layers':24,'Pages':33,'Rulers':42,'Snapping':51,'Snap to grid':66,'Snap to object':75,
 'Attributes':15,'Specs':24,'Group':39,'Ungroup':48,'Convert to':63,'Arrange':78,'Align':87,
 'Rotate right':15,'Rotate left':24,'Rotate 180':33,'Rotate':42,'Flip horizontal':57,'Flip vertical':66,'Warp':81,'Rexx':96,
 'Font':15,'Size':30,'Alignment':39,'Font manager':54,
 'Edit points':15,'Add points':24,'Delete points':33,'Make open':48,'Make closed':57,'Make compound':72,'Split compound':81,'Cut path':96,'Merge':111,'Join':120,
 'Prefs':15,'MUI':24,'Display':39,'Save settings':54}
SUB={'Export/Bitmap':(135,102),'Convert to/Bezier':(365,62),'Convert to/Bitmap':(365,71),'Arrange/Front':(400,77),'Arrange/Back':(400,86),'Arrange/Up':(400,101),'Arrange/Down':(400,110),
 'Rotate right/90':(445,15),'Rotate right/45':(445,24),'Rotate right/30':(445,33)}
TOOL=dict(arrow=(22,37),rotate=(49,37),hand=(22,62),zoom=(49,62),free=(22,87),text=(49,87),line=(22,112),curve=(49,112),box=(22,137),round=(49,137),oval=(22,163),arc=(49,163),pen=(20,199),fill=(51,199),dash=(36,219),width=(36,239),start=(22,258),end=(50,258))
VIEWS=os.path.join(os.path.dirname(os.path.abspath(__file__)),'views.json')
class Studio(Hand):
    def __init__(s,**k):
        super().__init__(D,**k); s.t0=time.time(); s.map=s.FULL; s.notes=[]; s.marks=[]; s.tool=None; s.expect=False
        try: s.x,s.y=map(float,open(POS).read().split()); s.ux,s.uy=round(s.x*s.U),round(s.y*s.U)
        except (OSError,ValueError): s.home()
        s.true()
    def grab(s): return ImageGrab.grab(bbox=BOX,xdisplay=':'+D).convert('RGB')
    def busy(s,i):    # the pointer is a cream stopwatch while it works
        x,y=int(s.x*2),int(s.y*2); c=i.crop((x-40,y-20,x+70,y+70)); return sum(n for n,p in c.getcolors(65536) if p==(255,223,191))>150
    def settle(s,least=.12,limit=20,quiet=3,since=None):
        """wait until nothing changes"""
        t=since or time.time(); time.sleep(least); last=None; same=0
        while time.time()-t<limit:
            i=s.grab(); same=same+1 if last and not s.busy(i) and ImageChops.difference(i,last).getbbox() is None else 0; last=i
            if same>=quiet: break
            time.sleep(.05)
        else: print('never settled')
        if s.req(last) and not s.expect: s.shot(E+'req.png'); s.done(); raise SystemExit('a message came up: see req.png')
        s.notes.append(('wait',round(t-s.t0,3),round(time.time()-s.t0,3))); return last
    def mark(s,name):
        """names this moment for the film. NAME~8 may be sped up to 8 times until the next mark, and ~0 leaves it out"""
        s.marks.append((name,round(time.time()-s.t0,3)))
    recorder=None
    def rec(s):
        """starts filming, if REC says where to"""
        out=os.environ.get('REC'); s.settle(.3); s.notes=[]; s.marks=[]; s.t0=time.time()
        if not out: return
        log=open(out+'.log','w'); s.recorder=subprocess.Popen(['nice','-n','-0','ffmpeg','-y','-loglevel','info','-thread_queue_size','512','-f','x11grab','-framerate','30','-video_size','1280x1024','-draw_mouse','0','-i',f':{D}+320,88','-c:v','libx264','-preset','ultrafast','-crf','4','-pix_fmt','yuv444p',out+'.mkv'],stdin=subprocess.DEVNULL,stderr=log)
        for k in range(100):
            time.sleep(.1); m=re.search(r'start: ([\d.]+)',open(out+'.log').read())
            if m and os.path.exists(out+'.mkv') and os.path.getsize(out+'.mkv')>0: break
        s.t0=float(m[1]); time.sleep(.5)
    def end_rec(s,ok=True):
        if not s.recorder: return
        s.mark('end'); time.sleep(.6); s.recorder.send_signal(signal.SIGINT); s.recorder.wait(); json.dump(dict(ok=ok,notes=s.notes,marks=s.marks),open(os.environ['REC']+'.json','w'))
    def rest(s,t): time.sleep(t)
    def wander(s,x,y,pace=.6): s.move(x,y,pace)
    # --- things done several times
    def dup(s,n,x=0,y=0,turn=0,fade=None,ok=True):
        """Edit > Duplicate: n copies, moved and turned that much in all"""
        s.cmd('Edit/Duplicate',.5); s.field(387,187,str(n)); 
        if x: s.field(140,215,f'{x} pt')
        if y: s.field(232,215,f'{y} pt')
        if turn: s.field(140,248,str(turn))
        if fade: s.press(258,296); s.hit(427,296,small=5000); s.settle(.3); s.press(*s.LIST(s.COL.index(fade))); s.hit(*s.LISTOK,small=20000)
        if ok: s.hit(127,345,small=5000); s.settle(.4)
    def clone(s):
        for n in range(4):
            if s.cmd('Edit/Clone',.25)>2000: return
            print('clone again')
        raise SystemExit('no clone')
    def carry(s,x,y,x2,y2):              # drags what's at x,y on the page to x2,y2
        return s.pull(*s.at(x,y),*s.at(x2,y2),least=.2)
    def none(s,x,y): s.use('arrow'); s.press(*s.at(x,y),least=.2)      # click on nothing, so what's chosen next only affects new things
    def prep(s,pen,fill,width=1):
        """before filming: whole page, nothing selected, and what new objects will look like. The click is on the grey outside the page, so it can't pick anything up"""
        s.true(); s.whole(); s.use('arrow'); s.press(400,45,least=.3)
        s.pen(pen or 'Plank'); s.fill(fill or 'Plank'); s.width(width)
        if not pen: s.pen(None)
        if not fill: s.fill(None)
    def shot(s,f): s.grab().save(f)
    FULL=(-4.5268,-50.5278,.88353); map=FULL      # left and top of the page area on screen, and pixels to a point
    def at(s,x,y): l,t,k=s.map; return 80+(x-l)*k,25+(y-t)*k
    def zoom(s,name,x,y,x2,y2,calibrate=False):
        """drags the magnifier over a part of the page. views.json says where that ends up (cal.sh measures it)"""
        s.use('zoom'); s.pull(*s.at(x,y),*s.at(x2,y2),least=.6)
        if not calibrate: s.map=tuple(json.load(open(VIEWS))[name])
        s.use('arrow')
    def whole(s): s.cmd('View/Full page',.6); s.map=s.FULL
    def press(s,x,y,b=1,least=.12):
        s.move(x,y); s.pause(); t=time.time(); s.down(b); time.sleep(.11); s.up(b); return s.settle(least,since=t)
    def hit(s,x,y,least=.12,wait=5,small=12,tries=2):
        """a click that must change something other than the button itself: waits for that, then until it's still"""
        for n in range(tries):
            a=s.grab(); s.move(x,y); s.pause(); a=s.grab(); t=time.time(); s.down(); time.sleep(.11); s.up()
            while time.time()-t<wait:
                time.sleep(.08); b=s.grab()
                if s.changed(a,b,(x,y))>small: return s.settle(least,since=t)
            print('nothing happened at',x,y)
        s.shot(E+'req.png'); s.done(); raise SystemExit('click had no effect: see req.png')
    def use(s,tool):
        x,y=TOOL[tool]; lit=lambda c: c[2]>c[0]+40
        for n in range(4):
            if lit(s.grab().getpixel((x*2-20,y*2-18))): s.tool=tool; return
            i=s.press(x,y,least=.1)
            if 'text' not in(tool,s.tool): s.true(i)          # its pointer has another shape
            c=s.grab().getpixel((x*2-20,y*2-18))
            if lit(c): continue
            print('tool not picked, again:',tool,c); time.sleep(.5)
        raise SystemExit('cannot pick '+tool)
    def curve(s,*pts,close=True):
        """(x,y) is a corner: click. (x,y,hx,hy) is a smooth point: press, and drag its handle. The last one gets a double click."""
        s.use('curve')
        for n,p in enumerate(pts):
            s.move(*s.at(*p[:2])); s.pause(.1,.2); s.down(); time.sleep(.1)
            if len(p)>2: s.move(*s.at(*p[2:]),1.0); time.sleep(.12)
            s.up(); time.sleep(.09)
            if n==len(pts)-1: s.down(); time.sleep(.07); s.up()
            else: s.settle(.1,limit=2)
        s.settle(.4)
        if close: s.cmd('Bezier/Make closed',.4)
    def pick(s,*pts):                             # select things: click one, shift-click the rest
        s.use('arrow')
        for n,p in enumerate(pts):
            if n==1: s.send('keydown Shift_L'); time.sleep(.1)
            s.press(*s.at(*p))
        if len(pts)>1: s.send('keyup Shift_L'); time.sleep(.1)
    def lasso(s,x,y,x2,y2): s.use('arrow'); return s.pull(*s.at(x,y),*s.at(x2,y2))
    def req(s,i=None): i=i or s.grab(); return [i.getpixel((x,2)) for x in(120,240,360)].count((255,255,255))<2     # is there a message in the top corner?
    def changed(s,a,b,at=None):   # how much of the picture is different, leaving out the title and the pointer
        a,b=a.copy(),b.copy()
        if at:
            for i in(a,b): i.paste(0,(int(at[0]*2)-16,int(at[1]*2)-16,int(at[0]*2)+60,int(at[1]*2)+60))
        d=ImageChops.difference(a.crop((0,40,1280,1024)),b.crop((0,40,1280,1024))).convert('L').point(lambda v:255 if v>24 else 0); return d.histogram()[255]
    def cmd(s,path,least=.3,win=None):
        """cmd('Object/Arrange/Front') chooses from the menus. win=True: a window must open, so try again if it doesn't"""
        win=win if win is not None else path in s.WINS
        for n in range(3):
            a=s.grab(); s._cmd(path,least); b=s.grab(); c=s.changed(a,b)
            if not win or c>20000: return c
            print('window did not open, again:',path,c); time.sleep(.5)
        raise SystemExit('no window for '+path)
    WINS={'Object/Attributes','Object/Specs','Object/Align','Layout/Pages','Layout/Layers','Layout/Grid','Layout/Snapping','Edit/Duplicate','Effects/Rotate','Effects/Warp','Effects/Rexx','Text/Font','Project/Place','Project/Export/Bitmap','Settings/Prefs','Project/Open','Project/Save as','Settings/Display','Text/Font manager'}
    def _cmd(s,path,least=.3):
        p=path.split('/'); x=MENU[p[0]]; y=ITEM[p[1]]; m=[x+s.r.randint(-6,6),5]; s.move(*m); s.pause(.05,.1); s.down(3); time.sleep(.25)
        s.move(x+s.r.randint(-4,6),y,curve=0); s.pause(.12,.2)
        if len(p)>2:
            q=SUB['/'.join(p[1:])]; s.move(q[0]-s.r.randint(10,14),y,curve=0); time.sleep(.2); s.move(*q,curve=0); s.pause(.12,.2)
        time.sleep(.12); t=time.time(); s.up(3); return s.settle(least,since=t)
    def pull(s,x,y,x2,y2,pace=.8,least=.15):     # drag, in screen positions
        s.move(x,y); s.pause(); s.down(); time.sleep(.12); s.move(x2,y2,pace); s.pause(.1,.18); t=time.time(); s.up(); return s.settle(least,since=t)
    def shape(s,tool,x,y,x2,y2,**k):              # drag on the page, in points
        s.use(tool); return s.pull(*s.at(x,y),*s.at(x2,y2),**k)
    def true(s,i=None):
        """finds the red arrow over the toolbox, and corrects any drift from lost mouse moves"""
        if i is None: s.move(30,400); time.sleep(.25); i=s.grab()
        x,y=int(s.x*2),int(s.y*2); X,Y=0,44; c=i.crop((X,Y,142,990)); a=c.load(); w,h=c.size
        red=[(u,v) for v in range(h) for u in range(w) if a[u,v][0]>200 and a[u,v][1]<120 and a[u,v][2]<120]
        if not red: print('cannot see the pointer'); s.shot(E+'lost.png'); return
        u,v=min(u for u,v in red),min(v for u,v in red)
        if not any((u+k,v+l) in red for k in(0,1) for l in(0,1)): return       # a cross, not the arrow
        a=(min(u for u,v in red)+X)/2-s.x; b=(min(v for u,v in red)+Y)/2-s.y
        if abs(a)>1.2 or abs(b)>1.2: print('drift %+.1f %+.1f at %.1fs'%(a,b,time.time()-s.t0)); s.x+=a; s.y+=b; s.ux+=round(a*s.U); s.uy+=round(b*s.U)
    def pop(s,x,y,x2,y2): return s.pull(x,y,x2,y2,least=.2)    # MUI's popup lists: hold, slide, let go
    def field(s,x,y,t,enter=True):
        """replace what's in a text box"""
        s.click(x,y); s.send('keydown Super_R','key x','keyup Super_R'); time.sleep(.12); s.type(t)
        if enter: s.key('Return')
        return s.settle(.1)
    def specs(s,l,t,r,b):
        """exact edges of the selected object, in points"""
        s.cmd('Object/Specs',.6); s.field(385,222,f'{l} pt'); s.field(540,222,f'{t} pt'); s.field(385,239,f'{r} pt'); s.field(540,239,f'{b} pt'); s.hit(136,343,small=3000); s.settle(.4)
    # --- the toolbox's own lists
    COL=list(C)              # the names in the colour list, in order
    GRAD=list(G)            # the same for the gradient list
    WIDTHS=[0,.5,1,2,3,4,5,6,7,8]; ENDS=['none','Round cap','Standard','Thin','Large','Rounded','Dimension','Pointer','Straight side','Double','Circle']
    def popup(s,tool,x,y,spot):
        """opens a list from the toolbox, checks it's there, and chooses. spot: a place in the main window the list covers"""
        a=s.grab().crop(spot); size=a.size[0]*a.size[1]
        covered=lambda: ImageChops.difference(a,s.grab().crop(spot)).convert('L').point(lambda v:255 if v>12 else 0).histogram()[255]>size*.3
        for n in range(3):
            s.press(*TOOL[tool],least=.2)
            if covered(): break
            print('list did not open:',tool); time.sleep(.4)
        else: raise SystemExit('no list for '+tool)
        s.pause(.1,.25); s.press(x,y,least=.25)
        for k in range(20):
            if not covered(): break
            if k==3: s.move(30,420)             # it may be the help bubble, for the button that was under the list
            time.sleep(.15)
        if covered():
            print('list open after choosing:',tool); s.press(*TOOL[tool],least=.6)
            if covered(): raise SystemExit('list still open: '+tool)
            return False
        return True
    def colour(s,which,name):
        x={'pen':42,'fill':74}[which]; i=None if name is None else s.COL.index(name)
        return s.popup(which,*((x-22,240) if i is None else (x+16*(i%17),231+14*(i//17))),(90,424,140,520))
    def pen(s,name):
        s.colour('pen',name)
    def fill(s,name):
        s.colour('fill',name)
    def width(s,w): s.popup('width',66,265+16*s.WIDTHS.index(w),(30,600,130,800))
    def dash(s,n): s.popup('dash',66,243+10*n,(30,500,130,640))
    def end(s,which,name):
        y=dict(zip(s.ENDS,(284,300,316,332,348,364,380,396,412,428,444)))[name]; s.popup(which,{'start':57,'end':86}[which],y,(80,570,140,860))
    # --- the attributes window
    TICK=dict(pen=(313,298),fill=(313,313),width=(313,328),dash=(443,298),join=(443,313),ends=(443,328))
    def ticks(s,*want):
        i=s.grab()
        for k,(x,y) in s.TICK.items():
            on=sum(n for n,c in i.crop((x*2-12,y*2-9,x*2+12,y*2+9)).getcolors(9999) if sum(c)<200)>12
            if on!=(k in want): s.press(x,y)
        i=s.grab()
        for k,(x,y) in s.TICK.items():
            on=sum(n for n,c in i.crop((x*2-12,y*2-9,x*2+12,y*2+9)).getcolors(9999) if sum(c)<200)>12
            if on!=(k in want): print('tick wrong:',k)
    KIND=dict(none=197,solid=207,pattern=217,gradient=227,bitmap=237)
    def radio(s,x,y):
        """x is on the label, a little to the right of the button, as the window's layout moves with the length of the names"""
        def lit():
            i=s.grab(); return any((lambda c: c[2]>c[0]+30)(i.getpixel((u,y*2))) for u in range(x*2-80,x*2-20,3))
        for n in range(4):
            if lit(): return
            s.press(x,y,least=.25)
            for k in range(12):
                if lit(): return
                time.sleep(.2)
        raise SystemExit(f'radio button {x},{y} did not take')
    def attrs(s,fill=None,pen=None,width=None,join=None,ok=True,keep=False):
        """fill=('gradient','NAME') and so on, through Object > Attributes. Only changes what's asked for."""
        s.cmd('Object/Attributes',.6); want=[k for k,v in dict(fill=fill,pen=pen,width=width,join=join).items() if v is not None]
        for v,x,ex in((pen,232,236),(fill,386,390)):
            if v is None: continue
            s.radio(x,s.KIND[v[0]])
            if len(v)>1: s.hit(ex,265,small=20000); s.choose(v)
        if not keep: s.ticks(*want)
        if width is not None or join:
            s.hit(278,171,small=2000)
            if width is not None: s.field(220,327,f'{width} pt')
            if join: s.press(319,{'miter':203,'bevel':258,'round':312}[join])
            s.hit(190,171,small=2000)
        if ok: s.hit(203,353,small=20000); s.settle(.2)
    def choose(s,v):
        i=(s.GRAD if v[0]=='gradient' else s.COL).index(v[1]); s.press(*s.LIST(i)); s.hit(*s.LISTOK,small=20000)
    LISTOK=(275,485)
    @staticmethod
    def LIST(i): return 310,64+17*i
    def done(s):
        if s.x is not None: open(POS,'w').write(f'{s.x} {s.y}')
if __name__=='__main__':
    s=Studio()
    sys.path.insert(0,os.path.join(os.path.dirname(os.path.abspath(__file__)),'lib')); from art import *; ok=False
    try: exec(sys.stdin.read(),dict(globals(),s=s)); ok=True
    finally: s.end_rec(ok); s.done(); s.shot(os.path.expanduser('~/tmp/drawstudio-re/church/emu/g.png'))
