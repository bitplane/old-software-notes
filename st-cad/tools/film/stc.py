"""stc.py - names for the parts of ST-CAD 1.63 on an 896x672 screen, with dialogs set to always centred. Uses h.py."""
import sys,time
from h import *
MENU=dict(Datei=107,Bearbeiten=183,Fenster=267,Extras=335,Optionen=407,Hilfe=476)
COL=[352,384,416,448,480,512,544]; ROW=[289,321,353,385]
BOX={'draw':('Return',),'edit':('Shift_L+Return',),'dim':('Alt_L+Return',),'extra':('Control_L+Return',)}
DX,DY=32,-64   # the windows of the program are centred; this film uses a screen of 960x544
def dmove(x,y): move(x+DX,y+DY)
PARK=(880,440)          # an empty part of the sheet, where the pointer waits
def menu(name,y,wait=1.0): move(MENU[name],60); move(MENU[name],10); press(); time.sleep(.45); move(MENU[name]+20,y); press(); time.sleep(wait)
def box(which): key(BOX[which][0]); time.sleep(.9)
def icon(r,c,which='draw',sub=None):
    """opens a toolbox and picks the icon in row r, column c (0 = first); sub is the number of an entry in its popup"""
    box(which); x,y=COL[c],ROW[r]; move(x,y); press(); time.sleep(.6)
def val(k,v,after=.65):
    """one letter for the value (x, y, l, w, f, b, h), then the number"""
    key(k); time.sleep(.45); typ(str(v)); key('Return'); time.sleep(after)
def pt(x,y): val('x',x); val('y',y)
def pol(l,w): val('l',l); val('w',w)
def end(): press(3); time.sleep(.4)
def park(): move(*PARK); time.sleep(.1)
def saveas(name):
    key('Control_L+m'); time.sleep(1.2); typ(name); key('Return'); time.sleep(1.5)
def new():
    key('Control_L+n'); time.sleep(1.2); key('Return'); time.sleep(1.8)
def redraw(): key('space'); time.sleep(.8)
def undo(): key('Scroll_Lock'); time.sleep(.6)
def icon(r,c,which='draw',sub=None):
    """opens a toolbox and picks the icon in row r, column c (0 = first); sub is the number of an entry in its popup, 0 = the first"""
    y=ROW[r]+(20 if which=='extra' else 0); box(which); dmove(COL[c],y); press(); time.sleep(.7)
    if sub is not None:
        if sub: dmove(COL[c],y+32*sub)
        press(); time.sleep(.6)
    park()
def colour(n):
    """0 = VONLAYER, 1 white, 2 black, 3 red ... in the drawing toolbox when no line group is set; leaves the toolbox open"""
    dmove(376,393); press(); time.sleep(.6); dmove(376,393+16*n); press(); time.sleep(.5)
def style(n):
    dmove(494,393); press(); time.sleep(.6); dmove(494,393+16*n); press(); time.sleep(.5)
def pens(c=None,s=None):
    box('draw')
    if c is not None: colour(c)
    if s is not None: style(s)
    key('Scroll_Lock'); time.sleep(.5)
def fresh():
    """closes the drawing (it must be saved) and starts a new one from the template used last"""
    key('Control_L+u'); time.sleep(1); key('Control_L+n'); time.sleep(1.2); key('Return'); time.sleep(1.8); park()
import os
_n=[0]
def note(reset=False):
    """adds the status line of the moment to shots/notes/"""
    if reset:
        _n[0]=0; [os.remove(D+'/shots/notes/'+f) for f in os.listdir(D+'/shots/notes')] if os.path.isdir(D+'/shots/notes') else os.makedirs(D+'/shots/notes')
    subprocess.run(['import','-display',DISP,'-window','root','-crop','875x17+0+62','+repage',f'{D}/shots/notes/{_n[0]:03}.png']); _n[0]+=1
def notes(name): subprocess.run(f'cd {D}/shots; montage notes/*.png -tile 1x -geometry +0+1 {name}.png',shell=True)
def num(v): time.sleep(.8); typ(str(v)); key('Return'); time.sleep(.6)
def at(x,y,b=1):
    """clicks at a place given in millimetres on the A4 sheet, whole sheet in view"""
    move(40+2.676*x,644-2.676*y); press(b); time.sleep(.6)
def saveover(name):
    saveas(name); key('Return'); time.sleep(1.5); park()
def hand(*p):
    """draws with the left button held through the places given in screen pixels"""
    move(*p[0]); btn(1,1); time.sleep(.3)
    for q in p[1:]: move(*q,t=.7)
    btn(1,0); time.sleep(.5)
def ls(*names):
    for n in names: subprocess.run(['python3','-I',D+'/tools/dvg.py',f'{D}/c/ST-CAD/{n}'])
def head(name):
    """the settings part of a file as plain hex, for comparing"""
    b=open(f'{D}/c/ST-CAD/{name}','rb').read(); i=9+6
    n=int.from_bytes(b[9+6+36+4+4+4:][:0] or b'\0'); return b
def line(x1,y1,x2,y2): pt(x1,y1); pt(x2,y2)
def layer(row):
    """makes the layer in the given row (0 = first) the current one"""
    menu("Optionen",155); dmove(250,293+16*row); press(); time.sleep(.4); key('Return'); time.sleep(1.2); park()
def style(n):
    """0 = VONLAYER, 1 Vollinie ... the list opens with the present entry over the button, so the present one is kept in style.txt"""
    f=D+'/style.txt'; cur=int(open(f).read()) if os.path.exists(f) else 1
    if n==cur: return
    dmove(494,393); press(); time.sleep(.6); dmove(494,393+16*(n-cur)); press(); time.sleep(.5); open(f,'w').write(str(n))
def setstyle(n): open(D+'/style.txt','w').write(str(n))
def fresh():
    key('Control_L+u'); time.sleep(1); key('Control_L+n'); time.sleep(1.2); key('Return'); time.sleep(1.8); park()

TX=dict(h=dict(zip((2.5,3.5,5,7,'free'),(385,402,418,433,453))),w={0:385,90:402,180:418,270:433,'free':453},b=dict(schmal=385,normal=402,breit=418,free=437))
def dlgtext(): box('draw'); dmove(352,353); press(); time.sleep(1.9)
def clickat(x,y,t=.35): dmove(x,y); press(); time.sleep(t)
def entertext(s):
    """empties the first line of the text box and types the text"""
    clickat(300,250); key('Escape'); time.sleep(.2)
    typ(s)
def ok(): clickat(667,441,1.2)
def text(s,x,y): dlgtext(); entertext(s); ok(); pt(x,y); time.sleep(.3)
def T(s,x,y,h=None,w=None,b=None,al=None,mirror=None,slant=None):
    dlgtext(); entertext(s)
    if h: clickat(191,TX['h'][h])
    if w is not None: clickat(296,TX['w'][w])
    if b: clickat(400,TX['b'][b])
    if al: clickat(dict(L=645,Z=665,R=690)[al],352)
    if mirror: clickat(392,465)
    ok(); pt(x,y); time.sleep(.3)
def field(x,y,v): clickat(x,y); key('Escape'); time.sleep(.15); typ(str(v)); time.sleep(.2)
def font(n):
    """n: how many entries below the present one"""
    clickat(392,337,.8); clickat(330,337+16*n,.6)
def X(s,f,*p):
    """text s; f presses what else is wanted in the box; then the points"""
    dlgtext(); clickat(645,352); entertext(s); f(); ok(); [pt(*q) for q in p]; time.sleep(.8)
def drop():
    """closes the drawing without saving and starts a new one"""
    key('Control_L+u'); time.sleep(1.2); key('Alt_L+v'); time.sleep(1.5); key('Control_L+n'); time.sleep(1.2); key('Return'); time.sleep(1.8); park()
MARK={'all':-70,'layer':-54,'window':-38,'object':-22,'last':-6,'none':26,'-layer':42,'-window':58,'-object':74}
def mark(what,*p):
    """Markieren: opens the popup with Alt-M over the pointer and picks an entry; p = the corners of a window in mm"""
    move(555,420); key('Alt_L+m'); time.sleep(.9); move(555,420+MARK[what]); press(); time.sleep(.6)
    for q in p: at(*q)
def param(x=None,y=None):
    key('Shift_L+o'); time.sleep(1)
    if x is not None: at(x,y); time.sleep(1)
def clear3():
    """empties the first three lines of the text box"""
    for y in(250,266,282): clickat(300,y); key('Escape'); time.sleep(.15)
def closeit():
    """closes the drawing without saving"""
    key('Control_L+u'); time.sleep(1.2); key('Tab') if 0 else None
def openf(name):
    key('Control_L+o'); time.sleep(1.4); typ(name); key('Return'); time.sleep(2)
def hatch(p,dist=None,angle=None,cross=False,shotname=None):
    """hatches everything inside a window p=((x,y),(x,y))"""
    mark('window',*p); end(); end(); key('Alt_L+k'); time.sleep(1.2); key('Alt_L+f'); time.sleep(1.5)
    if dist: field(410,313,dist)
    if angle is not None: field(410,329,angle)
    if cross: clickat(336,354)
    if shotname: shot(shotname)
    key('Return'); time.sleep(2.5); park()
def symbol(row,x,y,scale=None,turn=None,name=None):
    """puts in the symbol in the given row of the list"""
    key('Alt_L+b'); time.sleep(2); clickat(300,306+16*row,.8)
    if scale is not None: field(390,410,scale)
    if turn is not None: field(390,434,turn)
    if name: shot(name)
    clickat(511,457,1.2); pt(x,y); time.sleep(.8); end(); end()
def sel(a,b): mark('none'); end(); mark('window',a,b); end(); end()
def mine():
    """a new drawing from our own template, chosen with Andere"""
    key('Control_L+n'); time.sleep(1.4); key('Alt_L+d'); time.sleep(1.5); typ('MEIN.PTP'); key('Return'); time.sleep(2.2); park()
def snap(k,x,y):
    """catches a point near x,y (mm) with one of the letter keys, no click"""
    move(40+2.676*x,644-2.676*y); time.sleep(.2); key(k); time.sleep(.7)
# --- for the lantern: A4 on its side at 1:2, whole sheet in view
def P(x,y): return X0+K*x,Y0-K*y
X0,Y0,K=159,517,1.0337
def at(x,y,b=1): move(*P(x,y)); press(b); time.sleep(.45)
def snap(k,x,y): move(*P(x,y)); time.sleep(.2); key(k); time.sleep(.6)
