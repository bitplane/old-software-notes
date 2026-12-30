"""The film's takes: take.py main | reopen NAME.DRG | FOLDER fast. Start each on a fresh AllyCAD (fresh.sh)."""
import sys
from engine import *
part, folder = sys.argv[1], sys.argv[2]
f = Film(folder, W0 + "/voice", fast="fast" in sys.argv)
LINES, LINE, RECT, ARC, TEXT, DIM, HATCH = [(12, y) for y in (156, 178, 223, 311, 360, 404, 448)]
SELECT, BACK = (289, 102), (658, 76)
def shot(n): save(f"{W0}/shots/T_{n}.png")
def site(w=930, x=0, y=-4, sec=1.0): f.cam(*px(x, y), w, sec)
def menu(x, y, ix, iy):
    f.click(x, 31, after=.25); f.click(ix, iy)
def dbl(x, y):
    f.go(x, y); f.hold(.15)
    for i in (1, 2): button(1, 1); f.down = 1; time.sleep(.05); f.snap(2); button(1, 0); f.down = 0; time.sleep(.05); f.snap(1)
    time.sleep(.3); f.hold(.2)

def settings():
    move(700, 420); f.cam(640, 360, 1280, 0); f.hold(.5)
    f.say("b1"); f.at(.9); f.click(507, 31, after=.5); f.click(546, 51, after=.3); f.cam(640, 365, 640)
    f.say("b2"); f.go(524, 442); f.at(7.6); f.click(524, 418)
    f.say("b3"); f.click(571, 234, after=.3); f.click(558, 423); f.at(2.3)
    f.click(645, 362); f.key("ctrl+a"); f.type("200"); f.key("Tab"); f.at(6.0); f.click(551, 529); f.full()
    f.say("c1"); f.click(342, 31, after=.2); f.click(360, 140, after=.2); f.cam(640, 365, 640, .7)
    f.key("ctrl+a", after=.05); f.type(".5"); f.key("Tab", "ctrl+a", after=.05); f.type(".5"); f.click(574, 400); f.click(600, 428)
    f.cam(1000, 300, 560, 1.1)
    f.say("c2"); f.at(.6); f.click(1269, 245); f.at(3.2); f.full(); f.go(*px(14, 4), live=True); f.go(*px(5, -6), sec=1, live=True); shot("settings")

def road():
    f.say("d1"); f.click(1227, 361); f.click(*LINE); site(); f.at(2.9); f.pt(16, -6); f.pt(16, -16); f.pt(40, -16); f.key("space")
    f.say("d2"); f.full(.8); f.click(*LINES); site(); f.pt(-40, -23); f.pt(40, -23); f.key("space")
    f.say("d3"); f.full(.8); f.click(*LINE); site(); f.pt(-10, -6); f.pt(-10, -16); f.pt(10, -16); f.pt(10, -6); f.key("space")
    f.say("d4"); f.full(.8); f.click(*ARC); site(760); f.at(2.1); f.pt(16, -6); f.pt(0, 10); f.pt(-16, -6)
    f.say("d5"); f.pt(10, -6); f.pt(0, 4); f.pt(-10, -6); f.key("space"); f.done(.3); shot("road")

def corners():
    f.say("e1"); f.full(); f.at(1.9); menu(177, 31, 190, 243); f.cam(330, 185, 640, .8)
    dbl(425, 76); f.type("8"); f.hold(.3); f.cam(*px(14, -10), 640, 1); f.pt(19, -13)
    f.hold(.2); f.go(*px(24, -9), live=True)
    f.say("e2"); f.cam(500, 280, 1000, .9); dbl(425, 76); f.type("3"); f.pt(8, -14); f.pt(-8, -14); f.full(); f.click(*BACK)
    f.say("e3"); f.click(*SELECT); f.at(2.2); f.drag(725, 439, 977, 552, 1.3); f.at(4.6); menu(177, 31, 160, 104); f.click(149, 76)
    f.say("e4"); site(1000, 0, 0); f.pt(0, 0); f.hold(.5); f.pt(26, 4); f.key("s"); f.done(.4); shot("corners")

def school():
    f.say("f2"); f.full(); f.click(*HATCH); f.at(2.3); f.click(639, 344, after=.3); f.cam(640, 365, 700, .8); f.go(560, 300); f.at(5.0); f.click(659, 432, after=.5)
    f.say("f3"); f.click(603, 397); f.click(565, 241); f.click(568, 519); f.click(593, 521); f.full(.8); f.at(4.0); f.click(360, 76)
    f.cam(560, 290, 1000, .8); f.pt(0, 3.5); f.hold(.8); f.click(82, 76); f.done(.4); shot("grass")
    f.say("f1"); f.full(); f.click(*RECT); site(930, 0, 4); f.hold(.4); f.pt(-14, 13); f.pt(14, 22); f.key("space"); f.done(.5); shot("school")

def bus():
    f.say("g1"); f.full(.8); f.click(*HATCH); f.click(640, 219); f.click(640, 272); f.cam(760, 390, 760, .8); f.click(643, 351); f.click(851, 261); f.hold(.4)
    f.click(639, 558); f.click(593, 521); f.full(.8); f.click(247, 76)
    f.say("g2"); f.cam(520, 285, 960); f.pt(-8, 7.5); f.pt(3, 5, after=.3); f.click(82, 76); f.click(82, 76); f.key("s")
    f.cam(*px(-2, 4), 420, 1.2); f.go(*px(0, 6.2), sec=1.1, live=True); f.at(7.3); f.go(*px(-7.6, 7), sec=1.2, live=True); shot("bus")
    f.full(); f.click(*SELECT); f.say("g3"); f.drag(538, 323, 664, 370, .9); f.at(2.2); menu(177, 31, 190, 138); f.key("ctrl+a", after=.05); f.type("2"); f.key("Return"); f.at(5.3); f.click(123, 76)
    f.say("g4"); f.cam(480, 270, 960); f.pt(0, -6); f.at(3.0); f.key("ctrl+a", after=.05); f.type("-50"); f.hold(.3); f.key("Return", after=.4)
    f.say("g5"); site(640, 0, -2); f.pt(26, 4); f.key("s"); f.go(*px(21, -13), sec=.7, live=True); f.done(.8); shot("round")

def check():
    f.say("h1"); f.full(); f.at(2.2); f.click(150, 687, after=.3); site(760, 0, 0); f.at(4.9); f.pt(0, -6); f.at(6.6); f.pt(-8, 7.5); f.key("space"); f.hold(.4)
    f.full(.7); f.click(98, 31, after=.2); f.click(124, 51); f.pt(-13, 10); f.pt(-1, 4.5, after=.4)
    shot("zoomed"); f.cam(520, 340, 900, 1); f.say("h2"); f.done(.4)
    f.say("h3"); f.full(.8); f.click(98, 31, after=.2); f.click(124, 68); shot("zoomlast"); f.click(150, 687); site(640, 0, 0); f.pt(0, -6); f.pt(0, 5); f.key("space"); f.cam(*px(1, 5.2), 330, 1.0); f.go(*px(3, 7.5), live=True)
    f.say("h4"); f.done(.5); shot("check")

def sizes():
    f.say("i1"); f.full(); f.at(1.4); f.click(*DIM, after=.3); f.click(60, 410, after=.3); f.click(49, 453)
    f.say("i2"); site(860, 0, -8); f.pt(-13, -19.5); f.at(2.4); f.pt(-16, -8); f.pt(-10, -8); f.full(.8); f.at(5.2); f.key("Return", "space")
    f.say("i3"); f.click(*DIM, after=.2); f.click(60, 427, after=.2); f.click(49, 464); site(1000, 6, -8); f.pt(28, -19.5); f.pt(30, -16); f.pt(30, -23); f.key("Return", "space")
    f.say("i4"); f.full(); f.click(*TEXT); f.pt(-7.5, 16); f.cam(640, 360, 760, .8); dbl(591, 304); f.type("48"); f.click(600, 350); f.type("SCHOOL"); f.click(533, 435); f.key("Escape"); shot("sizes")

def saving():
    site(900, 0, 0); f.hold(1.0); f.full()
    f.say("j1"); f.click(97, 102, after=.3); f.cam(330, 318, 760, .8); f.type("BUSLOOP"); f.click(533, 446, after=.4); shot("save1"); f.key("Return"); shot("save2"); f.full(.8); f.hold(.4); f.until(f.t0 + 30 * 2)

if part == "main":
    move(700, 420); time.sleep(.5)
    for s in (settings, road, corners, school, bus, check, sizes, saving): s()
elif part == "reopen":
    move(700, 420); f.cam(640, 360, 1280, 0); f.hold(.4)
    f.click(72, 102, after=.4); f.cam(400, 225, 820, .8); f.type("BUSLOOP.DRG"); f.hold(.4); f.click(508, 344, after=.6); f.full(.8); shot("re1")
    f.hold(.4); site(960, 0, 0, 1.4); f.say("j1b"); f.at(2.8); f.key("s"); f.hold(.4); shot("re2"); f.say("j2"); f.at(2.7); f.go(*px(30, -18), live=True); f.go(*px(18, -13), sec=.6, live=True); f.at(4.2); f.go(*px(-5, 6), sec=1.2, live=True); f.at(6.4); f.go(*px(-28, -18), sec=1.4, live=True)
    f.say("j3"); f.done(2.2)
elif part == "intro":
    move(1000, 610); f.cam(620, 400, 1000, 0); f.cam(*px(0, 0), 900, 9)
    f.hold(.7); f.say("a1"); f.at(1.5); f.go(*px(22, -20), sec=1.5, live=True); f.go(*px(-16, -20), sec=2.4, live=True)
    f.say("a2"); f.at(.3); f.go(*px(13, -9), sec=1.2, live=True); f.go(*px(9, 3), sec=1, live=True); f.go(*px(-9, 3), sec=1.2, live=True); f.go(*px(-13, -10), sec=1, live=True)
    f.say("a3"); f.full(2.0); f.done(.6)
f.close()
