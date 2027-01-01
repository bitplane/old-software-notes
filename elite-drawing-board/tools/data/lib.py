import sys, os, time, subprocess; from rec import *
r = Rec()
DD = os.path.join(W, 'wineprefix/drive_c/d')
def X(f): return round(583 + 13.2 * f)
def Y(f): return round(143 + 13.2 * f)
def ty(s): subprocess.run(['xdotool','type','--delay','30','--',s]); time.sleep(.25)
def key(k, w=.4): subprocess.run(['xdotool','key',k]); time.sleep(w)
def c(x, y, least=.3, b=1): r.click(x, y, least=least, most=2, b=b)
def title(): return subprocess.check_output(['wmctrl','-l'], text=True)
def shot(n): r.settle(.4); grab().save(f'{W}/shots/{n}.png')
def waitfor(f, n=40):
    for i in range(n):
        if f(): return True
        time.sleep(.5)
    return False
def openf(path, name):
    r.last = None
    key('ctrl+o', 1.2); ty(path); key('Return', 1)
    if not waitfor(lambda: f'[{name}]' in title()): raise SystemExit('not open: ' + name)
    r.settle(1.0, 15)
def base(b='base'):
    openf(f'C:\\d\\{b}.dbp', f'{b}.dbp')
DRAW = dict(line=(165,55), rect=(178,78), rrect=(190,101), ellipse=(165,123), arc=(163,146), pie=(163,170), chord=(170,193), bezier=(180,216),
            polyline=(172,238), polygon=(170,262), text=(165,285), dim=(190,308))
def tool(n): c(123,31); c(*DRAW[n])
def arrow(): c(23,84)
def drag(x0,y0,x1,y1): r.drag(X(x0),Y(y0),X(x1),Y(y1), steps=4, least=.4)
def draw(n, x0,y0,x1,y1): tool(n); drag(x0,y0,x1,y1); arrow()
def pick(x,y): c(X(x),Y(y),least=.5)
def poly(n, pts):
    tool(n)
    for x,y in pts: c(X(x),Y(y))
    key('Escape'); arrow()
STD = dict(Layer=468, Sheet=485, StartX=501, StartY=518, EndX=535, EndY=552, Length=568, Angle=585, Left=501, Top=518, Width=535, Height=552)
APP = dict(FillColor=468, FillStyle=485, LineColor=501, LineStyle=518, LineWidth=535, Shadow=552, ShadowX=568, ShadowY=585, ShadowColor=602)
def std(): c(36,426)
def app(): c(145,428)
def font(): c(197,426)
def field(y, val):
    c(100,y); ty(val); key('Return', .5)
def setstd(**k):
    std()
    for n,v in k.items(): field(STD[n], v)
def setapp(n, v): app(); field(APP[n], v)
FMT = dict(front=(226,222), back=(226,245), fwd=(226,268), bwd=(226,291), group=(220,316), ungroup=(220,338), free=(230,363), rright=(225,387), rleft=(222,410), fliph=(230,433), flipv=(225,456))
def fmt(n): c(169,31); c(*FMT[n], least=.6)
def saveas(name):
    p = f'{DD}/{name}.dbp'
    if os.path.exists(p): os.remove(p)
    c(45,31); c(86,149,least=1); ty(f'C:\\d\\{name}.dbp'); key('Return', 1)
    if not waitfor(lambda: os.path.exists(p) and f'[{name}.dbp]' in title()): raise SystemExit('not saved: ' + name)
def close(): c(1269,31,least=1)
