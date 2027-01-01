import os,sys
# definitions for the batches (appended to stc.py's names)
def base_new():
    """a new drawing from BASE.PTP, chosen with Andere"""
    key('Control_L+n'); time.sleep(1.4); key('Alt_L+d'); time.sleep(1.5); typ('BASE.PTP'); key('Return'); time.sleep(2.2); park(); setstyle(1)
def nx():
    key('Control_L+u'); time.sleep(1); key('Control_L+n'); time.sleep(1.2); key('Return'); time.sleep(1.8); park(); setstyle(1)
def run(*fs):
    for name,f in fs:
        f(); redraw(); saveas(name); park(); time.sleep(.3); shot('w_'+name)
        if not os.path.exists(D+'/c/ST-CAD/'+name+('' if '.' in name else '.DVG')): sys.exit('STOP: not saved '+name)
        print('ok',name,flush=True); nx()
def B(): line(20,20,120,80); end()
def allm(): mark('all'); end(); end()

def L(x1=20,y1=20,x2=120,y2=80): icon(0,1); line(x1,y1,x2,y2); end()
def unsel(): mark('none'); end()
def C(n=None,s=None):
    pens(c=n,s=s)
def penw():
    L(); menu('Optionen',143,1.5); clickat(434,416,1.8); field(507,333,'1.000'); clickat(458,429,1.2); clickat(403,473,1.5); park()
def moved(): L(); allm(); key('Alt_L+v'); time.sleep(.8); pt(0,0); pt(30,20); end(); unsel()
def rot(): L(); allm(); key('Alt_L+w'); time.sleep(.8); pt(20,20); val('w',90); end(); unsel(); shot('q')
def dele(): L(); L(20,40,120,100); icon(1,5,'edit'); at(70,70); end(); park()
def comp(): dele(); key('Control_L+k'); time.sleep(1.5); shot('q2'); key('Return'); time.sleep(1.5); park()
def sel_(): L(); allm()

def style(n):
    """absolute: 0 VONLAYER 1 Vollinie 2 Strich-Punkt 3 kurz 4 lang 5 Strich-2-Punkt 6 Punkt-Punkt"""
    move(494,393); press(); time.sleep(.6); move(494,393+16*n); press(); time.sleep(.5)
def C(n=None,s=None):
    box('draw')
    if n is not None: colour(n)
    if s is not None: style(s)
    key('Scroll_Lock'); time.sleep(.5)

def circ(x=100,y=100,r=40): icon(1,0,sub=0); pt(x,y); val('l',r); end(); end()
def arc(a,b): icon(1,1,sub=0); pt(100,100); val('l',40); val('w',a); val('w',b); end(); end()
def ell(a): icon(1,2); pt(100,100); val('w',a); val('l',60); val('l',30); end(); end()
def poly(*p):
    icon(0,3); [pt(*q) for q in p]; end(); end()
def rect(x1=20,y1=20,x2=80,y2=60): icon(0,4); pt(x1,y1); pt(x2,y2); end(); end()
def rectx(): rect(); key('Alt_L+a'); time.sleep(.8); at(20,40); end(); end(); park()
def sel_(): L(); mark('all'); end()

def dlg(y): menu('Optionen',y,1.2); time.sleep(.3)
def ok_(x,y): clickat(x,y,1.5); park()
def sheet(fmt=None,lage=None,wh=None):
    L(); dlg(79)
    if fmt is not None: clickat(439,317,1); clickat(439,317+16*fmt,.8)
    if lage: clickat(dict(up=415,lay=448)[lage],349,.6)
    if wh: field(413,380,wh[0]); field(413,404,wh[1])
    ok_(526,380)
def sett(*c,fields=()):
    L(); dlg(95)
    for p in c: clickat(*p)
    for x,y,v in fields: field(x,y,v)
    ok_(547,414)
def unit(n=None,clicks=()):
    L(); dlg(110)
    if n is not None: clickat(343,344,1); clickat(343,344+16*n,.8)
    for p in clicks: clickat(*p)
    ok_(478,434)
def helps(clicks=(),fields=()):
    L(); dlg(206)
    for p in clicks: clickat(*p)
    for x,y,v in fields: field(x,y,v)
    ok_(494,424)
def origin(): L(); menu('Extras',79,1.2); pt(50,40); time.sleep(.8); end(); end(); park()

def layers(): key('Shift_L+l'); time.sleep(1.2)
def newlayer(name=None,col=None,sty=None):
    layers(); clickat(689,293,1.2)
    if name: clickat(689,317,1.2); key('Escape'); time.sleep(.2); typ(name); clickat(451,383,1.2)
    if col: clickat(470,309,1); clickat(470,309+16*col,.8)
    if sty: clickat(525,309,1); clickat(525,309+16*sty,.8)
    clickat(689,405,1.5); park()
def lay(**k): newlayer(**k); L()
def two(off=False):
    L(); newlayer(); L(20,40,120,100)
    if off: layers(); clickat(250,293,.8); clickat(689,405,1.5); layers(); clickat(250,309,.8); clickat(710,264,.8); shot('q'); clickat(689,436,1.5); park()

def txt(s='Test ABC 123',h=433,ang=385,wid=402,align=645,mirror=False,slant=0,x=50,y=100,font=None,col=None,more=(),angv=None,hv=None,widv=None,asc=(),btns=()):
    dlgtext(); clear3(); clickat(align,352,.25); clickat(300,250,.25); key('Escape'); time.sleep(.2); typ(s)
    for i,m in enumerate(more): clickat(300,266+16*i,.25); typ(m)
    if asc:
        clickat(556,433,.9)
        for c in asc: clickat(428+8*(c%32),383+16*(c//32),.5)
        clickat(419,349,.8)
    for b in btns: clickat(*b,.6)
    if font is not None: clickat(392,337,.8); clickat(330,337+16*font,.6)
    if col is not None: clickat(645,220,1); clickat(645,220+16*col,.8)
    clickat(191,h,.25); clickat(295,ang,.25); clickat(399,wid,.25)
    if hv: field(220,453,hv)
    if angv is not None: field(320,453,angv)
    if widv: field(430,437,widv)
    field(575,465,slant)
    if mirror: clickat(392,465,.25)
    shot('qt'); ok(); pt(x,y); time.sleep(.5); end(); park()
    if mirror: dlgtext(); clickat(392,465,.25); clickat(667,465,1); park()

def treset(font=None,col=None):
    dlgtext()
    if font is not None: clickat(392,337,.8); clickat(330,337+16*font,.6)
    if col is not None: clickat(645,220,1); clickat(645,220+16*col,.8)
    clickat(667,465,1); park()
def tserif(): txt(font=4)
def tred(): txt(col=3)
ACC=(0x8e,0x99,0x9a,0x84,0x94,0x81,0x9e,0x82,0xa4)
TLONGS='THE QUICK BROWN FOX JUMPS OVER THE LAZY DOG 0123456789 ABCDEFGHIJKLM'

def dim(dec=0,boxes=(),text=None,col=None,ends=None,fig=None,tool=(0,0),p=((20,20),(120,20),(70,50)),pre=None,back=True):
    if pre: pre()
    if ends or fig:
        box('dim')
        if ends: clickat(512,281+16*ends,.5); clickat(544,281+16*ends,.5)
        if fig: clickat(528,345+16*fig,.5)
        key('Scroll_Lock'); time.sleep(.6)
    icon(tool[0],tool[1],'dim'); [pt(*q) for q in p]; time.sleep(2.2)
    clickat(271,369+16*dec,.4)
    for b in boxes: clickat(360,369+16*b,.4)
    if text: clickat(255,325,.5); clickat(450,305,.4); key('Escape'); time.sleep(.2); typ(text)
    if col: clickat(585,265,1); clickat(585,265+16*col,.8)
    shot('qd'); clickat(615,385,1.5); end(); end(); park()
    if (ends or fig) and back:
        box('dim'); clickat(512,281,.5); clickat(544,281,.5); clickat(528,345,.5); key('Scroll_Lock'); time.sleep(.6)

def rad():
    circ(); icon(1,0,'dim',sub=0); at(140,100); time.sleep(2.5); clickat(255,325,.6); shot("qr"); clickat(615,385,1.5); end(); end(); park()

def fill(out=True,br=3,col=0,p=((20,20),(80,60)),four=False):
    box('extra'); time.sleep(.5); clickat(512,301,1); clickat(512,301+16*col,.8)
    clickat(475+24*(br%4),329+23*(br//4),.4); clickat(352 if out else 384,349,.4)
    move(384 if four else 352,309); press(); time.sleep(.8); park()
    for q in p: pt(*q)
    time.sleep(.5); end(); end(); park()
def hat(d=5,a=45,cross=False,hole=False):
    rect()
    if hole: circ(50,40,12)
    mark('all'); end(); end(); key('Alt_L+k'); time.sleep(1.2); key('Alt_L+f'); time.sleep(1.5)
    field(410,313,d); field(410,329,a)
    if cross: clickat(336,354)
    shot('qh'); key('Return'); time.sleep(2.5); park(); unsel()

def sym(x=50,y=50,s=1,t=0,row=1): symbol(row,x,y,scale=s,turn=t); park()
def sym2(): sym(); sym(150,100)
def mirr():
    sym(); L(150,20,150,150); mark('window',(5,5),(130,120)); end(); end(); key('Alt_L+s'); time.sleep(1.2); at(150,120); time.sleep(1.8); shot('qm')
