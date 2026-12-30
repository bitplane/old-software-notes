# Inside the box, with MacDraft open on an empty untitled-1:  film.py rehearse | film.py record NAME
import sys
from mac import *
import mac
REH=sys.argv[1]=='rehearse'
TOOL=dict(arrow=68,a=87,plus=105,line=122,rect=139,circle=175,poly=229)
def tool(n): click(18,TOOL[n],.25)
def fill(px,py): menu(257,px,py,.5)
LINES=240
WHITE,BOARDS,BLACK=(255,47),(315,137),(255,152)
def end(n):
    if REH: shot('r_'+n)
def tour(*pts,hold=.5):
    for p in pts: move(*p); time.sleep(hold)

def c_scale():
    menu(412,430,75,.6,1.5); click(381,143,.9); click(65,225,1.5); tour((200,250),(430,250))
def c_showsize():
    menu(295,330,159,.7,.6)
def c_box():
    tool('rect'); drag((144,244),(504,316),2.6,.8); tour((150,330),(500,330),(515,250))
def c_boards():
    menu(257,*BOARDS,hover=.9); time.sleep(1.2); dbl(590,430,.6)
def c_wheels():
    fill(*WHITE); tool('circle'); drag((153,325),(279,325),1.8,.8); drag((378,316),(486,316),1.8,.8); tour((216,388),(432,370))
def c_align():
    tool('arrow'); click(216,262,.6); shift(432,262); menu(350,390,267,.6,1.2)
    click(311,153,.7); click(120,185,1.5); tour((216,388),(432,388)); dbl(590,430,.6)
def c_spokes():
    tool('plus'); drag((153,325),(279,325),.7,.2); drag((216,262),(216,388),.7,.2)
    tool('line'); drag((171,280),(261,370),.7,.2); drag((171,370),(261,280),.7,.2)
    tool('plus'); drag((378,334),(486,334),.7,.2); drag((432,280),(432,388),.7,.2)
    tool('line'); drag((396,298),(468,370),.7,.2); drag((396,370),(468,298),.7,.2)
    tool('arrow'); dbl(590,430,.3); fill(*BLACK); tool('circle'); drag((198,325),(234,325),.6,.3); drag((414,334),(450,334),.6,.3)
    tool('arrow'); dbl(590,430,.6)
P=[(162,310),(135,130),(126,84),(190,76),(324,114),(458,76),(522,84),(513,130),(486,310)]
def c_canvas():
    fill(*WHITE); tool('poly'); drag(P[0],P[1],1.2,.3)
    for p in P[2:]: click(*p,after=.45,dur=.55)
    dbl(*P[0],.8)
def c_smooth():
    menu(94,120,187,.7,1.5); click(210,141,.9); click(76,171,2.5); tour((158,80),(324,100),(490,80))
def c_back():
    cmd('b',1.8); tour((200,270),(440,270)); tool('arrow'); dbl(590,430,.5)
def c_bows():
    tool('plus'); drag((180,244),(180,118),1.2,.8); cmd('d',1.3); tool('arrow')
    drag((184,190),(252,184),1.4,1.2)
    for i in range(3): cmd('d',1.3)
    tour((180,118),(468,118)); dbl(590,430,.5)
def c_tongue():
    menu(221,LINES,167,.7,.5); tool('line'); drag((504,298),(594,370),1.0,.4); tool('plus'); drag((108,388),(594,388),1.6,.4)
    tool('arrow'); dbl(590,440,.3); menu(221,LINES,107,.4,.3)
def c_xx():
    menu(221,LINES,301,1.6,.8)
def c_dimbox():
    tool('plus'); drag((144,424),(504,424),2.0,.8); tour((144,400),(504,400))
def c_dimtop():
    drag((126,55),(522,55),2.0,.8)
def c_dimbow():
    drag((180,145),(252,145),1.2,.8)
def c_dimhigh():
    drag((90,388),(90,82),2.4,1.0)
    tool('arrow'); dbl(590,440,.3); menu(221,LINES,241,.5,.3)
def c_title():
    menu(180,195,100,.6,.4); tool('a'); click(190,446,.6); typ("FOUNDERS' DAY WAGON",.12); time.sleep(.6); tool('arrow'); menu(136,150,47,.7,1.0); dbl(590,440,.8)
def c_look():
    tour((324,150),(216,325),(432,334),(324,424),(90,230),hold=.7)
def c_save():
    cmd('s',2.5); typ('parade wagon',.14); time.sleep(.6); key('Return',4)
def c_quit():
    menu(57,80,219,.8,4); tour((70,93),(200,93))
def c_restart():
    click(38,93,.6); cmd('o',9); tour((324,250),(200,200))
def c_open():
    menu(57,80,43,.7,6); shot('opendlg'); click(380,242,9)

def c_tidy():
    drag((619,459),(628,475),.9,2)
def c_tour1():
    tour((324,62),(218,145),(90,240),(324,424),(216,325),(432,334),(590,455),hold=1.0)
def c_tour2():
    tour((324,95),(160,200),(324,118),(468,200),(300,280),(216,325),(432,334),(560,345),(90,238),(324,62),(218,145),(324,424),(300,452),(470,370),(590,440),hold=1.1)
CUES=[n[2:] for n in list(globals()) if n.startswith('c_')]
if __name__=='__main__':
    if REH:
        mac.pos[:]=[300,200]
        for n in sys.argv[2:]: globals()['c_'+n](); end(n)
    else:
        mac.pos[:]=[320,240]; put(320,240); time.sleep(1)
        rec=Rec(sys.argv[2])
        try:
            for n in sys.argv[3:]:
                cue(n); globals()['c_'+n](); time.sleep(.5); shot('t_'+n)
        finally: rec.close()
