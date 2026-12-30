FULL = (640, 360, 1280); LEFT = (330, 200, 660); C = (640, 390, 800); FIG = (640, 370, 900); OBJ = (930, 260, 700); MAT = (880, 450, 800)
def XY(x, y): return (round(656 + 1.199 * x), round(542 - 1.199 * y))
def field(px, py, s):
    click(px, py, .3, park=False, repair=False); typed(s)
def tool(px, py): click(px, py, .6)
PRIM, SEL, RECT, MOVE, SCALE, ROT, DEL, MATT, EXTRD, KNIFE = (78, 219), (76, 132), (55, 147), (76, 163), (55, 179), (98, 179), (55, 251), (98, 266), (55, 266), (76, 337)
def prim(n): click(*[(891, 88), (919, 88), (947, 88), (891, 116), (919, 116), (947, 116), (891, 144), (919, 144), (947, 144)][n], .5)
def place(x, y, z):
    for py, v in ((203, x), (231, y), (259, z)): field(915, py, str(v))
    x_ = None
def setview(zoom=None):
    menu(243, 37); click(267, 74, 1.4, park=False, repair=False)
    field(620, 234, '0'); field(620, 268, '0')
    if zoom: field(620, 347, zoom)
    click(537, 528, 1.2)
def movept(x0, y0, x1, y1):              # box a corner with Rect, then drag it with Move
    a, b = XY(x0, y0), XY(x1, y1)
    tool(*RECT); drag(a[0] - 14, a[1] - 14, a[0] + 14, a[1] + 14, n=4, settle=.4)
    tool(*MOVE); drag(a[0], a[1], b[0], b[1], n=10, settle=.5)

def part1():                              # the box
    click(400, 12, .5); still()
    line('04'); cam(*FULL); tool(*PRIM); cam(820, 250, 760); prim(1); click(918, 176, 1.6, park=False, repair=False); cam(638, 360, 640)
    field(765, 289, '100'); field(681, 323, '3'); field(765, 323, '300'); field(765, 357, '140'); keys('Tab')
    click(847, 178, 1.0); cam(820, 260, 700); field(915, 203, '50'); field(915, 231, '150'); cam(*FULL); click(918, 288, 2.0)
    line('05'); cam(420, 210, 700); click(159, 76, 1.2); cam(*FULL); keys('ctrl+f', settle=1.5); cam(560, 330, 900); setview('0.38')
def part2():
    line('06'); cam(640, 370, 900); drag(400, 640, 600, 640, btn=3, n=14); tool(*DEL)
    for y in (482, 362, 242): click(620, y, .5)
def part3():
    line('07'); cam(*FIG); setview('0.38'); cam(720, 250, 700); tool(*KNIFE); click(933, 101, .5); drag(*XY(0, 250), *XY(100, 250), n=10)
def part4():
    line('08'); cam(720, 400, 760); movept(100, 0, 55, 0)
    line('09'); movept(100, 100, 110, 100)
    line('10'); movept(100, 200, 72, 200)
    line('11'); cam(720, 260, 760); movept(100, 250, 98, 250)
    line('12'); movept(100, 300, 108, 358); movept(0, 300, 0, 280)
def part5():
    line('13'); cam(*FIG); tool(*RECT); a = XY(108, 358); drag(a[0] - 14, a[1] - 14, a[0] + 14, a[1] + 14, n=4, settle=.4); tool(*SCALE)
    click(908, 177, 1.5, park=False, repair=False); cam(640, 370, 640); click(547, 412, .6, park=False, repair=False); field(579, 381, '0.3'); click(582, 482, 1.2)
def panel(key, px, py):                   # Wine hides a floating panel behind the window: toggle until it shows
    for i in range(3):
        raw = grab(); o = (py * 1280 + px) * 3
        if raw[o:o + 3] == b'\xff\xff\xff': break
        x('key', 'ctrl+' + key); time.sleep(1.2)
    still()
def mats(): panel('m', 1060, 606)
def objs(): panel('q', 1060, 230)
def newmat(h, s, v):
    cam(*MAT); mats(); click(1025, 461, .6, repair=False); click(1026, 477, 1.6, park=False, repair=False); cam(720, 350, 1000)
    field(1000, 249, h); field(1000, 283, s); field(1000, 317, v); keys('Tab'); click(735, 664, 1.4)
def attach(): menu(204, 37, 1.0); click(310, 211, 1.5)
def front(): menu(244, 37, .7); click(267, 74, 1.4, park=False, repair=False); field(620, 234, '0'); field(620, 268, '0'); click(537, 528, 1.2)
def part6():                              # mirror and patch
    line('14'); cam(*OBJ); objs(); click(1018, 135, 1.8, park=False, repair=False); cam(640, 362, 760)
    click(510, 437, .8, park=False, repair=False); click(510, 300, .8, park=False, repair=False); field(625, 331, '8'); click(654, 636, 2.5); cam(*FIG)
def part7():                              # brown and cream
    line('15'); newmat('26', '68', '55'); cam(*FIG); attach()
    line('16'); newmat('40', '28', '96'); cam(*FIG); tool(*MATT); click(690, 480, .8); click(685, 360, 1.2)

def ticked():
    raw = grab()
    return sum(1 for y in range(408, 417) for x_ in range(543, 552) if raw[(y * 1280 + x_) * 3] < 90) > 6
def shape(n, pos, scale):                 # a ready-made shape, set down, then scaled by typed numbers
    cam(*OBJ); tool(*PRIM); prim(n)
    for py, v in zip((203, 231, 259), pos): field(915, py, v)
    click(918, 288, 1.0); tool(*SCALE); click(908, 177, 1.4, park=False, repair=False); cam(640, 360, 700)
    if ticked(): click(547, 412, .5, park=False, repair=False)
    for py, v in zip((313, 347, 381), scale): field(579, py, v)
    click(582, 482, 1.0); cam(*FIG)
def part8():                              # eyes
    line('17'); cam(*OBJ); objs(); click(1018, 119, 1.0, repair=False); objs(); click(1018, 135, 1.6, park=False, repair=False); cam(640, 362, 760); click(510, 437, .8, park=False, repair=False); click(654, 636, 2.0)
    newmat('50', '90', '100'); line('18'); shape(2, ('42', '245', '64'), ('0.32', '0.32', '0.2'))
    line('19'); newmat('240', '30', '12'); shape(2, ('40', '245', '84'), ('0.14', '0.14', '0.08'))
def part9():                              # beak and feet
    line('20'); newmat('28', '90', '95'); shape(2, ('0', '210', '66'), ('0.13', '0.24', '0.22'))
    line('21'); shape(1, ('36', '2', '40'), ('0.2', '0.1', '0.34'))
def clean_view():
    for px in (188, 210): tool(px, 76)
    for px, py in ((70, 561), (115, 561)): tool(px, py)
def part10():                             # look her over
    line('22'); cam(*FIG); tool(*SEL); clean_view(); cam(656, 340, 760)
    line('23'); drag(380, 640, 540, 640, btn=3, n=28); rest(.5); drag(800, 640, 480, 640, btn=3, n=40); rest(.3); drag(500, 640, 660, 640, btn=3, n=20)
def part11():                             # save, quit, start cold, open
    line('24'); cam(330, 190, 640); menu(15, 37, 1.0); menu(37, 108, 1.8); cam(*FULL); still(False); typed('C:\\d\\owl.mqo'); rest(.5); keys('Return', settle=3)
    line('25'); cam(330, 260, 700); menu(15, 37, 1.0); move(29, 229); time.sleep(.2); ev('press', 29, 229); x('mousedown', 1); time.sleep(.1); x('mouseup', 1); time.sleep(3); cam(*FULL); still(False); rest(.6)
    sp.run(['bash', W + '/scripts/stop.sh'], timeout=60); sp.run(['bash', W + '/scripts/start.sh'], timeout=60); time.sleep(12); click(400, 12, .5)
    line('26'); cam(330, 190, 640); menu(15, 37, 1.0); menu(33, 74, 1.8); cam(*FULL); still(False); typed('C:\\d\\owl.mqo'); rest(.4); keys('Return', settle=4); cam(*FIG)
def part12():                             # turned all the way round, for the two ends
    menu(244, 37, .7); click(267, 74, 1.4, park=False, repair=False); field(620, 234, '0'); field(620, 268, '0'); field(620, 347, '0.43'); click(537, 528, 2.0)
    real(320, 660); time.sleep(.3); x('mousedown', 3); time.sleep(.3)
    for i in range(126):
        real(320 + 5 * i, 660); time.sleep(.12); png(W + '/take/spin%03d.png' % i, grab())
    x('mouseup', 3)
