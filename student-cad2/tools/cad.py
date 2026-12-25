# cad.py - STudent-CAD2 by its own units, on top of h.py. Run on the emulator machine. Zoom 1.0, sheet scrolled to 0,0: 10 units to a pixel.
import sys,time,os,subprocess
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
import h
T={n:(213+42*(i%6),172+34*(i//6)) for i,n in enumerate('fbox fround fcircle fellipse pie epie arc earc line poly x text box round circle ellipse'.split())}
U=10; X0=0; Y0=0
def P(x,y): return (x-X0)/U+1,(y-Y0)/U+60
def do(*c):
    for i in c: h.do(i)
mode='H'
def draw():
    global mode
    if mode!='Z': do('k:space','w:.3'); mode='Z'
def hand():
    global mode
    if mode!='H': do('k:space','w:.3'); mode='H'
EMPTY=(600,360)
def dark(x,y,w=30,g=22):
    r=subprocess.run(['import','-display',h.DISP,'-window','root','-crop','%dx%d+%d+%d'%(w,g,x-w/2,y-g/2),'-colorspace','gray','-format','%[fx:mean]','info:'],capture_output=True,text=True).stdout
    return float(r or 1)<.5
def tool(n):
    'picks a tool in the chooser and looks whether its square went black'
    hand()
    for i in range(3):      # the double-click is sometimes missed; then nothing opens, and it's done again
        was=look(); do('d:%d,%d'%EMPTY,'w:.6'); settle()
        if look()!=was: break
    for i in range(5):
        do('m:%d,%d'%T[n],'w:.2','l:%d,%d'%T[n],'w:.2')
        if dark(T[n][0]-18,T[n][1],3,20): break
        if i==2: do('d:%d,%d'%EMPTY,'w:1.2')
    else: print('tool failed',n)
    do('k:Return','w:.7')
def at(x,y,c='c'): do('%s:%g,%g'%(c,*P(x,y)))
def put(x1,y1,x2,y2):
    'one object from corner to corner: press, drag, let go, double-click'
    draw(); do('g:%g,%g,%g,%g'%(*P(x1,y1),*P(x2,y2)),'w:.2'); at(x2,y2,'d'); do('w:.4')
def new(name):
    global mode
    hand(); do('k:Control_L+n','w:1.2','k:Escape','t:'+name+'.ZEI','k:Return','w:1.5','i:Z,5','c:243,238','k:Return','w:.8'); raster(10)
def raster(n): do('i:S,8','c:274,185','k:Escape','t:%05d'%n,'k:Return','w:.5')
def save(): hand(); do('k:Control_L+s','w:1.5')
def shot(n): do('m:600,370','w:.3','s:'+n)

def line(typ=0,width=0,beg=0,end=0):
    'numbers are the rows of the dialog, 1 is the top one; 0 leaves it'
    hand(); do('i:S,2','w:.6')
    for n,x in ((typ,141),(width,246),(beg,369),(end,451)):
        if n: do('l:%d,%d'%(x,166+16*n))
    do('k:Return','w:.6')
def border(): hand(); do('i:S,2','w:.6','l:369,248','k:Return','w:.6')
def fill(c,r): hand(); do('i:S,4','w:.6','l:%d,%d'%(185+33*c,94+33*r),'k:Return','w:.8')
def text(forms=(),size=0,angle=0,own=None):
    hand(); do('i:S,3','w:.6')
    for f in forms: do('l:188,%d'%(156+18*f))
    if own: do('k:Escape','t:'+own)
    if size: do('l:321,%d'%(156+18*size))
    if angle: do('l:411,%d'%(156+18*angle))
    do('k:Return','w:.6')
def angles(a,b): hand(); do('i:S,1','w:.6','k:Escape','t:%03d'%a,'k:Tab','k:Escape','t:%03d'%b,'k:Return','w:1.2')
def look(): return subprocess.run(['import','-display',h.DISP,'-window','root','-crop','240x130+215+130','+repage','-depth','8','gray:-'],capture_output=True).stdout
def settle(calm=.35,most=5):
    'wait until the screen has been still for a moment, as a person would'
    t0=time.time(); last=None; since=t0
    while time.time()-t0<most:
        p=subprocess.run(['import','-display',h.DISP,'-window','root','-crop','640x400+0+0','+repage','-depth','8','gray:-'],capture_output=True).stdout
        if p!=last: last=p; since=time.time()
        elif time.time()-since>=calm: return
        time.sleep(.05)
def none(): settle(); hand(); do('c:%d,%d'%EMPTY,'w:.15'); settle()
def close(): hand(); do('c:11,30','w:1.5')
def write(s,x,y,n=None):
    'the text tool asks for the text when drawing starts, and goes back to the hand by itself'
    tool('text'); do('k:space','w:1.2','k:Escape','t:'+s)
    if n: do('s:'+n)
    do('k:Return','w:.8'); put0(x,y)
def put0(x,y): at(x,y,'m'); do('w:.1','down','w:.2','up','w:.2'); at(x,y,'d'); do('w:.5')
def ok(): do('k:Return','w:.8')
def pick(x,y): hand(); at(x,y); do('w:.15'); settle()
def all_(): hand(); do('k:Control_L+a','w:.5')
def macro(n): do('i:M,7','w:.6','k:Escape','t:'+n,'k:Return','w:.3'); settle()
FAC={'0.2':(231,197),'0.5':(231,213),'0.8':(231,229),'1.5':(352,197),'2.0':(352,213),'3.0':(352,229),'4.0':(352,245)}
def size(f): do('i:E,8','w:.8','l:%d,%d'%FAC[f]); ok()
def turn(): do('i:E,3','w:.8'); ok()
def mirh(): do('i:E,4','w:.8'); ok()
def mirv(): do('i:E,5','w:.8'); ok()
def copy(): do('i:E,2','w:.8'); ok()
def drag(x,y,dx,dy):
    'move what is marked: press on it, drag, let go'
    hand(); at(x,y,'m'); do('w:.3','down','w:.6'); at(x+dx,y+dy,'m'); do('w:.4','up','w:.6')
def down(): do('i:M,9','w:.8')
def up(): do('i:M,10','w:.8')
def add(x,y): do('raw+Shift_L','w:.1'); at(x,y); do('w:.3','raw-Shift_L','w:.1'); settle()
def msave(n): do('i:M,2','w:1.5','k:Escape','t:'+n+'.ZEI','w:.3','k:Return','w:2.5')
