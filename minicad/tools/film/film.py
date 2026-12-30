"""The film's script, on a freshly started MiniCAD (up.sh). python3 film.py [step ...]: the steps in order, or those named.
With REC=folder it records; without, it rehearses fast and saves a picture at each point marked look()."""
import sys, time, subprocess
from drv import *
import drv
def look(n):
    """a still of this step, for the check sheet (no film time)"""
    time.sleep(.5); shot(n)
def around(x,y,rx=14,ry=14,dur=.45):
    for dx,dy in ((-rx,0),(0,-ry),(rx,0),(0,ry),(-rx,0)): mv(x+dx,y+dy,dur=dur)
def menu(x,item_x,item_y,settle=2):
    c(x,31,settle=1.0,after=.5); c(item_x,item_y,settle=settle)
def submenu(item_y,x,y,settle=2.5):
    """open View, rest on the item, go sideways into the submenu and only then down"""
    c(310,31,settle=1.0,after=.4); mv(349,item_y+19,dur=.4); mv(350,item_y,dur=.3); time.sleep(1.2); wait(.5)
    mv(520,item_y+4,dur=.5); time.sleep(.5); c(x,y,settle=settle)
FULL=(0,0,1024)
def open_():
    say('open'); at(.5); mv(640,330); mv(560,300); say('name'); at(.6); mv(600,250)
def scale():
    say('scale'); zoom(0,0,1024); mv(230,100); menu(191,211,51); look('a_scale'); zoom(112,70,800); at(.7); c(279,246); c(717,188,settle=2); zoom(*FULL)
def grid():
    say('grid'); key('ctrl+8',settle=1.5); look('a_grid'); zoom(112,70,800); at(.3); dc(408,182); typ("1'"); at(.55); dc(598,182); typ("1'"); at(.85); c(457,453,settle=2); zoom(*FULL)
def layer():
    say('layer'); at(.35); menu(141,160,51); look('a_layer'); zoom(112,70,800); at(.75); dc(588,303); typ("7'"); c(692,193,settle=2); zoom(*FULL)
def thick():
    say('thick'); zoom(0,0,720); c(52,342); at(.35); c(215,75,settle=2); look('a_thick'); zoom(192,100,640); at(.75); typ('4"'); c(564,222,settle=2)
def walls():
    say('walls'); zoom(130,80,576); mv(417,235); at(.12); c(417,235); at(.3); c(417,145); at(.48); c(273,145); at(.7); mv(273,235); at(.83); time.sleep(.6); dc(273,235,settle=2)
    say('front'); c(52,122); c(540,300); zoom(150,90,480); at(.3); mv(285,245,dur=.8); mv(405,245,dur=1.6); at(.8); mv(345,275)
def trouble():
    say('trouble'); zoom(130,60,576); mv(200,190); at(.2); mv(262,190); at(.35); mv(262,150,dur=.8); mv(262,230,dur=1.4); at(.65); mv(330,200); at(.8); mv(180,250,dur=1.5)
def rkey():
    """Ctrl+R, and the palette made big and put beside the drawing before the next picture"""
    for q in ('Control_L','r'): kev(q,1); time.sleep(.05)
    for q in ('r','Control_L'): kev(q,0); time.sleep(.03)
    time.sleep(3)
    w=subprocess.check_output(['xdotool','getactivewindow']).decode().strip()
    subprocess.run(['xdotool','windowsize',w,'230','330','windowmove',w,'700','120']); time.sleep(2); wait(.3)
def window():
    say('window'); zoom(*FULL); at(.25); rkey(); look('a_res'); zoom(384,72,640); at(.6); around(815,250,60,60,.7)
    say('folder'); dc(752,268,settle=4); at(.3); dc(752,236,settle=4); at(.55); dc(755,284,settle=5); at(.8); dc(770,268,settle=8); look('a_res3d')
    say('hung'); dc(755,236,settle=5); at(.25); c(762,332,settle=1.5); look('a_hung'); zoom(544,234,480); at(.45); around(825,408,26,26); zoom(384,72,640); at(.75); c(887,161,settle=4)
    say('choose'); c(838,162,settle=2); at(.3); c(769,329,settle=3); c(762,188); at(.5); zoom(544,234,480); c(775,407,settle=1.5); look('a_chosen'); at(.85); around(727,408,20,20)
    c(917,132,settle=2)
def place():
    say('place'); zoom(*FULL); key('a'); c(52,232,settle=1.5); zoom(110,100,400); at(.45); mv(270,199); at(.55); time.sleep(1); c(270,199,settle=2.5); at(.72); c(270,199,settle=3); key('a'); c(52,122); c(560,300,settle=1.5); look('a_window')
def floor():
    say('floor'); zoom(0,30,720); c(52,188); c(273,235); c(417,145,settle=1.5); at(.45); menu(268,290,231); zoom(192,120,640); typ('-4"'); dc(448,304); typ('4"'); look('a_floor'); at(.85); c(469,359,settle=2); zoom(0,30,720)
def bench():
    say('bench'); c(52,188); c(291,145); c(399,163,settle=1.5); at(.35); menu(268,290,231); zoom(192,120,640); typ("1'4\""); dc(448,304); typ('2"'); look('a_bench'); at(.8); c(469,359,settle=2); zoom(150,70,480); at(.9); mv(345,175)
def roof():
    say('roof'); zoom(0,30,720); c(52,188); c(255,127); at(.4); c(435,253,settle=1.5); at(.55); c(52,122); at(.7); menu(268,290,265,settle=2.5)
    say('roofnum'); zoom(192,100,640); dc(580,204); typ("7'"); at(.3); dc(580,228); typ("8"); at(.65); dc(580,296); typ('4"'); look('a_roof'); at(.9); c(469,391,settle=2.5)
    say('axis'); zoom(130,60,576); mv(219,145); at(.15); drag(219,145,471,145); at(.35); c(471,145,settle=2); look('a_axis'); at(.6); mv(345,100); at(.72); c(345,217,settle=3); look('a_roofed'); at(.85); mv(300,100); mv(400,100)
def pan():
    say('pan'); zoom(*FULL); at(.2); c(22,122); at(.45); drag(300,300,700,300,settle=2); look('a_pan')
def bus():
    say('bus'); zoom(0,40,928); c(52,188); at(.15); c(97,343); at(.4); c(457,487,settle=1.5); at(.6); key('ctrl+e',settle=1.5); look('a_ext'); zoom(192,100,640); at(.82); typ("10'"); key('Return',settle=2); zoom(0,40,928); look('a_bus')
def sight():
    say('sight'); zoom(48,60,860); c(52,166); at(.45); c(781,163,settle=1.2); at(.7); mv(673,199,dur=.9); at(.8); c(187,361,settle=1.5); look('a_sight')
    say('sightres'); zoom(80,150,720); at(.2); mv(673,215,dur=1.2); at(.5); mv(190,380,dur=1.6); at(.95); key('Delete',settle=1.5)
def set3d():
    say('set3d'); zoom(*FULL); c(52,122); c(640,450); at(.3); menu(310,341,214); look('a_set'); at(.6); c(781,163,settle=1.5); at(.8); mv(673,199,dur=.9); c(565,235,settle=2); look('a_heights')
# ---- the 3D views ----
def heights():
    say('heights'); zoom(192,120,640); at(.25); dc(584,248); typ("3'6\""); dc(584,277); typ("3'6\"")
    at(.6); c(624,308,settle=1.5); at(.72); c(498,364,settle=1.5); look('a_persp')
    at(.9); c(429,344,settle=6); look('a_view')
def look_():
    say('look'); zoom(*FULL); at(.3); mv(400,200,dur=1.5); mv(700,200,dur=2)
def shaded():
    say('shaded'); at(.1); submenu(85,581,195,settle=4); look('a_shaded')
    say('seen'); c(22,122); at(.2); drag(500,250,500,400,settle=6); c(52,122); look('a_seen'); at(.6); zoom(370,110,620); mv(640,250,dur=1.0); at(.85); mv(760,230,dur=1.0)
def iso():
    say('iso'); zoom(*FULL); at(.25); submenu(51,545,170,settle=8); look('a_iso')
    say('iso2'); zoom(540,185,470,dur=1.6); at(.15); mv(775,250,dur=1.5); at(.35); mv(785,345,dur=1.2); at(.5); mv(718,300,dur=1.2); at(.62); zoom(370,140,620,dur=1.4); mv(440,310,dur=1.5); at(.85); mv(620,420,dur=1.5)
    say('end'); zoom(540,185,470,dur=3); at(.3); mv(950,520,dur=2); wait(2.5); look('a_end')
if __name__=='__main__':
    for n in sys.argv[1:]: globals()[n]()
    finish()
