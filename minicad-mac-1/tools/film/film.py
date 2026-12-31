# Inside the box, with MiniCad+ open on an empty Untitled:  film.py rehearse STEP... | film.py record TAKE STEP...
import sys
from mac import *
import mac
REH=sys.argv[1]=='rehearse'
def x_(*a): mac.x(*a)
TOOL=dict(arrow=103,text=121,line=157,rect=175,oval=211,symbol=301,sheet=319)
def tool(n,after=.3): click(14,TOOL[n],after)
def dbltool(n): dbl(14,TOOL[n],1.6)
def mnu(tx,ix,iy,hover=.5,after=.8):
    move(tx,10); time.sleep(.2); down(); move(tx,30,.2); move(ix,iy,.35); time.sleep(hover); up(); time.sleep(after)
def tabbed(*vals):
    for i,v in enumerate(vals):
        if i: key('Tab',.25)
        if v: typ(v,.12)
def make(tool_,h,w,yy=None,centre=False,pause=1.2):
    dbltool(tool_)
    if centre: click(468,229,.3)
    typ(h,.14); key('Tab',.25); typ(w,.14); key('Tab',.25)
    typ('0',.2); key('BackSpace',.3)
    if yy: key('Tab',.3); typ(yy,.14)
    time.sleep(pause); click(465,304,1.2)
def opt(iy,after=1.5):
    move(90,10); time.sleep(.2); x_('keydown','Super_L'); time.sleep(.3); down(); move(90,30,.2); move(110,iy,.35); time.sleep(.4); up()
    time.sleep(.3); x_('keyup','Super_L'); time.sleep(after)
def end(n):
    if REH: shot('r_'+n)
def tour(*pts,hold=.5):
    for p in pts: move(*p); time.sleep(hold)

def c_scale():
    mnu(240,285,237,.6,1.6); click(138,156,1.0); click(479,269,1.5)
def c_rim():
    make('oval',"7'","7'",centre=True)
def c_rim2():
    make('oval',"6'","6'")
def c_clip():
    tool('arrow'); cmd('a',1.0); mnu(128,185,141,.7,1.5)

def deselect(): click(560,430,.6)
def c_hole():
    deselect(); click(335,215,.9); key('BackSpace',1.5)
def c_hub():
    make('oval',"1'4\"","1'4\"")
def c_spoke():
    make('rect',"2'4\"",'6"',"1'10\"",centre=True)
def field(y,x0,x1,v):
    drag((x1,y),(x0,y),.5,.3); typ(v,.14)
def setf(px,py,v):
    click(px,py,.4)
    for i in range(6): key('BackSpace',.06)
    typ(v,.16)
def idle(still=2.5,most=60):
    t0=time.time(); since=None
    time.sleep(2.0)
    while time.time()-t0<most:
        on=grab().crop((42,4,64,15)).convert('L').getextrema()[0]<60   # File in the menu bar is black again
        since=(since or time.time()) if on else None
        if since and time.time()-since>still: break
        time.sleep(.25)
    print('idle after',round(time.time()-t0,1),flush=True)
    if not since: shot('stuck'); raise SystemExit('stuck: a dialog is still up')
def circular(copies,angle,cy=None,go=True):
    opt(141,3.0)
    for i in range(4):
        click(134+i%2,145,1.6); move(160,175,.3); time.sleep(.5)
        if max(grab().getpixel((x_,145))[0]<90 for x_ in range(132,137)): break
        print('radio again',flush=True)
    if copies!='5': setf(197,104,copies)
    setf(325,104,angle)
    if go: time.sleep(1.4); click(488,265,1.0); idle()
CY=None; GO=True
def c_arr():
    tool('arrow'); deselect(); click(335,185,.9); circular('5','60',CY,GO)
    deselect()
def c_float():
    deselect(); make('rect','9"','3"',"3'10 1/2\"")
def c_floats():
    tool('arrow'); deselect(); click(333,111,.9); circular('11','30'); deselect()

def c_wipe():
    tool('arrow'); cmd('a',1.0); key('BackSpace',2.0)

def c_bolt():
    tool('arrow'); deselect(); make('oval','2"','2"')
def c_sym():
    mnu(162,215,269,.8,2.0)

def c_dim():
    tool('arrow'); deselect(); click(335,132,.8); shot('selring'); mnu(128,185,29,.6,1.5); click(335,72,2.0); deselect()

def sub(row,n,after=1.5):
    y=12+16*row
    move(274,10); time.sleep(.2); down(); move(274,30,.2); move(274,y,.35); move(280,y,.1); time.sleep(1.2); move(440,y,.5); time.sleep(.4); move(440,y+16*(n-1),.4); time.sleep(.5); up(); time.sleep(after)
def c_extrude():
    tool('arrow'); cmd('a',1.5); sub(9,1,1.0); idle()
def c_depth():
    cmd('r',3.0); setf(285,173,"2'"); time.sleep(1.5); click(445,213,1.0); idle()

def c_vmenu():
    move(274,10); time.sleep(.2); down(); move(274,30,.2); move(274,124,.35); move(280,124,.1); time.sleep(1.5); move(440,124,.5); time.sleep(.6); shot('vmenu'); move(580,400,.5); up(); time.sleep(1.0)


# the simple wheel
def c_arm():
    deselect(); make('rect',"2'4\"",'6"',"1'10\"",centre=True)
def c_arms():
    tool('arrow'); circular('7','45')
    deselect()
def c_floats8():
    tool('arrow'); circular('11','30'); deselect()


def fill(ix,iy): mnu(350,ix,iy,.8,1.5)
def c_nofill(): fill(346,29)
def c_white(): deselect(); fill(379,29)
def c_extrude2():
    tool('arrow'); cmd('a',1.5); sub(9,1,1.0); idle()
def c_resh():
    cmd('r',3.0); setf(285,173,"2'"); time.sleep(1.5); click(445,213,1.0); idle()
def view3d(row):
    move(274,10); time.sleep(.2); down(); move(274,30,.2); move(274,124,.35); move(280,124,.1); time.sleep(1.2); move(440,124,.5); time.sleep(.4)
    if row>1: move(440,124+16*row,.5); time.sleep(.5)
    up(); time.sleep(2.0)
def c_rot():
    view3d(1); time.sleep(1.0); click(205,109,.9); click(205,109,.9); click(235,153,1.4); click(489,238,3.0); idle()
def c_render():
    sub(9,6,3.0); time.sleep(1.0); click(329,197,4.0); idle()
def c_top():
    view3d(8); idle()


def filemenu(y,after=1.0): mnu(52,75,y,.6,after)
def greyed(): return grab().crop((42,4,64,15)).convert('L').getextrema()[0]>=60
def c_hub2():
    c_white(); c_hub()
def c_savef():
    filemenu(92,3.0); typ('mill wheel',.14); time.sleep(1.0); click(392,268,3.5)
    if greyed(): shot('stuck'); raise SystemExit('stuck: save dialog')
def c_save2():
    filemenu(92,4.0)
def c_quit():
    filemenu(255,4.0)
    if greyed(): time.sleep(1.5); click(236,166,2.0)
    time.sleep(8.0)
def c_launch():
    click(178,191,.9); cmd('o',15.0)
def c_open():
    filemenu(44,3.0); time.sleep(1.0); click(392,249,7.0)

#MAIN
if __name__=='__main__':
    if REH:
        mac.pos[:]=[300,200]
        for n in sys.argv[2:]:
            if n.startswith('='): exec(n[1:],globals()); continue
            globals()['c_'+n](); end(n)
    else:
        mac.pos[:]=[320,240]; put(320,240); time.sleep(1)
        rec=Rec(sys.argv[2])
        try:
            for n in sys.argv[3:]:
                cue(n); globals()['c_'+n](); time.sleep(.5); shot('t_'+n)
        finally: rec.close()
