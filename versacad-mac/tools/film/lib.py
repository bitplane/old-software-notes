from mac import *
ABS,REL,POL=(206,55),(286,55),(366,55)
ARROW,LINE,RECT=(14,39),(14,63),(14,87)
def pt(a,b,per=.09,after=.7): typ(str(a),per); key('Tab',.2); typ(str(b),per); key('Return',after)
def mode(m): click(*m,after=.5)
def outline():
    pt(0,0); pt(0,40)
    mode(POL); pt(3,220)
    mode(ABS); pt(480,150)
    mode(REL); pt(360,0)
    mode(ABS); pt(1000,60)
    mode(REL); pt(0,-60)
    mode(ABS)
def bars():
    for x in (500,530,760,790): pt(x,0); pt(x,150)
def clear(): click(*ARROW,after=.5); cmd('a',.8); key('BackSpace',1)
def basis():
    x('keydown','Super_L'); x('keydown','Shift_L'); time.sleep(.2); key('1'); x('keyup','Shift_L'); x('keyup','Super_L'); time.sleep(2)
MIRR=(14,231)
FIL,CHA=(83,465),(107,465)
def attr(col,w=None):
    cmd("p",2); key("Tab",.4); key("Tab",.6); typ(col,.18)
    if w: key("Tab",.3); key("Tab",.4); typ(w,.18)
    key("Tab",.8); click(108,33,1)
def linemode(cont):
    dbl(*LINE,2); click(258,109 if cont else 91,.5); click(280,141,1.2)
def basisset():
    basis(); typ('-80'); key('Tab'); typ('1190'); key('Tab'); typ('-400'); time.sleep(.5); shot('basis'); key('Return',3)
def eing(): cmd('i',1.5)
