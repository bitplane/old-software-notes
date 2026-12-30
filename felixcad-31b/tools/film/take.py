"""The whole drawing, line by line. REHEARSE=1 gives one still per line in sh/."""
import sys
import os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from lib import *
import math

def S(x, y):                       # drawing inches -> screen, for the view set in b07
    return round(556 + 7.896 * x), round(401 - 7.896 * y)

LINE, CIRCLE, RECT, TEXT, HATCH = (1229,146), (1257,146), (1257,174), (1229,370), (1229,398)
MIRROR, ARRAY, TRIM = (1195,202), (1195,286), (1167,314)
DIMVER, DIMRAD = (1257,472), (1257,584)
NEW, OPEN, SAVE, COLOUR = (21,52), (45,52), (70,54), (30,258)
YELLOW, GREEN, CYAN, WHITE = (483,289), (497,289), (512,289), (557,289)

def icon(i): click(*i)
def pick(x, y): click(*S(x, y), after=0.6)
def colour(c):
    click(*COLOUR, after=1.0); waitwin('Colors')
    click(*c); click(552,487); waitwin('Colors', gone=True)
def field(x, y, v):
    dclick(x, y); keys('End'); keys('shift+Home'); typ(v, enter=False)
CMD = (0, 30, 768)                 # close on the command line, with the drawing under it
MID = (60, 40, 1100)

# start-up, not filmed
click(641, 403, after=2.0); 
subprocess.run(['bash', W + '/tools/max.sh'], check=True); time.sleep(3)
events.clear(); saved.clear()

def b01():
    full(); add(grab(), 30, hold=True)
def b02():
    move(640, 420); wait(1.5); move(*NEW)
def b03():
    click(*NEW, after=1.0); waitwin('New File'); camera(320, 190, 640)
    click(600, 435); keys('End'); keys('shift+Home'); typ('C:\\T\\WHEEL.FLX', enter=False, per=2)
    click(749, 436, after=2.0); waitwin('New File', gone=True); add(settle(1.5, 2.0), 10, hold=True); full()
def b04():
    camera(*MID) if False else full()
    click(1198, 104, after=1.0); waitwin('Palette')
def b05():
    camera(224, 50, 1000)
    dclick(484, 206); dclick(481, 219); dclick(469, 245); click(800, 185); waitwin('Palette', gone=True); full()
def b06():
    drag(890, 186, 1250, 450); drag(890, 126, 1188, 124); drag(890, 66, 1250, 124)
def b07():
    camera(*CMD); click(330, 60); typ('ZOOMWIN'); typ('-59,-40'); typ('91,36', after=1.5); full()
def b08():
    camera(*CMD); typ('THICKNESS', after=1.0); typ('10')
def b09():
    full(); click(*COLOUR, after=1.0); waitwin('Colors'); camera(320, 180, 640)
    click(*YELLOW); click(552, 487); waitwin('Colors', gone=True); full()
def b10():
    icon(CIRCLE); camera(*CMD); move(330, 250); typ('0,0'); typ('24', after=1.2); full()
def b11():
    camera(*CMD); typ('OFFSET', after=1.0); full(); pick(0, 24); camera(*CMD); typ('0,20', after=1.2); key('Escape'); full()
def b12():
    icon(CIRCLE); typ('0,0'); typ('5', after=1.0)
def b13():
    icon(RECT); typ('-1.5,-1.5'); typ('1.5,1.5', after=1.0); camera(346, 281, 420); wait(1.2)
def b14():
    full(); icon(LINE); typ('1.5,2'); typ('1.5,22'); key('Return')
def b15():
    icon(TRIM); pick(-24*0+-5, 0); pick(-20, 0); key('Return', after=1.0)
def b16():
    camera(236, 180, 640); pick(1.5, 3.3); pick(1.5, 21.4); wait(0.5); key('Escape'); full()
def b17():
    icon(MIRROR); pick(1.5, 12); key('Return'); typ('0,0'); typ('0,10', after=1.2)
def b18():
    icon(ARRAY); pick(1.5, 12); pick(-1.5, 12); key('Return', after=1.0); typ('0,0'); typ('6', after=0.8); key('Return', after=2.0)
def b19():
    icon(RECT); typ('-0.75,24'); typ('0.75,30', after=1.0); camera(346, 120, 420); move(*S(1.4, 24)); move(*S(1.4, 30)); move(*S(4, 27))
def b20():
    full(); typ('PARTDEF', after=1.0); waitwin('Part Selection'); camera(320, 170, 640)
    typ('PADDLE', enter=False); click(679, 495); click(762, 247, after=1.2); waitwin('Part Selection', gone=True)
    full(); typ('0,24'); pick(0.75, 27); key('Return', after=1.5)
def b21():
    icon(ARRAY); pick(0.75, 27); key('Return', after=1.0); typ('0,0'); typ('12', after=0.8); key('Return', after=2.5)
def b22():
    full()
    for a in range(90, -1, -30):
        move(*S(30 * math.cos(math.radians(a)), 30 * math.sin(math.radians(a))), 0.6)
def b23():
    full(); typ('THICKNESS'); typ('0'); colour(CYAN)
    icon(RECT); typ('-36,-31'); typ('36,-26', after=1.2)
def b24():
    icon(HATCH); pick(-33, -31); key('Return', after=1.5); waitwin('Cross Hatching'); camera(320, 180, 640)
    click(771, 465, after=1.0); field(800, 344, '0'); field(800, 402, '1.25')
    click(801, 257, after=2.0); waitwin('Cross Hatching', gone=True); full()
def b25():
    camera(236, 360, 640); move(*S(1.5, -30.2)); wait(2.2)
    full(); click(854, 104); camera(0, 30, 640); typ('0,-30'); typ('0,-31', after=1.5)
def b26():
    full(); colour(YELLOW); icon(RECT); typ('-0.75,24'); typ('0.75,29', after=1.0); camera(346, 110, 420); wait(0.8)
def b27():
    full(); typ('PARTDEF', after=1.0); waitwin('Part Selection'); camera(320, 170, 640)
    typ('PADDLE', enter=False); click(762, 247, after=1.5)
def b28():
    waitwin('Alert'); camera(320, 180, 640); click(541, 391, after=1.5); waitwin('Alert', gone=True)
def b29():
    full(); typ('0,24'); pick(0, 29); key('Return', after=3.0); wait(1.0)
def b30():
    colour(GREEN); typ('DIMTYPE', after=1.0); waitwin('Dimension Type'); camera(320, 170, 640)
    click(540, 325, after=1.0); waitwin('General Settings'); field(530, 302, '14')
    click(541, 481, after=1.2); waitwin('General Settings', gone=True); click(787, 252, after=1.5); waitwin('Dimension Type', gone=True); full()
def b31():
    icon(DIMVER); typ('0,29'); typ('0,-29'); typ('36,0', after=1.0); key('Return', after=1.5)
    camera(640, 260, 500); wait(1.0)
def b32():
    full(); icon(DIMRAD); pick(-19.66, -13.77); key('Return'); typ('-31,-21', after=1.2)
    camera(120, 430, 500); wait(1.0)
def b33():
    full(); icon(DIMVER); typ('0,-29'); typ('0,-31'); typ('45,-30', after=1.0); key('Return', after=1.5)
    camera(640, 450, 480); wait(1.0)
def b34():
    full(); colour(WHITE); icon(TEXT); waitwin('Text'); camera(160, 66, 960)
    click(627, 248); typ('WATER WHEEL', enter=False, per=2); field(560, 429, '3.2')
    click(553, 580, after=1.5); waitwin('Text', gone=True); full(); typ('-57,31', after=1.5)
    camera(60, 80, 640); wait(0.8)
def b35():
    full(); icon(TEXT); waitwin('Text'); click(627, 248); typ('12 PADDLES 5 PROUD', enter=False, per=2); field(560, 429, '2')
    click(553, 580, after=1.5); waitwin('Text', gone=True); typ('-57,26', after=1.2)
    icon(TEXT); waitwin('Text'); click(627, 248); typ('6 SPOKES 3 WIDE', enter=False, per=2)
    click(553, 580, after=1.5); waitwin('Text', gone=True); typ('-57,22', after=1.2)
def b36():
    click(*SAVE, after=2.0); camera(*CMD); wait(0.8)
def b37():
    full(); typ('3DVIEW', after=1.0); waitwin('View Direction'); camera(320, 170, 640)
    drag(615, 262, 615, 281); drag(550, 421, 545, 421)
    click(706, 499, after=3.0); waitwin('View Direction', gone=True); full()
def b38():
    clean('three')
    for p in ((470, 350), (640, 300), (690, 440), (520, 500)):
        move(*p)
def b39():
    full(); typ('PLANVIEW', after=2.5)
def b40():
    typ('CLOSE', after=2.0); waitwin('Close Drawing'); camera(320, 180, 640)
    click(543, 396, after=3.0); waitwin('Close Drawing', gone=True); full()
    click(*OPEN, after=1.5); waitwin('Open'); typ('C:\\T\\WHEEL.FLX', after=4.0, per=2)
    waitwin('Open', gone=True); add(settle(2.0, 3.0), 20, hold=True)
def b41():
    move(*S(0, 29)); move(*S(29, 0)); move(760, 600)

only = sys.argv[1:]
for name in sorted(lines):
    if only and name > only[0]:
        break
    say(name, globals()[name])
if not only and not REHEARSE:
    clean('final')
