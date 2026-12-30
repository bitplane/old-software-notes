import math
def P(c, r, deg): return (round(291 + c * math.cos(math.radians(deg))), round((188 - r * math.sin(math.radians(deg))) / 2) * 2)
def park(): s.move(600, 340, .6)
def bricks(a, b, sec=1.6):
    s.c(*a); s.wait(.3); s.move(*b, sec); s.wait(.3); s.click(); s.wait(1.0); s.click(3); s.wait(.4)
def box(a, b, sec=.8): s.c(*a); s.wait(.15); s.move(*b, sec); s.wait(.25); s.click(); s.wait(.4)
def line(a, b, sec=.5): s.c(*a); s.wait(.08); s.move(*b, sec); s.click(); s.wait(.2)
def leave(): s.wait(.2); s.click(3); s.wait(.5)
def fill(): s.menu('meas', 3)
def blank(): s.menu('config', 7)
def panel(x, y): s.move(x, y); s.wait(.2); s.click(1, 40); s.wait(.8)
def text(t, x, y, change=None):
    s.menu('meas', 10); s.wait(.6)
    if change:
        s.enter('y'); s.wait(.3)
        for v in change: s.enter(v); s.wait(.3)
    else: s.enter('n')
    s.wait(.3); s.type(t, 6); s.wait(.3); s.key('Return'); s.wait(.4); s.move(x, y, 1.0); s.wait(.3); s.click(); s.wait(.7); s.key('Return'); s.wait(.6)
def c02(): s.wait(.5); s.move(300, 200, 1.0); s.wait(1); s.move(110, 384, 1.0)
def c03(): s.menu('grid', 3); s.wait(2.5)
def c04(): s.menu('meas', 8); s.wait(.6); bricks((75, 188), (507, 90))
def c05(): fill(); s.wait(1.0); blank(); s.wait(.3); s.move(424, 384, .7)
def c06(): s.menu('draw', 2); s.wait(.4); box((291, 188), (390, 100), 1.8); leave()
def c07():
    fill(); blank(); s.menu('draw', 2); s.wait(.3); box((291, 188), (390, 100), 1.0); box((291, 188), (363, 124), 1.0); leave()
def c08():
    fill(); blank(); s.menu('draw', 0); s.wait(.3); box((183, 190), (399, 282), 1.2); leave(); fill(); blank()
    s.menu('meas', 8); s.wait(.4); bricks((75, 350), (507, 188))
def c09(): fill(); blank(); s.menu('draw', 0); s.wait(.3); box((219, 188), (363, 350), 2.0); s.wait(1.2); leave(); fill(); blank()
def c10():
    s.menu('draw', 3); s.wait(.3); s.pace = .7
    for d in range(18, 180, 18): line(P(72, 64.4, d), P(99, 88.4, d), .3)
    s.pace = 1.0; leave()
def c11():
    s.menu('draw', 3); s.wait(.3); s.pace = .7
    for x, top in ((243, 140), (267, 128), (291, 126), (315, 128), (339, 140)): line((x, top), (x, 342), .6)
    line((221, 342), (361, 342), .6); s.pace = 1.0; leave()
def c12():
    s.menu('meas', 4); s.wait(.9); panel(595, 78); fill(); s.menu('draw', 0); s.wait(.3)
    box((219, 204), (327, 212)); box((219, 298), (327, 306)); leave()
    s.menu('draw', 1); s.wait(.3); box((345, 258), (351, 258), .4); leave()
def c13():
    s.menu('meas', 4); s.wait(.6); panel(595, 116); s.menu('draw', 0); s.wait(.3); box((63, 76), (519, 90), 1.6); leave(); fill()
def c14(): s.menu('draw', 3); s.wait(.3); line((39, 350), (543, 350), 1.4); leave()
def c15(): text('ORCHARD WALL', 75, 46, ['1', '0', '13'])
def c16():
    s.menu('draw', 3); s.wait(.3); s.pace = .7
    line((75, 62), (507, 62), 1.2); line((75, 56), (75, 68), .3); line((507, 56), (507, 68), .3); s.pace = 1.0; leave()
    text('12 FT', 342, 46)
    s.menu('draw', 3); s.wait(.3); s.pace = .7
    line((45, 90), (45, 350), 1.0); line((39, 90), (51, 90), .3); leave(); s.pace = 1.0
    text('8 FT', 26, 240, ['1', '900', '13'])
def c17(): s.menu('config', 0); s.wait(1.5); panel(590, 56); s.wait(.6); park()
def c18():
    s.menu('mat', 2); s.wait(1.4); s.enter('common', 9); s.wait(1.2); s.enter('Double', 9); s.wait(1.2); s.enter('28.00', 10); s.wait(.8)
def c19():
    box((75, 350), (219, 90), 1.4); s.wait(.6); box((363, 350), (507, 90), 1.4); s.wait(.6); box((219, 188), (363, 90), 1.4); s.wait(.8); leave()
def c20(): s.menu('mat', 21); s.wait(1.0); s.enter('scr', 10); s.wait(.5); s.move(300, 240, 1.0)
def c21(): s.wait(.3); s.click(3); s.wait(1.2); s.menu('config', 1); s.wait(1.2); panel(590, 56); park()
def c22():
    s.menu('config', 2); s.wait(2.0); s.c(392, 194); s.wait(1.2); s.type('WALL.TEX', 14); s.wait(1.2); s.key('Return'); s.wait(1.5); park()
def c23(): s.wait(1)
