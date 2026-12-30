"""The whole drawing, line by line, on the program in display :354. REHEARSE=1 gives one still per line in sh/."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from lib import *

def S(x, y):                                   # sheet millimetres -> screen, A4 landscape on 1152x648
    return round(232.5 + 2.471 * x), round(608 - 2.471 * y)
XF, YF = (105, 638), (240, 638)                # the x= and y= fields of the status line
TYPE = (46, 187, 820)                          # status line and the left mark
SIDE = (46, 151, 884)                          # status line and the side view
DLG = (151, 81, 850)

def quick(x, y, button=1):                     # a click with no long hold after it
    click(x, y, button, after=0.35, hold=False)
def field(at, v):
    quick(*at); xdo('key', 'End'); xdo('key', 'shift+Home'); typ(str(v), enter=False, per=2)
def pt(x, y):
    field(XF, x); field(YF, y); key('Return', after=0.4, n=5)
def cam_(c): camera(*c)
def menu(*at):
    for i, a in enumerate(at):
        if i == 2 and a[1] != at[1][1]:        # into a submenu sideways first, or the pointer opens another one
            move(a[0], at[1][1]); time.sleep(0.4)
        click(*a, after=0.5, hold=False)
def held(k, pts):
    xdo('keydown', k); time.sleep(0.4)
    for p in pts:
        click(*p, after=0.6, hold=False)
    time.sleep(0.4); xdo('keyup', k); add(settle(0.6), 10, hold=True)

def square_pixels():
    """Options > General: tell the program the screen is 16:9, or it draws everything a third too wide"""
    for x, y in ((150, 37), (153, 220), (366, 237)):
        xdo('mousemove', x, y); time.sleep(0.2); xdo('click', 1); time.sleep(1.2)
    xdo('mousemove', 655, 230); xdo('click', '--repeat', 2, '--delay', 100, 1); time.sleep(0.4)
    xdo('key', 'End'); xdo('key', 'shift+Home'); xdo('type', '--delay', 80, '--', '176'); time.sleep(0.4)
    xdo('mousemove', 576, 543); xdo('click', 1); time.sleep(2)

# start-up, not filmed
xdo('mousemove', 671, 400); xdo('click', 1); time.sleep(2); xdo('mousemove', 828, 15); xdo('click', 1); time.sleep(2)
xdo('mousemove', 1137, 505); time.sleep(0.5); xdo('click', 1); time.sleep(1.5)
square_pixels()
xdo('key', 'space'); xdo('mousemove', 700, 450)
events.clear(); saved.clear()

def b03():
    full(); add(grab(), 30, hold=True); move(150, 37); wait(0.6); move(285, 37); move(478, 37)
def b04():
    menu((150, 37), (166, 57)); wait(0.5); camera(256, 162, 640)
    click(626, 327); click(663, 363, after=0.8); full(); menu((150, 37), (144, 134)); wait(0.5); key('3', after=1.0)
def b05():
    menu((285, 37), (296, 91)); wait(0.8); move(476, 91); time.sleep(0.4); click(476, 168); camera(*TYPE)
def b06():
    pt(55, 162); pt(95, 162)
def b07():
    for p in [(95, 154), (77, 120), (65, 120), (81, 152), (55, 152)]:
        pt(*p)
def b08():
    click(700, 350, 3, after=0.8); wait(0.6)
def b09():
    full(); menu((285, 37), (293, 270)); camera(*TYPE); pt(53.1, 120.1); add(settle(0.5), 15, hold=True)
def b10():
    click(414, 269); pt(46.7, 113.7); click(700, 500, 3, after=0.8)
def b11():
    click(414, 337); pt(103.3, 113.7); pt(75, 102); click(700, 500, 3, after=0.8)
def b12():
    click(414, 269); pt(96.9, 120.1); click(700, 500, 3, after=0.8)
    click(414, 337); pt(53.1, 120.1); pt(75, 111); click(700, 500, 3, after=0.8); click(723, 376, after=0.8)
def fill(at):
    click(*at, after=1.2); camera(*DLG)
    click(513, 450); wait(0.3); click(548, 529, after=1.0); full()
def b13():
    full(); move(700, 450); key('j', after=0.8); fill((418, 208))
def b14():
    fill((418, 356)); move(640, 300); camera(130, 150, 576); wait(1.0)
def b15():
    full(); menu((478, 37), (487, 100), (610, 100)); camera(130, 120, 576)
    held('shift', [S(55, 162), S(95, 162)]); click(418, 185)
def b16():
    held('shift', [S(95, 162), S(95, 154)]); click(510, 218)
def b17():
    full(); move(*S(75, 135)); wait(1.0); move(*S(200, 135)); wait(0.5)
def b18():
    click(178, 55, after=0.8); wait(0.6); click(268, 122, after=0.6); click(22, 66); pt(137.5, 95); pt(137.5, 185)
    click(178, 55, after=0.8); click(262, 12, after=0.6)
def mirror(at):
    click(*at, after=0.8); move(*S(137.5, 135)); wait(0.3)
    xdo('keydown', 'ctrl'); time.sleep(0.4); click(*S(137.5, 135), after=0.8); xdo('keyup', 'ctrl'); add(settle(1.0), 10, hold=True)
def b19():
    full(); menu((224, 37), (240, 185)); wait(0.5); move(428, 185); time.sleep(0.4); click(428, 219, after=0.5)
    mirror((418, 208))
def b20():
    mirror((418, 356)); move(*S(235, 120)); camera(200, 140, 750); wait(1.0)
def text(s, h, at, cam=DLG):
    typ(s, enter=False, per=2); dclick(512, 414); keys('End'); keys('shift+Home'); typ(str(h), enter=False)
    click(483, 527); click(663, 539, after=0.6); full(); move(*at); wait(0.5); click(*at, after=0.8)
def b21():
    full(); menu((478, 37), (475, 57), (610, 57)); add(settle(0.8), 8, hold=True); camera(*DLG)
    text('AS IT BURNS', 7, S(75, 88))
def b22():
    menu((478, 37), (475, 57), (610, 57)); add(settle(0.8), 8, hold=True); camera(*DLG)
    text('FACE OF THE IRON', 7, S(200, 88))
def b23():
    full(); click(22, 113); camera(*SIDE); pt(40, 20); pt(48, 80)
def b24():
    pt(75, 47); pt(205, 53)
def b25():
    pt(205, 38); pt(275, 62); add(settle(0.4), 15, hold=True)
def b26():
    full(); click(22, 66); camera(*SIDE)
    click(*S(48, 72)); held('shift', [S(75, 53)])
    click(*S(48, 28)); held('shift', [S(75, 47)])
def b27():
    full(); menu((478, 37), (487, 100), (610, 100)); camera(*SIDE)
    held('shift', [S(75, 47), S(205, 47)]); click(*S(140, 27))
    held('shift', [S(205, 38), S(275, 38)]); click(*S(240, 27))
def b28():
    full(); menu((414, 37), (460, 134), (598, 177)); wait(0.6); camera(256, 162, 640)
    typ('8', enter=False); click(623, 353, after=0.8); camera(346, 260, 660); click(*S(240, 62), after=1.0)
def b29():
    full(); menu((285, 37), (300, 296)); wait(0.6); click(470, 296, after=0.6); camera(346, 260, 660); click(*S(240, 62), after=1.5)
def b30():
    full(); menu((478, 37), (475, 57), (610, 57)); add(settle(0.8), 8, hold=True); camera(*DLG)
    text('ROCKING SEVEN - CRATE BRAND', 10, S(148.5, 188))
def b31():
    full(); click(110, 55, after=1.5); add(settle(1.0), 10, hold=True)
    if os.environ.get('REHEARSE'):
        grab().save(W + '/sh/save1.png')
    xdo('key', 'End'); xdo('key', 'shift+Home'); typ('rocking7.t4g', enter=False); key('Return', after=1.5)
    if os.environ.get('REHEARSE'):
        grab().save(W + '/sh/save2.png')
    key('alt+o', after=1.5)

def final():
    """the finished drawing without crosshair"""
    xdo('mousemove', 620, 15); time.sleep(0.5); xdo('key', 'space'); time.sleep(2)
    settle(1.0, 1.0).save(OUT + '/final.png')

last = os.environ.get('LAST', 'b31')
for n in range(3, 32):
    bid = 'b%02d' % n
    say(bid, globals()[bid])
    if bid == last:
        break
final()
