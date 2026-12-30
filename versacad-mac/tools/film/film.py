# Inside the box, VersaCAD open on a new drawing: film.py NAME step...   records the steps into take/NAME
import sys
from lib import *
import mac
Y0=300                                   # the middle of the shoe, mm
def m(X,Y): return (54+(X+80)*.448, 439-.448*(Y+100))
def tour(*p,hold=.6):
    for q in p: move(*q); time.sleep(hold)
def pts(*l,per=.1,after=.7):
    for a,b in l: pt(a,b,per,after)
def c_view():
    basis(); time.sleep(.8); typ('-80',.14); key('Tab',.5); typ('1190',.14); key('Tab',.5); typ('-100',.14); time.sleep(1); shot('v0'); key('Return',2.5)
def c_colour():
    cmd('p',1.8); dbl(160,86,.5); cmd('a'); typ('101',.18); dbl(284,70,.5); cmd('a'); typ('3',.18); key('Tab',1); click(108,33,1)
def c_line():
    dbl(*LINE,1.8); click(258,109,.9); click(280,141,1.2)
def c_abs():
    cmd('i',1.8); pts((0,Y0),(0,Y0+40),per=.16,after=1)
def c_polar():
    mode(POL); time.sleep(.6); pt(3,220,.2,1.5)
def c_rel():
    mode(ABS); pts((480,Y0+150),per=.12); mode(REL); pts((360,0),per=.14,after=1.2)
def c_toe():
    mode(ABS); pts((1000,Y0+60)); mode(REL); pts((0,-60)); mode(ABS); click(*ARROW,after=.6); click(198,33,.5); click(198,33,.8)
    tour(m(30,Y0+90),m(500,Y0+190),m(960,Y0+120))
def c_fillet():
    menu(275,330,107,.6,1.2); dbl(*FIL,1.8); typ('250',.2); time.sleep(.8); click(218,203,1.2)
def c_fillet2():
    for a,b in (((110,46),(350,101)),((350,101),(600,150)),((700,150),(930,100))):
        click(*m(a[0],Y0+a[1]),after=.7); click(*m(b[0],Y0+b[1]),after=1.6)
def c_toe2():
    dbl(*FIL,1.5); typ('80',.2); time.sleep(.5); click(218,203,1); click(*m(962,Y0+81),after=.8); click(*m(1000,Y0+20),after=1.5)
def c_chamfer():
    dbl(*CHA,1.8); key('Tab',.5); typ('25',.2); time.sleep(.8); click(262,153,1.2); click(*m(0,Y0+18),after=.9); click(*m(80,Y0+44),after=1.8)
    click(*ARROW,after=.8); key('k',1)
def c_bars():
    linemode(False); cmd('i',1.2)
    for x in (500,530,760,790): pts((x,Y0),(x,Y0+150),per=.07,after=.45)
    click(*ARROW,after=.6); click(198,33,.4); click(198,33,.8)
def c_mirror1():
    dbl(*MIRR,1.8); click(252,84,1.2); click(272,117,1.2); click(*ARROW,after=.8); cmd("a",2); click(*MIRR,after=1.2)
def c_mirror2():
    move(330,215,.8); time.sleep(.5); move(330,240,1); time.sleep(.6); move(330,261,1.2); time.sleep(.4); move(330,260); time.sleep(1.2); shot('m0'); click(330,260,2.5)
    click(*ARROW,after=1); click(38,39,.8); key('k',1.5)
def c_lacing():
    attr('95','1'); click(*RECT,after=.6); cmd('i',1.2); pts((550,Y0-130),(740,Y0+130),per=.13,after=1); click(*ARROW,after=.6); click(198,33,.4); click(198,33,.8)
def c_hatch1():
    menu(275,330,219,.6,1.5); click(287,71,1.5); click(*m(665,Y0-130),after=1.2); click(287,55,1.2); click(287,87,1.5); click(287,87,1.5); click(351,55,1.8)
    typ('40',.25); time.sleep(1); key('Return',3)
def c_hatch2():
    click(351,55,1.8); typ('40',.2); key('Tab',.3); key('Tab',.5); typ('135',.2); time.sleep(.8); key('Return',3)
    click(257,33,.5); click(257,33,1); tour(m(560,Y0+60),m(730,Y0-60))
def c_dim():
    attr('210'); key('d',1.8); dbl(17,469,2); shot("dd"); move(390,223); down(); time.sleep(.7); move(372,159,.5); time.sleep(.6); up(); time.sleep(.8)
    click(338,313,1.5); typ('30',.25); key('Tab',.4); typ('30',.25); time.sleep(.6); key('Return',1.2); click(170,313,1.5)
def c_dim2():
    cmd('i',1.5); pts((0,Y0),(1000,Y0),(500,Y0-210),(450,Y0-200),per=.11,after=1); time.sleep(1)
def c_dim3():
    pts((720,Y0+150),(720,Y0-150),(1060,Y0),(1080,Y0-15),per=.09,after=.8); time.sleep(.8); click(*ARROW,after=.6); click(198,33,.4); click(198,33,.6); shot('d3')
def c_title():
    attr('255'); dbl(38,159,2); typ('40',.25); key('Tab',.5); typ('40',.25); time.sleep(.8); key('Return',2.5)
def c_title2():
    typ('SCHNEESCHUH',.16); time.sleep(.6); key('Return',1.5); cmd('i',1.5); pt(280,520,.18,2)
def c_save():
    cmd('s',2.5); typ('snowshoe',.18); time.sleep(.8); key('Return',5)
def c_quit():
    cmd('q',6); tour((230,90),(300,170))
def c_restart():
    typ('versacadii',.1); time.sleep(.6); cmd('o',20)
def c_open():
    cmd('o',3); typ('snowshoe',.16); time.sleep(.8); key('Return',10); shot('opened')
def c_end():
    click(*m(9,Y0+32),after=1.0); key("k",2.5); tour((97,300),(330,330),(540,268),(330,190),(600,430),hold=1.0)
if __name__=='__main__':
    mac.pos[:]=[320,240]; put(320,240); time.sleep(.6)
    rec=Rec(sys.argv[1])
    try:
        for n in sys.argv[2:]:
            cue(n); globals()['c_'+n](); time.sleep(.5); shot('t_'+n)
    finally: rec.close()
