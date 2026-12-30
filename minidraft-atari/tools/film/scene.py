# scene.py - what the mouse does during each narration line (run by film.py). Sizes are inches: one drawing unit each.
OX, OY = 216, 339                          # where the drawing's zero sits on the screen at Mag 2:1
def rshot(n):
    shot(n)
def S(x, y): return (OX + 2 * x, OY - 2 * y)
def go(x, y, t=None): move(*S(x, y), t)
def put_at(x, y, **kw): click(*S(x, y), **kw)

# hinge view: screen position of a drawing point while the magnifying glass view is up (measured in rehearsal)
ZM = 6
def Z(x, y): return (36 + ZM * x, 333 - ZM * y)

def c01():
    view('full'); sec(1.0); move(430, 230, 1.6); move(250, 300, 1.8)

def c02():
    sec(1.0); move(320, 120, 1.6); sec(1.2); move(150, 60, 1.4)

def c03():
    view('icons'); move(60, 30, 0.8)
    for n, hold in (('arch', .7), ('gears', .6), ('wires', .7), ('line', .5), ('circle', .5), ('box', .6), ('eye', .8)):
        if n == 'line': view('iconslow')
        move(18, {'gears': 70, 'wires': 104}.get(n, ICON.get(n)), 0.4); sec(hold - 0.3)

def c04():
    view('full'); sec(1.2)
    menu('Tools', 300, 107)                                   # Units
    view('units'); sec(0.4)
    field('2'); key('Tab'); key('Tab'); sec(0.8); field('6'); sec(0.8); click(377, 264)

def c05():
    view('full'); menu('Tools', 300, 155, 0.3); sec(0.4); menu('Tools', 300, 171, 0.3); move(300, 200)

def c06():
    menu('Tools', 300, 75)                                    # Set Origin
    sec(0.8); move(OX, OY, 1.6); sec(0.6); click(after=40); rclick(20)
    view('status'); move(OX + 60, OY - 40, 1.0); move(OX + 150, OY - 100, 1.3); move(OX + 96, OY, 1.0)

def c07():
    view('full'); sec(1.8); icon('box')
    view('mid'); sec(0.3); field('96'); key('Tab'); field('84'); sec(0.6); key('Return', 40)

def c08():
    view('work'); key('space', 30); move(*S(36, 30), 1.0); sec(0.5); go(0, 0, 1.6); sec(0.5); click(after=30); rclick(30)

def c09():
    sec(0.6); go(30, 66, 1.4); go(75, 30, 1.8); go(120, 60, 1.4)

def c10():
    view('full'); icon('polygon', 30); view('work'); key('space', 30)
    put_at(0, 84); go(24, 108, 0.7); view('workstatus'); put_at(48, 120); sec(0.8); put_at(96, 84)

def c11():
    sec(0.8); rclick(45); rclick(30); go(130, 90, 1.2)

def c12():
    view('full'); menu('Tools', 300, 123, 0.3)                # Attributes
    view('attr'); sec(0.3); field('5', (342, 211)); sec(0.5); click(422, 299)

def c13():
    view('work'); icon('polyline', 30); key('space', 30)
    put_at(-12, 78); put_at(48, 126); put_at(108, 78); rclick(20); rclick(25); go(120, 100, 0.8)

def c13b():
    icon('line', 30); key('space', 30); put_at(-12, 0); put_at(108, 0); rclick(20)

def c14():
    view('full'); menu('Tools', 300, 123, 0.2); view('attr'); field('1', (342, 211)); click(422, 299)
    view('full'); sec(0.3); icon('arch', 30)

def c15():
    view('library'); sec(0.3); move(246, 157, 0.7); sec(0.5); move(286, 157, 0.7); sec(0.5); move(246, 196, 0.6)
    sec(0.5); click(220, 157); sec(0.5); click(404, 290, after=40)

def c16():
    view('full'); menu('Tools', 300, 171, 0.3)                # snap off
    view('work'); sec(0.5); key('F4', 30); move(*S(70, 20), 0.9); go(33, 0, 1.5); sec(0.4); click(after=25); rclick(30)
    go(90, 30, 1.0)

def c17():
    view('full'); sec(1.6); icon('magnify', 30); drag(S(3, 52), S(93, -8)); sec(0.8); shot('zoomed')

def c18():
    menu('Tools', 300, 123, 0.2); view('attr'); click(341, 146); sec(0.4); click(422, 299)
    view('full'); icon('polygon', 30); key('space', 30); view('hinge')
    click(*Z(31, 46)); click(*Z(51, 44)); click(*Z(51, 42)); click(*Z(31, 40)); rclick(35); rclick(30)

def c19():
    view('hinge'); sec(1.0); key('F1', 30); drag(Z(30, 48), Z(53, 38)); sec(0.4); key('F3', 30); sec(0.4); key('F4', 30)
    shot('pasting'); view('full'); move(*Z(34, 26), 1.0)

def c20():
    sec(0.3); click(*Z(*PASTE_WRONG), after=30); rclick(20); sec(0.7); menu('Tools', 300, 27, 0.4); sec(0.6)
    key('F4', 30); move(*Z(*PASTE_RIGHT), 1.0); sec(0.4); click(after=25); rclick(30)

def c21():
    menu('Tools', 300, 91, 0.3)                               # Last view
    sec(0.8); menu('Tools', 300, 123, 0.2); view('attr'); click(213, 146); sec(0.5); click(422, 299)

def c22():
    view('full'); menu('Graphics', 210, 299, 0.4); view('mid'); field('8'); key('Tab'); field('6'); sec(0.5); rshot('d22'); key('Return', 30)
    view('work'); key('F4', 30); go(70, 80, 0.8); go(48, 101, 1.3); sec(0.4); click(after=25); rclick(30)

def c23():
    view('full'); icon('box'); view('mid'); field('8'); key('Tab'); field('6'); key('Return', 30)
    view('work'); key('space', 30); put_at(8, 6, after=30); put_at(80, 6, after=25); rclick(30)

def c24():
    view('full'); icon('ellipse'); view('mid'); field('9'); key('Tab'); field('5'); rshot('d24'); key('Return', 30)
    view('work'); key('space', 30); put_at(70, 132); put_at(88, 137); put_at(106, 142); rclick(30)

def c25():
    view('full'); menu('Tools', 300, 171, 0.2)                # snap on
    menu('Tools', 300, 123, 0.2); view('attr'); click(313, 247); click(333, 247); click(422, 299)
    view('full'); icon('line', 30); key('space', 30)
    put_at(0, -12); put_at(96, -12); put_at(-18, 0); put_at(-18, 84); put_at(120, 0); put_at(120, 120); rclick(30)

def c26():
    menu('Tools', 300, 171, 0.2)                              # snap off for the lettering
    menu('Tools', 300, 123, 0.2); view('attr'); click(313, 231); click(333, 231); click(422, 299)
    view('full'); icon('text'); view('textbox'); typ('8 FT', 6); sec(0.3)
    click(118, 234); click(372, 245)

def c27():
    field(SIZE_DIM, (375, 221)); rshot('d27'); click(551, 245); view('low'); key('space', 30); go(*TXT_8, 1.0); click(after=20); rclick(25)

def c28():
    view('full'); icon('text'); view('textbox'); field('7 FT', (300, 167)); field('90', (360, 205)); click(551, 245)
    view('work'); key('space', 30); go(*TXT_7, 0.9); click(after=20); rclick(20)

def c28b():
    view('full'); icon('text'); view('textbox'); field('10 FT', (300, 167)); click(551, 245)
    view('work'); key('space', 30); go(*TXT_10, 0.9); click(after=20); rclick(20)

def title_word(word, at, first=False):
    view('full'); icon('text'); view('textbox'); field(word, (300, 167))
    if first:
        field('0', (360, 205)); field(SIZE_TITLE, (375, 221)); click(315, 245)
    click(551, 245); view('workright'); key('space', 30); go(*at, 0.8); click(after=20); rclick(20)

def c29():
    title_word('SMOKEHOUSE', TITLE_1, True)

def c29b():
    title_word('FRONT', TITLE_2)

def c30():
    view('full'); icon('text'); view('textbox'); field('400 BRICK', (300, 167))
    field(SIZE_NOTE, (375, 221)); click(372, 245); click(551, 245)
    view('work'); key('space', 30); go(*NOTE_AT, 0.9); click(after=20); rclick(25)
    view('work'); go(48, 80, 0.8); go(48, 36, 0.8); go(*(NOTE_AT[0] + 20, NOTE_AT[1] + 4), 1.2)

def c31():
    view('full'); sec(0.6); menu('File', 87, 75)              # Save as
    view('mid'); sec(0.4); key('Escape'); typ('SMOKE.DBD', 9); sec(0.6); key('Return', 80)

def c32():
    view('full'); icon('eye', 90); move(420, 240, 1.2); sec(0.8)

def c33():
    menu('Tools', 300, 91, 0.2); sec(0.3); menu('File', 100, HARDCOPY_Y, 0.3); sec(2.0); view('print'); move(190, 122, 0.9); sec(0.6); move(190, 146, 0.5); rshot('d33')
    sec(0.8); move(*PRINT_CANCEL, 1.0); sec(0.5); click(after=40)

def c34():
    view('full'); move(560, 150, 1.0); sec(0.8); move(600, 370, 1.4); view('drawing')

# measured in rehearsal
PASTE_WRONG, PASTE_RIGHT = (30, 26), (30, 8)
SIZE_DIM, SIZE_TITLE, SIZE_NOTE = '60', '80', '70'
TXT_8, TXT_7, TXT_10 = (38, -25), (-22, 32), (133, 48)
TITLE_1, TITLE_2 = (128, 112), (128, 96)
NOTE_AT = (138, 30)
HARDCOPY_Y, PRINT_CANCEL = 123, (186, 329)

def ready():
    from PIL import Image
    for _ in range(200):
        shot('ready')
        im = Image.open(W + '/shots/ready.png').convert('L')
        if im.getpixel((10, 35)) < 128 or im.getpixel((8, 30)) < 128:    # the house icon
            if sum(1 for y in range(22, 52) for x in range(4, 33) if im.getpixel((x, y)) < 128) > 150: return
        time.sleep(1)
    sys.exit('MiniDraft never came up')

ready(); sec(4.0); home()
click(450, 200)                             # shuts the menu that the pointer's trip to the corner opens
if not REHEARSE: sec(1.0)
ORDER = ['%02d' % i for i in range(1, 35)]
ORDER.insert(13, '13b')
for n in ('28b', '29b'):
    ORDER.insert(ORDER.index(n[:2]) + 1, n)
for n in ORDER:
    cue(n, globals()['c' + n])
