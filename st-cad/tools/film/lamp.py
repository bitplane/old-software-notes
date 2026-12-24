"""lamp.py - the lantern, step by step. Real sizes in mm, sheet 594 x 420 at 1:2, snap 5 mm. Front view on x=190, view from above on 440,235"""
from stc import *
import h
def poly(*p):
    icon(0,3); [at(*q) for q in p]; end(); end()
def rect(a,b): icon(0,4); at(*a); at(*b); end(); end()
def quad(*p): icon(0,1,'extra'); [at(*q) for q in p]; end(); end()
def shade(col=None,sq=None,outline=None):
    """colour (0 = VONLAYER, 1 white, 3 red, 7 yellow ...) and strength (0 weakest .. 7) of filled areas; closes the box"""
    box('extra')
    if col is not None: dmove(512,301); press(); time.sleep(.6); dmove(512,301+16*col); press(); time.sleep(.5)
    if sq is not None: dmove(475+24*(sq%4),328+24*(sq//4)); press(); time.sleep(.4)
    if outline is not None: dmove(351 if outline else 384,349); press(); time.sleep(.4)
    key('Scroll_Lock'); time.sleep(.5)
def frect(a,b): icon(0,0,'extra'); at(*a); at(*b); end(); end()
def roundc(r,a,b): icon(0,2,'edit',sub=0); val('l',r); at(*a); at(*b); end(); end()
def circle(c,r): icon(1,0,sub=0); at(*c); val('l',r); end(); end()
def window(a,b): mark('window',a,b); end(); end()
def unmark(): mark('none'); end()
def arc3(a,b,m): icon(1,1,sub=3); at(*a); at(*b); at(*m); end(); end()
S={}
ORDER='a2 a3 b1 b2 b3 c1 c2 c3 c4 c5 c6 c7 c8 c9 d1 d2 d3 e1 e2 e3 e4 f1 f2 g1 g2 g3 g4 h1 h2 i1 i2 i3 i4 i5 j1 j2 j3 j4'.split()
def step(f): S[f.__name__]=f; return f
@step
def a2(): time.sleep(1.5)
@step
def a3(): menu('Optionen',27,2); shot('lim'); key('Scroll_Lock'); time.sleep(.8)
@step
def b1(): menu('Datei',27,1.4); key('Return'); time.sleep(1.8)
@step
def b2(): menu('Optionen',91); clickat(328,293); clickat(504,301); clickat(475,445); key('Escape'); typ('2'); time.sleep(.5); clickat(552,414,1.2)
@step
def b3(): menu('Optionen',203); clickat(264,309); field(388,329,'5'); field(388,345,'5'); time.sleep(.5); clickat(495,426,1.2)
@step
def c1(): icon(2,2,sub=1); val('x',190); end(); end()
@step
def c2(): poly((190,40),(270,40),(270,100),(190,100))
@step
def c3(): roundc(35,(270,80),(230,100))
@step
def c4(): roundc(10,(230,40),(270,50))
@step
def c5(): poly((265,70),(265,295),(215,295)); poly((250,70),(250,280),(215,280)); roundc(35,(265,200),(230,295)); roundc(20,(250,200),(225,280))
@step
def c6(): icon(0,1,'edit'); at(265,200); at(259,91); at(250,200); at(259,91); end(); end()
@step
def c7(): poly((190,130),(225,130),(225,120),(190,120)); poly((210,120),(210,100))
@step
def c8(): arc3((225,130),(215,255),(240,180))
@step
def c9(): poly((190,255),(225,255),(225,265),(190,265)); poly((215,265),(215,315)); poly((190,315),(225,315),(225,325),(190,325))
@step
def d1(): window((180,30),(285,335))
@step
def d2(): key('Alt_L+s'); time.sleep(1); at(190,360); time.sleep(1); key('Return'); time.sleep(1.2); end()
@step
def d3(): unmark(); icon(1,5,'edit'); at(190,370); end(); end()
@step
def e1(): shade(7,1,False); quad((155,135),(225,135),(235,180),(145,180)); quad((145,180),(235,180),(220,250),(160,250))
@step
def e2(): shade(None,3); quad((165,135),(215,135),(220,170),(160,170)); quad((160,170),(220,170),(205,230),(175,230))
@step
def e3(): shade(3,7); quad((180,145),(200,145),(205,165),(175,165)); quad((175,165),(205,165),(190,205),(190,205)); shade(7,7); quad((190,150),(195,165),(190,185),(185,165))
@step
def e4(): shade(0,7); quad((180,130),(200,130),(195,145),(185,145)); key('Control_L+a'); time.sleep(.8); at(120,90); at(260,210); time.sleep(1.5); shot('zoom'); menu('Extras',219); time.sleep(1.2)
@step
def f1(): circle((170,300),3); window((160,295),(180,305)); key('Alt_L+x'); time.sleep(1); field(500,317,'4'); field(440,365,'10'); field(440,381,'0'); time.sleep(.4); key('Return'); time.sleep(1.2); end(); unmark()
@step
def f2(): arc3((215,325),(165,325),(190,345)); arc3((265,260),(115,260),(190,390)); frect((165,385),(215,395)); poly((210,110),(235,110)); circle((240,110),5)
M=(440,235)
@step
def g1():
    icon(1,0,sub=4); at(*M)
    for r in (80,35,25): val('l',r)
    end(); end()
@step
def g2(): circle((440,265),3); window((430,255),(450,275)); key('Alt_L+r'); time.sleep(.9); at(*M); time.sleep(.8); typ('0'); key('Return'); time.sleep(.8); typ('12'); key('Return'); time.sleep(1.2); end(); unmark()
@step
def g3(): poly((475,240),(515,240),(515,230),(475,230)); window((470,225),(520,245)); key('Alt_L+r'); time.sleep(.9); at(*M); time.sleep(.8); typ('180'); key('Return'); time.sleep(.8); typ('1'); key('Return'); time.sleep(1.2); end(); unmark()
@step
def g4(): poly((350,235),(530,235)); frect((415,230),(465,240))
@step
def h1(): key('Alt_L+a'); time.sleep(.8); at(110,60); time.sleep(.5); end(); window((100,35),(280,105)); key('Alt_L+k'); time.sleep(1.4)
@step
def h2(): key('Alt_L+f'); time.sleep(1.4); field(410,313,'5'); time.sleep(.4); key('Return'); time.sleep(2.2); unmark()
@step
def i1():
    menu('Optionen',155); clickat(691,293,.8); clickat(691,317,.9); [key('BackSpace') for i in range(9)]; typ('SIZES'); key('Return'); time.sleep(.8)
    clickat(469,309,.8); clickat(480,309+80,.6); shot('lay'); clickat(691,404,1.3); park()
def dia(r,y):
    """measures across a circle of the view from above; r is where to click it"""
    icon(1,2,'dim'); at(M[0]+r*.7071,M[1]+r*.7071); time.sleep(.8); typ('0'); key('Return'); time.sleep(.8); at(440,y); time.sleep(.9); key('Return'); time.sleep(1); end(); end()
@step
def i2(): circle(M,30); dia(30,330)
@step
def i3(): dia(38,350); dia(22,135)
@step
def i4(): icon(0,1,'dim'); at(190,345); at(225,315); at(300,330); time.sleep(.8); key('Return'); time.sleep(1); end(); end()
@step
def i5():
    dlgtext(); clickat(300,250); typ('LANTERN CAP'); clickat(300,266); typ('12 HOLES, 6 MM'); clickat(191,453); clickat(392,337,.8); clickat(392,337+64,.7); shot('txt'); ok(); at(350,95); time.sleep(.8); end(); end()
@step
def j1(): menu('Datei',219,3); shot('info'); key('Scroll_Lock'); time.sleep(.8)
@step
def j2(): menu('Datei',171,1.4); typ('LANTERN'); time.sleep(.5); key('Return'); time.sleep(1.5)
def onoff(x):
    menu('Optionen',155); dmove(250,309); press(); time.sleep(.5); clickat(x,260,1.4)
    if x>700: shot('alert'); key('Return'); time.sleep(.8)
    clickat(691,437,1.4); park()
@step
def j3(): onoff(709); time.sleep(1.5); shot('off'); onoff(669); time.sleep(.8)
@step
def j4(): time.sleep(1)
