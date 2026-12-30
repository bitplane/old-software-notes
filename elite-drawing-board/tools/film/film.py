"""film.py OUT STAGE... - does the drawing, one stage after another; OUT=- keeps no pictures"""
import sys; from rec import *
fx = lambda f: round(501 + 17.78 * (f - 15.5)); fy = lambda f: round(303.5 + 17.74 * (f - 12))
MENU = dict(File=45, Edit=87, Draw=123, Format=169, View=213, DBT=290)
DRAW = dict(Line=(165, 55), Rectangle=(178, 78), Arc=(163, 147), Text=(165, 285), Dim=(190, 308))
FMT = dict(Front=(226, 222), Back=(226, 245), Group=(220, 316), Right=(225, 387), Left=(222, 410), FlipH=(230, 433), FlipV=(225, 456))
COPY, PASTE = (500, 84), (523, 84)
Y = dict(Left=500, Top=517, Width=534, Height=551)
TAB = dict(Furniture=307, Heating=327)
LAYER = (251, 110)
r = None
class R2(Rec):
    def cue(self, name):
        if self.last: self.last.save(f'{W}/shots/q-{name}.png')
        super().cue(name)
def menu(m, xy): r.click(MENU[m], 31, least=.5); r.click(*xy, least=.6)
def draw(tool, x0, y0, x1, y1): menu('Draw', DRAW[tool]); r.drag(fx(x0), fy(y0), fx(x1), fy(y1))
def field(name, val): r.click(100, Y[name], least=.4); r.type(val); r.key('Return')
def mark(): return len(r.ev)
def back(m): del r.ev[m:]          # what went wrong stays out of the film
CANVAS = (368, 139, 1256, 645); 
def arrow():
    """the Select tool; the first click after drawing is sometimes lost"""
    for i in range(6):
        xdo('mousemove', 700, 420); p = r.settle(.6).getpixel((16, 76)); xdo('mousemove', *r.p)
        if p[2] - p[0] > 10: return
        r.click(23, 84, least=.7)
    raise SystemExit('no arrow')
def carry(x0, y0, x1, y1):
    for i in range(4):
        a = r.settle(.3).crop(CANVAS); m = mark(); r.drag(fx(x0), fy(y0), fx(x1), fy(y1), least=1)
        if not same(a, r.last.crop(CANVAS)): return
        back(m); print('drag again')
    raise SystemExit('will not move')
def new():
    r.cue('new1'); r.click(20, 56, least=2)
    r.cue('new2'); r.click(585, 420, least=2); r.click(842, 582, least=6, most=20)
    ok = 0; r.last = r.settle()               # the catalogs load slowly the first time
    for i in range(60):
        time.sleep(1); im = grab(); ok = ok + 1 if same(im, r.last) and '[' in subprocess.check_output(['wmctrl', '-l'], text=True) and len(im.crop((315, 295, 335, 320)).getcolors(999)) > 3 else 0; r.last = im
        if ok >= 5: break
    r.last = None; r.shot()
    r.cue('new3'); r.click(170, 83, least=2); r.click(119, 83); r.drag(518, 178, 1082, 494, least=2)
SW_ = dict(white=(460, 56), gray=(495, 56), silver=(495, 56), aqua=(495, 92), yellow=(495, 74), lime=(460, 92))
def fill(c): r.click(458, 110); r.click(*SW_[c])
def empty(): arrow(); r.click(fx(56), fy(30))
def layer(y): r.click(*LAYER, least=.5); r.click(190, y)
def catcopy(x, y):
    r.move(x, y); a = r.settle(); r.click(b=3, least=1.5); old = None
    for i in range(20):                       # the menu slides open
        im = r.settle(.8); b = ImageChops.difference(a.crop((0, 0, 500, 720)), im.crop((0, 0, 500, 720))).getbbox()
        if b and b[3] - b[1] > 165 and b == old: break
        old = b
    else: raise SystemExit(f'no menu {b}')
    r.shot(); r.click(b[2] - 130, b[3] - 37, least=2.5)
    if not [w for w in subprocess.check_output(['wmctrl', '-l'], text=True).splitlines() if 'Edit Object' in w]: return
    raise SystemExit('wrong menu item')
def paste(): r.click(*PASTE, least=1.5)
def walls():
    r.cue('wall1'); fill('gray')
    r.cue('wall2'); draw('Rectangle', 12, 9, 52, 27)
    r.cue('wall3'); fill('white')
    draw('Rectangle', 12.5, 9.5, 20, 26.5)
    draw('Rectangle', 20.5, 9.5, 51.5, 26.5)
def doors():
    r.cue('door1'); draw('Rectangle', 14.5, 9, 17.5, 9.5)
    draw('Rectangle', 20, 16.5, 20.5, 19.5)
    draw('Rectangle', 51.5, 16.5, 52, 19.5)
    r.cue('door2'); draw('Line', 14.5, 9, 14.5, 6); draw('Arc', 14.5, 6, 17.5, 9)
    draw('Line', 52, 19.5, 55, 19.5); draw('Arc', 52, 16.5, 55, 19.5)
def dims():
    r.cue('dim0'); r.click(197, 426); r.click(160, 468, least=.4); r.type('90'); r.key('Return')
    r.cue('dim1'); draw('Dim', 12, 29, 52, 29); draw('Dim', 10, 27, 10, 9); r.click(36, 426)
CX, CY = 32.9, 17.0          # where a paste lands
BX = [21.5, 27.5, 32.5, 38.5]
def beds():
    r.cue('bed1'); r.click(333, TAB['Furniture'], least=2); catcopy(154, 215); paste()
    r.cue('bed2'); menu('Format', FMT['Left'])
    r.cue('bed3'); carry(CX, CY, CX - 10.5, CY - 4)
    r.cue('bed4'); field('Width', "3'3")
    field('Left', "21'6"); field('Top', "9'6")
    r.cue('bed5'); r.click(*COPY, least=1)
    for x in BX[1:]: paste(); carry(CX, CY, x + 1.62, 12.83)
def row():
    r.cue('row1'); arrow(); r.drag(fx(21), fy(8.4), fx(42.5), fy(16.8)); r.click(*COPY, least=1); paste()
    r.cue('row2'); menu('Format', FMT['FlipV']); carry(38.95, 16.31, 29.17, 22.29)
PANEL = (52, 440, 343, 560)
def select(x, y):
    arrow()
    for i in range(4):
        a = r.settle(.3).crop(PANEL); m = mark(); r.click(fx(x), fy(y), least=2)
        if not same(a, r.last.crop(PANEL)): return
        back(m); print('click again')
    raise SystemExit('nothing selected')
def pre(): r.click(333, TAB['Furniture'], least=2); r.click(36, 426)
def furnace():
    r.cue('fur1'); r.click(314, TAB['Heating'], least=2); catcopy(154, 215); paste()
    carry(CX, CY, 15.0, 17.5); field('Width', "3'"); field('Height', "3'")
    r.cue('fur2'); r.click(314, TAB['Furniture'], least=2)
    for i in range(5): r.click(288, 371, least=.3)
    catcopy(79, 334); paste(); carry(CX, CY, 48.45, 11.67)
    r.cue('fur3'); field('Width', "6'"); field('Height', "6'")
def ducts():
    r.cue('duct1'); empty(); layer(184); fill('aqua')
    r.cue('duct2'); draw('Rectangle', 17, 17, 31.5, 18.5); select(24, 17.8); r.click(100, Y['Top'], least=.4); r.type("17'3"); r.key('Return')
    r.cue('duct3'); draw('Rectangle', 31.5, 17.5, 44.5, 18.5)
    r.cue('duct4'); draw('Rectangle', 25.5, 11, 26.5, 17.5); select(26, 14)
    field('Left', "25'8"); field('Width', "0'8")
    r.cue('duct5'); draw('Rectangle', 25.5, 10, 26.5, 11); draw('Line', 25.5, 10, 26.5, 11); draw('Line', 25.5, 11, 26.5, 10)
    r.cue('duct6'); arrow(); r.drag(fx(25), fy(8.4), fx(27), fy(17.9)); menu('Format', FMT['Group']); r.click(*COPY, least=1)
    paste(); carry(CX, CY, CX + 4, CY - 3.25)
    r.cue('duct7')
    for x in (26, 37): paste(); menu('Format', FMT['FlipV']); carry(CX, CY, CX + x - 33, CY + 5.25)
    r.cue('duct8'); draw('Rectangle', 44.5, 17.5, 45.5, 18.5); draw('Line', 44.5, 17.5, 45.5, 18.5); draw('Line', 44.5, 18.5, 45.5, 17.5)
def finish(): r.save()
def vis():
    menu('Format', (210, 149)); r.click(509, 377, least=.8); r.click(791, 483, least=1.5)
def lays():
    r.cue('lay1'); vis()
    r.cue('lay2'); r.move(fx(29), fy(13), least=.6); r.move(fx(47), fy(22), least=.6)
    r.cue('lay3'); vis()
def tit():
    r.cue('tit1'); r.click(170, 83, least=2); r.move(600, 300, least=.5); r.move(1000, 520, least=.5)
def save():
    r.cue('sav1'); r.key('ctrl+s', least=2.5); r.type('C:\\Drawings\\DEERCAMP'); r.key('Return', least=3)
    r.click(1268, 31, least=2.5)
    r.key('ctrl+o', least=2.5); r.type('C:\\Drawings\\DEERCAMP.dbp'); r.key('Return', least=7, most=15)
    print('TITLE', subprocess.check_output(['wmctrl', '-l'], text=True).replace('\n', ' | '))
def ends():
    r.cue('end1'); r.move(700, 300); r.cue('end2'); r.move(1000, 420)
if __name__ == '__main__':
    out = sys.argv[1]; r = R2(None if out == '-' else f'{W}/{out}')
    for s in sys.argv[2:]: globals()[s]()
    r.last = r.settle(); r.last.save(f'{W}/shots/end.png'); r.save()
