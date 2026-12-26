# cad.py - SuperCAD by its own tools, on top of h.py. Positions are pixels of the normal view (sheet x = px, y = py-19)
import sys,time,os,subprocess
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
import h
def do(*c):
    for i in c: h.do(i)
def settle(calm=.3,most=6):
    'wait until the screen has been still for a moment, as a person would'
    t0=time.time(); last=None; since=t0
    while time.time()-t0<most:
        p=subprocess.run(['import','-display',h.DISP,'-window','root','-crop','640x400+0+0','+repage','-depth','8','gray:-'],capture_output=True).stdout
        if p!=last: last=p; since=time.time()
        elif time.time()-since>=calm: return
        time.sleep(.04)
BAR={n:x for n,x in zip('B1 B2 B3 B4 B5 B6'.split(),(10,31,52,73,94,115))}
BAR.update(zip('S1 S2 S3'.split(),(144,165,186))); BAR.update(zip('line rect circle ellipse kidney text'.split(),(213,234,255,276,297,318)))
BAR.update(filled=345,hollow=366); BAR.update(zip('e1 e2 e3 e4 e5 e6 e7 e8'.split(),(393,414,435,456,477,498,519,540))); BAR.update(left=567,up=588,down=609,right=630)
def lit(n):
    'is this button black? looks at a strip at its left edge'
    r=subprocess.run(['import','-display',h.DISP,'-window','root','-crop','2x14+%d+383'%(BAR[n]-11),'-colorspace','gray','-format','%[fx:mean]','info:'],capture_output=True,text=True).stdout
    return float(r or 1)<.3
TOOLS='line rect circle ellipse kidney text filled hollow'.split()
def grab(): return subprocess.run(['import','-display',h.DISP,'-window','root','-crop','640x400+0+0','+repage','-depth','8','gray:-'],capture_output=True).stdout
def bar(n,w=.6):
    'a tool that is on already is left alone, because a click would turn it off'
    if n in TOOLS and lit(n): return
    settle(.2); do('m:%d,389'%BAR[n]); settle(.25); p=grab()
    for i in (0,1,2):
        do('c:%d,389'%BAR[n],'w:%g'%min(w,.3)); settle()
        if grab()!=p: return
        print('button again',n,flush=True)
    shot('h_failed'); sys.exit('button %s does nothing'%n)
def off():
    for n in TOOLS[:6]:
        if lit(n): do('c:%d,389'%BAR[n],'w:.6')
def black(m):
    'is this menu title black? It stays so while the command has a box open'
    r=subprocess.run(['import','-display',h.DISP,'-window','root','-crop','40x14+%d+3'%({'F':92,'A':168,'E':262,'B':368}[m]-20),'-colorspace','gray','-format','%[fx:mean]','info:'],capture_output=True,text=True).stdout
    return float(r or 1)<.5
def menu(m,r,w=.8):
    'picks a command. Where a box has to open, it looks whether one did, and picks once more if not'
    settle(.2); off()
    for i in (0,1,2):
        for k in (0,1,2):          # the menu has to drop down first
            do('m:%d,9'%({'F':92,'A':168,'E':262,'B':368}[m]),'w:.35')
            if black(m): break
            print('menu did not drop',m,r,flush=True); do('m:320,200','w:.4')
        do('i:%s,%d'%(m,r),'w:%g'%w)
        if not (m=='E' or (m,r) in (('F',2),('A',12))): return
        settle()
        if black(m): return
        print('menu again',m,r,flush=True)
    shot('h_failed'); sys.exit('menu %s %d does not open'%(m,r))
def on(n):
    'is this layer button black? Three columns at its left edge, which are gray on the others'
    r=subprocess.run(['import','-display',h.DISP,'-window','root','-crop','3x14+%d+383'%(BAR[n]-9),'-colorspace','gray','-format','%[fx:mean]','info:'],capture_output=True,text=True).stdout
    return float(r or 1)<.2
def edit(n):
    for i in (0,1,2):
        menu('A',8); bar(n,1)
        if on(n): return
        print('layer again',n,flush=True)
    shot('h_failed'); sys.exit('no layer '+n)
HELP=False
def at(*p):
    for x,y in p: do('c:%g,%g'%(x,y),'w:.15'); settle(.2)
def end(x,y): do('w:.4','c:%g,%g,3'%(x,y),'w:.5'); settle()
def shot(n): do('s:'+n)
def pattern(c,r): settle(); menu('E',3,.3); settle(); do('c:%d,%d'%(224+70*c,101+24*r),'w:.2'); settle()
def new(): edit('B1')
def save(n,row=2): off(); settle(); menu('F',row,1.5); do('t:'+n,'k:Return','w:2')
def rect(x1,y1,x2,y2): bar('rect'); at((x1,y1),(x2,y2))
def circ(x,y,r,a=None,b=None):
    'whole circle, or start and sweep as sideways steps'
    bar('circle'); at((x,y),(x+r,y))
    if a is None: do('c:%d,%d,3'%(x+r,y),'w:.5')
def box(x1,y1,x2,y2): do('g:%d,%d,%d,%d'%(x1,y1,x2,y2),'w:.8')
def pick(x,y): do('c:%d,%d'%(x,y),'w:.7')
def drag(x1,y1,x2,y2): do('g:%d,%d,%d,%d'%(x1,y1,x2,y2),'w:.8')
def symbol(name,px,py,s='S1',grow=0):
    'what is marked becomes a symbol, put on the symbol page with its middle at px,py'
    menu('A',12,1); shot('h_name'); do('t:'+name,'k:Return','w:1')
    for i in range(grow): bar('e6',.3)
    bar(s,1); bar(s,1.5) if FIRST.pop(s,0) else None
    do('m:%d,%d'%(px,py),'w:.3','c:%d,%d'%(px,py),'w:1','c:560,360,3','w:1')
FIRST={}
def move(x1,y1,x2,y2): do('c:%d,%d'%(x1,y1),'w:.5','m:%d,%d'%(x2,y2),'w:.3','c:%d,%d'%(x2,y2),'w:.8')
def unmark(): do('c:20,365','w:.8')
LY=(87,101,115,129,157)
def line(typ=None,a=None,b=None,thick=0):
    'typ 0-4, ends a and b 0-2 (plain, arrow, round), thick = clicks on the width'
    menu('E',2,.8)
    if typ is not None: do('c:320,%d'%LY[typ],'w:.3')
    if a is not None: do('c:275,%d'%(180+20*a),'w:.3')
    if b is not None: do('c:385,%d'%(180+20*b),'w:.3')
    for i in range(thick): do('c:290,240','w:.4')
def lok(): do('c:321,303','w:.8')
def text(styles=(),size=0,turn=0):
    menu('E',1,.8)
    for s in styles: do('c:280,%d'%(83+18*s),'w:.3')
    for i in range(size): do('c:320,198','w:.3')
    for i in range(turn): do('c:320,223','w:.3')
def tok(): do('c:375,280','w:.8')
def write(t,x,y): bar('text'); do('c:%d,%d'%(x,y),'w:.3','t:'+t,'w:.2','c:%d,%d,3'%(x,y),'w:.4','m:%d,%d'%(x,y),'w:.2','c:%d,%d'%(x,y),'w:.6')
LY=(87,101,115,129,143,157)
def seg(x1,y1,x2,y2): bar('line',.3); at((x1,y1),(x2,y2)); end(x2,y2)
def arc(tool,cx,cy,rx,ry,a,s):
    'start a and sweep s in degrees, as sideways steps of the mouse from the radius point'
    bar(tool,.4); x,y=cx+rx,cy+ry; at((cx,cy),(x,y))
    for d in (a,a+s): do('m:%d,%d'%(x+d,y)); settle(); at((x+d,y))
    settle(.4)
def full(tool,cx,cy,rx,ry): bar(tool,.4); at((cx,cy),(cx+rx,cy+ry)); end(cx+rx,cy+ry)
def symbol(name,px,py,s='S1',grow=0,shots=None):
    'what is marked becomes a symbol, put on the symbol page with its middle at px,py; it stays marked in the drawing'
    menu('A',12,1); shot('h_name'); do('t:'+name,'k:Return','w:1.5')
    for i in range(abs(grow)): bar('e6' if grow>0 else 'e7',.4)
    if shots: shot(shots+'1')
    bar(s,2); do('m:%d,%d'%(px,py),'w:.5','c:%d,%d'%(px,py),'w:1.5')
    if shots: shot(shots+'2')
    do('c:560,360,3','w:1.5')
def place(px,py,x,y,s='S1',keys=()):
    'takes the symbol from its page (it lands where it stood on the page, marked), moves it to x,y, then presses the given buttons'
    bar(s,1.5); do('c:%d,%d'%(px,py),'w:.5'); settle()
    do('c:%d,%d'%(px,py),'w:.4'); settle(); do('m:%d,%d'%(x,y),'w:.3'); settle(); do('c:%d,%d'%(x,y),'w:.5'); settle()
    for k in keys: bar(k,.6)
