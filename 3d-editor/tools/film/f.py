"""f.py - the film's steps in 3D Editor, on top of the tools of the learning stage.
The window stands OX further right than there and is as large as it goes, so the info box is DY lower."""
import sys,os,time; sys.path.insert(0,os.path.expanduser('~/tmp/3d-editor-learn/tools'))
from ed import *
import ed
OX,DY=140,209; CX,CY=552,304          # CX,CY: where 0,0 is
def tool(n): x,y=TOOLS[n]; go(f'c:{x+OX},{y}','w:.6')
def I(x,y): click(x+OX,y+DY)                   # something in the info box
def typ(x,y,*v): I(x,y); fields(*v)
def step(n): tool('select'); typ(477,397,n,n,n)
def bg(): click(300,200)                  # an empty spot of the drawing
def view(n): go(f'c:{300+OX},60','k:Shift_L+'+VIEW[n],'w:.8')
def big():
    "once, off camera: the window to its place and size"
    go(f'g:320,60,{320+OX},60','w:.8',f'g:{547+OX},343,{960},628','w:1')
Z=100; NCOL=6
def zoom(n):
    global Z
    tool('zoom'); I(256,368); go('w:.4',f'u:{n}','k:Return','w:.6'); Z=n
def P(x,y): return CX+x*Z/200,CY-y*Z/200          # a place in the drawing, as a dot on the screen
def pt(x,y): px,py=P(x-(12 if x==0 else 0)*0,y); go(f'c:{px-(3 if x==0 else 0):g},{py:g}','w:.7')
def nosel(): tool('select'); bg()
def sweep(pts,faces=16):
    "an outline of points on the 50 grid, turned round"
    nosel(); tool('sweep'); go('w:.6'); I(445,372); go('w:1.4')
    for q in pts: pt(*q)
    I(238,396); go(f'u:{faces}')
def done(): I(555,371); go('w:1')
def cmd(c): go('k:F12','w:.8','t:'+c,'k:Return','w:.5','k:Return','w:1.5')
def start():
    "off camera, right after a restart: no folders open, our scene with nothing but colours in it, the window in place"
    for d in('Drawings','Base'): cmd('Filer_CloseDir HostFS::HostFS.$.'+d)
    cmd('Filer_Run HostFS::HostFS.$.Base.kitchen'); go('w:1.5','g:300,386,300,60','w:.6'); big(); view('xy')
def close(): go('k:Escape'); click(132+OX,60); go('w:.6'); click(642,479); go('w:1')
def scale(x,y,z): tool('scale'); typ(248,390,x,y,z)
def move(x,y,z): tool('select'); typ(266,392,x,y,z)
def paint(i): tool('colour'); I(468,395); go('w:.3'); I(500,589-20*NCOL+20*i)        # i counts the list: 0 Shade 1 Wood 2 Stools 3 Cord 4 Sight 5 Floor 6 Bulb
def newobject(n): nosel(); tool('object'); I(238,372); go(f'u:{n}','k:Return','w:.5'); tool('select')
def pick(i): tool('object'); I(313,372); go('w:.3'); I(380,445+20*i)
def edit(i): nosel(); pick(i); I(388,394); tool('select')
def put(i,x,y,z): nosel(); pick(i); I(388,367); typ(248,398,x,y,z)
def line(a,b):
    "a line of sight: a plane with two corners in one place, twice"
    nosel(); tool('plane')
    for p,q in zip(((206,395),(206,369),(353,369),(353,395)),(a,a,b,b)): typ(*p,*q)
def plane4(*c):
    "a plane from four typed corners"
    nosel(); tool('plane')
    for p,q in zip(((206,395),(206,369),(353,369),(353,395)),c): typ(*p,*q)
def viewer(a,b,d): tool('viewer'); typ(265,392,a,b,d)
def shot(n): go('m:960,700','w:.4',f's:{n}')
# 10 units are an inch, 0,0,0 is the middle of the bulb. Parts are drawn bigger, on the grid of 50, and scaled down
# every outline that shows its middle ends there: faces that begin in it are black in Preview
def bulb(): sweep(((0,250),(-200,150),(-250,0),(-200,-150),(0,-250)),12); done(); scale(.04,.04,.04)
# an outline that starts where the one before it started loses its first point, so the cord starts at -100 and the stool at -150
def cord(): sweep(((-100,0),(-100,50),(-50,50),(-50,250),(-500,250),(-500,300),(0,300)),8); done(); scale(.05,1.2,.05)
def shade(edge): sweep(((-400,edge),(-150,300),(0,300))); done(); scale(.2,.2,.2)
def table(): sweep(((-350,-450),(-350,-400),(-50,-350),(-50,200),(-500,250),(-500,300),(0,300))); done(); scale(.4,.4,.4); move(0,-420,0)
def stool(): sweep(((-150,0),(-50,50),(-50,350),(-200,400),(-200,450),(0,450)),12); done(); scale(.4,.4,.4)
def newcolour(): tool('colour'); I(468,395); go('w:.3'); I(490,485-20*NCOL); go('w:.8')
def bulbcolour():
    "a new colour, Bulb, on the bulb that is picked"
    global NCOL
    newcolour(); ed.rgb(612,350,(100,80,0),469); click(560,257); go('u:Bulb','w:.3'); click(580,549); go('w:.5'); NCOL=7
def preview(n,wait=6): go(f'n:{250+OX},150','w:.4',f'm:{305+OX},242','w:.4',f'm:{350+OX},242',f'm:{350+OX},376',f'c:{352+OX},376',f'w:{wait}',f's:{n}','k:space','w:1.5')
def lamp(x,y,z): nosel(); tool('light'); typ(290,370,x,y,z)
def openf(n,folder='Base'):
    "off camera: opens a scene of ours by the command line"
    close(); go('k:F12','w:.8',f't:Filer_Run HostFS::HostFS.$.{folder}.{n}','k:Return','w:.5','k:Return','w:3','g:300,386,300,60','w:.6'); big()
def deeper(edge):
    "the shade's outline again, with its first point pulled down"
    tool('sweep'); I(445,372); go('w:.8'); (x,y),(u,v)=P(-400,-150),P(-400,edge); go(f'g:{x:g},{y:g},{u:g},{v:g}','w:.5'); I(238,396); go('u:16','w:.3')
if __name__=='__main__':
    for s in sys.argv[1:]: exec(s)
