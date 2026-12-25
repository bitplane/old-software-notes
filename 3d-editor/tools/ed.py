"""ed.py - 3D Editor by hand, but quicker: each function clicks and types what a person would. For 1024 by 768,
with the main window dragged to its place at the top left (new() does that). Import it, or: ed.py 'python; statements'"""
import sys,os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from a import do
import a
def go(*c):
    for i in c: do(i)
TOOLS=dict(select=(48,103),rotate=(83,103),scale=(48,137),fit=(83,137),twist=(48,171),taper=(83,171),object=(48,205),viewer=(83,205),
 zoom=(48,239),colour=(83,239),light=(48,273),matrix=(83,273),plane=(48,307),mesh=(83,307),extrude=(48,341),sweep=(83,341))
def at(p): return f'{p[0]},{p[1]}'
def tool(n): go('c:'+at(TOOLS[n]),'w:.6')
def fields(*v):
    "fills the fields of a box, Return after each; the last Return is OK"
    for i,x in enumerate(v): go(f'u:{x}','k:Return','w:.15')
    go('w:.5')
def click(x,y): go(f'c:{x},{y}','w:.4')
def coords(x,y,*v): click(x,y); fields(*v)
def shot(n,box='20,40,590,385'): go('m:700,680','w:.4',f's:{n},{box}')
def nosel(): tool('select'); click(500,310)
def base():
    'closes the scene and opens our own empty one, from the Base folder'
    close(); go('d:797,566','w:2.5','g:300,386,300,60','w:.6')
def new(first=False):
    "closes the scene without saving and starts another, from the maker's own default"
    if not first: close()
    go('c:905,760','w:2','g:300,386,300,60','w:.6')
def close():
    go('k:Escape'); click(132,60); go('w:.6')
    click(642,479); go('w:1')              # Discard, if it asks; otherwise the click lands on the bare background
FOLDER='HostFS::HostFS.$.Drawings.'
def save(name):
    go('c:300,60','k:F3','w:.7',f'u:{FOLDER}{name}','k:Return','w:1.2')
def export(kind,name):
    "kind: baud bau draw qrtd qrt"
    y={'baud':182,'bau':202,'draw':222,'qrtd':242,'qrt':262}[kind]
    go('n:250,150','w:.4','m:305,162','w:.4','m:350,162','m:350,182','m:405,182','w:.5',f'm:450,182',f'm:450,{y}',f'm:538,{y}','w:.6')
    go(f'u:{FOLDER}{name}','k:Return','w:1.5')
VIEW=dict(persp='F1',xy='F2',yz='F3',xz='F4',iso='F5')
def view(n): go('c:300,60','k:Shift_L+'+VIEW[n],'w:.6')
def rgb(x,y,v,ok): click(x,y); go(f'u:{v[0]}','k:Return',f'u:{v[1]}','k:Return',f'u:{v[2]}','w:.2'); click(576,ok); go('w:.3')
def colour(i,name,diff=None,mirror=None,spec=None,coef=None,trans=None,index=None,smooth=None):
    "edits colour number i (as listed), or makes a new one with i=None"
    tool('colour'); click(468,395); go('w:.3'); click(490,405 if i is None else 425); go('w:.6')
    if i: click(677,257); click(756,279+20*i)
    if diff: rgb(612,350,diff,469)
    if mirror: rgb(612,467,mirror,507)
    if spec or trans or coef is not None or index is not None or smooth is not None:
        click(677,505); click(677,450)
        if spec: rgb(611,336,spec,507)
        if coef is not None: click(611,397); go(f'u:{coef}')
        click(677,480)
        if trans: rgb(611,336,trans,507)
        if index is not None: click(611,397); go(f'u:{index}')
        if smooth is not None: click(360,493 if smooth else 467)
    click(560,257); go(f'u:{name}'); 
    if __name__!='__main__' and os.environ.get('SHOW'): shot('col')
    click(580,549); go('w:.5')
def paint(i): tool('colour'); click(468,395); go('w:.3'); click(500,(509+20*i) if i>=0 else 477)
def plane(*c):
    "four corners"
    nosel(); tool('plane')
    for p,q in zip(((206,395),(206,369),(353,369),(353,395)),c): coords(*p,*q)
def move(x,y,z): tool('select'); coords(266,392,x,y,z)
def rotate(x,y,z): tool('rotate'); coords(255,392,x,y,z)
def scale(x,y,z): tool('scale'); coords(248,390,x,y,z)
if __name__=='__main__':
    for s in sys.argv[1:]: exec(s)
