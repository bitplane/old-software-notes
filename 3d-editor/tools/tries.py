#!/usr/bin/env python3
"""tries.py NAME... - smaller questions, one function each. Pictures: shots/y-*.png"""
import sys,os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from make import *
from ed import plane
FULL='0,0,1024,790'
import make; make.plane_=plane
def menu(a,b,c=None):
    "the main menu: line a, then line b of the submenu (y places), then line c"
def noname():
    "save with only a name in the box"
    base(); plane(*Q); go('c:300,60','k:F3','w:.7','u:abc'); shot('y-savebox'); go('k:Return','w:1'); go(f's:y-noname,{FULL}'); go('k:Return','w:.5')
def keep():
    "is a sweep's outline there when it's picked again?"
    base(); sweep(P2,90,4,shift=15); tool('sweep'); shot('y-keep')
def shiny():
    "opens a shiny colour and only clicks OK"
    base(); colour(1,'Rust',spec=(71,72,73),coef=12.5,smooth=False); save('shiny1'); tool('colour'); click(468,395); go('w:.3'); click(490,425); go('w:.6')
    click(677,257); click(756,299); shot('y-shiny'); click(677,505); click(677,450); click(677,480); shot('y-shiny2'); click(360,467); click(580,549); save('shiny2')
def merge():
    "drops a scene with one plane onto an open one, saves, then closes"
    base(); plane(*Q); tool('select'); go('g:797,566,300,150','w:2.5',f's:y-merge,{FULL}'); tool('object'); click(313,372); shot('y-merge2','20,40,680,560'); go('k:Escape'); tool('colour'); click(468,395); shot('y-merge3','20,40,680,660'); go('k:Escape')
    save('merged'); go('w:1',f's:y-merge4,{FULL}'); close(); go('w:2',f's:y-merge5,{FULL}')
def views():
    base(); lamp((-150,120,-200),(0,0,0)); plane(*Q); paint(1); sweep(P2,360,8); paint(2); tool('select'); click(500,310); view('iso'); go('c:300,60','k:F6','w:1'); shot('y-colours'); go('k:F5','w:.8'); shot('y-nodes'); go('k:F5','k:F6','w:.5')
    click(457,367); shot('y-grid'); click(457,367); go('k:F4','w:1.5',f's:y-newview,{FULL}')
def adjust():
    base(); plane(*Q); plane((-150,-100,0),(-150,-60,0),(-50,-60,0),(-50,-100,0)); nosel(); view('xy'); click(273,157); shot('y-pick1'); go('a:293,249','w:.8'); shot('y-pick2'); click(500,310); go('g:150,120,480,300','w:.8'); shot('y-pick3')
def info():
    go('c:300,60'); go('n:905,760','w:.6'); go(f's:y-iconmenu,{FULL}','m:905,650','w:.3','m:965,650','w:.8',f's:y-info,{FULL}'); go('k:Escape','n:905,760','w:.5','c:905,683','w:1',f's:y-choices,{FULL}')
def preview():
    go('c:300,60','n:250,150','w:.4','m:305,242','w:.4','m:350,242','m:350,374','w:.5',f's:y-viewmenu,{FULL}','c:350,374','w:12',f's:y-preview,{FULL}','k:space','w:4',f's:y-preview2,{FULL}')
def star(c): go('k:F12','w:.8',f't:{c}','k:Return','w:.8','k:Return','w:1.5')
def again():
    "opens every scene from the command line and saves it into the folder Again"
    import glob
    for n in sorted(os.path.basename(f)[:-4] for f in glob.glob(os.path.expanduser('~/tmp/3d-editor-learn/work/rpc/hostfs/Drawings/*,050'))):
        star('Filer_Run HostFS::HostFS.$.Drawings.'+n); go('w:.8')
        if n=='plane': go(f's:y-again,{FULL}')
        go('g:300,386,300,60','w:.5','c:300,60','k:F3','w:.7',f'u:HostFS::HostFS.$.Again.{n}','k:Return','w:1.2'); close()
def draws():
    for n in('plane-iso','meshed-iso','nested-iso'): star('Filer_Run HostFS::HostFS.$.Drawings.'+n); go('w:4',f's:y-draw-{n},{FULL}')
def rest():
    base(); plane(*Q); tool('select'); key('c'); key('v'); shot('y-paste'); key('x'); shot('y-cut'); save('t-paste'); go('k:Delete','w:.5'); shot('y-delete')
    base(); pair_(); key('l'); shot('y-splitmesh'); save('t-splitmesh')
    base(); flag(); shot('y-inflag'); go('n:250,150','w:.4','m:305,222','w:.4','m:350,222','w:.4',f's:y-objmenu,{FULL}','c:350,222','w:1',f's:y-makeroot,{FULL}','k:Return','w:.5'); save('t-makeroot')
    base(); plane(*Q); go('n:250,150','w:.4','m:305,242','w:.4','m:350,242','m:350,314','m:392,314','w:.8',f's:y-fade,{FULL}','k:Escape')
    export('qrtd','t-qrtdir'); go(f's:y-qrtdir,{FULL}'); export('baud','t-baudir'); go(f's:y-baudir,{FULL}')
def pair_():
    from make import A,B
    plane(*A); plane(*B); allsel(); key('i')
def delobj():
    base(); newobject('Flag'); edit(0); tool('object'); click(313,372); click(380,465); go('w:.4'); click(313,372); click(380,413); go('w:1',f's:y-delobj,{FULL}','c:647,432','w:1.5',f's:y-delobj2,{FULL}')
def loopy():
    base(); flag(); put(0,0,0,0); go('w:3',f's:y-loop,{FULL}')
def inside(): base(); tool('viewer'); shot('y-eye0'); base(); flag(); tool('viewer'); shot('y-eye1'); view('xy'); shot('y-eye2'); view('iso'); shot('y-eye3')
def itself(): base(); flag(); put(1,0,0,0); go('w:3',f's:y-itself,{FULL}'); view('xy'); go(f's:y-itself2,{FULL}')
def big():
    base(); newobject('Flag'); plane(*Q); shot('y-big0'); view('xy'); shot('y-big1'); nosel(); shot('y-big2'); sel(0); move(100,0,0); shot('y-big3'); rotate(0,0,0); shot('y-big4'); edit(0); put(1,0,0,0); edit(1); view('xy'); shot('y-big5')
def big2():
    base(); newobject('Flag'); extrude(((-100,0),(-50,80),(60,40)),50); view('persp'); shot('y-big6'); plane(*Q); shot('y-big7')
    base(); newobject('Flag'); nosel(); tool('plane'); go('w:.5'); shot('y-big8a')
    for p in ((-100,-50),(-100,50),(80,50),(80,-50)): pt(*p)
    shot('y-big8'); view('xy'); shot('y-big9')
    base(); plane(*Q); newobject('Flag'); plane(*Q); shot('y-big10')
def aim():
    lamp((-150,120,-200),(20,30,40)); nosel(); sel(0); tool('light'); shot('y-lampsel'); click(290,397); shot('y-aim','20,40,680,460'); go('k:Escape')
def spiral(): base(); aim(); base(); sweep(((-100,0),(-50,0)),720,20,shift=10); view('iso'); shot('y-spiral')
def end(n): close(); go('w:2',f's:y-hang-{n},{FULL}')
def hcopy(): base(); plane(*Q); tool('select'); key('c'); key('v'); end('copy')
def hdelete(): base(); plane(*Q); tool('select'); go('k:Delete','w:.5'); end('delete')
def hcut(): base(); plane(*Q); tool('select'); key('x'); end('cut')
def hmerge(): base(); plane(*Q); tool('select'); go('g:797,566,300,150','w:2.5'); save('t-merged'); go(f's:y-merge4,{FULL}'); end('merge')
def hclear(): base(); plane(*Q); tool('select'); key('c'); key('v'); key('z'); end('clear')
def hsaved(): base(); plane(*Q); tool('select'); key('c'); key('v'); save('t-copied'); end('saved')
def inflag(): base(); flag(); shot('y-inflag2'); view('persp'); shot('y-inflag3'); save('t-inflag')
def dirs(): base(); plane(*Q); export('qrtd','t-qd'); view('persp'); shot('y-afterqrtd'); export('baud','t-bd'); view('persp'); shot('y-afterbaud'); save('t-y'); base(); plane(*Q); shot('y-next'); save('t-z')
def rest1():
    base(); pair_(); key('l'); shot('y-splitmesh'); save('t-splitmesh')
    base(); plane(*Q); go('n:250,150','w:.4','m:305,242','w:.4','m:350,242','m:350,314','m:392,314','w:.8',f's:y-fade,{FULL}','k:Escape')
    export('qrtd','t-qrtdir'); go(f's:y-qrtdir,{FULL}'); export('baud','t-baudir'); go(f's:y-baudir,{FULL}'); save('t-x')
def root():
    base(); flag(); shot('y-inflag'); go('n:250,150','w:.4','m:305,222','w:.4','m:350,222','w:.4',f's:y-objmenu,{FULL}','c:350,222','w:1',f's:y-makeroot,{FULL}','k:Return','w:.5'); save('t-makeroot')
if __name__=='__main__':
    for n in sys.argv[1:]: globals()[n]()
