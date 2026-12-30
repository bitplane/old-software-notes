"""What happens during each narrated line. See rec.py."""
import time


def c01(r):
    r.zoom(0, 116, 772)
    r.look()
    r.pause(5)
    r.click(258, 477, settle=40)


def c02(r):
    r.wide()
    r.look()


def c04(r):
    r.wide()
    r.click(607, 538, settle=8)
    r.pause(.8)
    r.press_key('ret', settle=20)


def c05(r):
    r.zoom(176, 20, 624)
    r.click(611, 72, settle=3)
    r.click(503, 173, settle=8)


def c06(r):
    r.zoom(0, 20, 640)
    r.pause(1.5)
    r.click(447, 373, settle=5)


def c07(r):
    r.pause(2.5)
    r.keys('end', 'shift-home', settle=6)
    r.pause(1.6)
    r.type('21')


def c08(r):
    r.zoom(176, 30, 624)
    r.click(373, 261, settle=5)
    r.keys('end', 'shift-home', settle=4)
    r.type('Market Vest')
    r.pause(.6)
    r.click(586, 121, settle=8)
    r.pause(1.0)
    r.press_key('ret', settle=8)


def c09(r):
    r.zoom(176, 30, 624)
    r.move(450, 97)


def c10(r):
    r.wide()
    r.click(616, 545, settle=20)
    r.zoom(0, 20, 660)
    r.click(636, 95, settle=5)
    r.click(520, 319, settle=15)


def c11(r):
    r.zoom(0, 140, 700)
    for x, y in ((234, 264), (435, 244), (636, 245), (436, 384), (637, 403)):
        r.click(x, y, settle=6)


def c12(r):
    r.zoom(0, 40, 420)
    r.move(128, 200)
    r.pause(2.5)
    r.move(128, 260)


def c13(r):
    r.wide()
    r.click(486, 120, settle=15)


def c11b(r):
    r.click(435, 244, settle=6)


def c14(r):
    r.zoom(176, 190, 624)
    r.click(339, 245, settle=8)
    r.keys('end', 'shift-home', settle=4)
    r.type('2')
    r.press_key('tab', settle=8)


def c15(r):
    r.zoom(176, 190, 624)
    r.move(560, 250)


def c16(r):
    r.wide()
    r.click(586, 120, settle=15)
    r.zoom(176, 170, 624)
    r.click(407, 257, settle=6)


def c16b(r):
    r.click(222, 293, settle=8)


def c17(r):
    r.zoom(176, 190, 624)
    r.click(568, 257, settle=6)
    r.keys('end', 'shift-home', settle=4)
    r.type('6.5')
    r.press_key('tab', settle=8)


def c17b(r):
    r.pause(.5)
    r.type('5.5')
    r.press_key('tab', settle=8)


def c18(r):
    r.zoom(176, 190, 624)
    r.move(520, 257)
    r.pause(2)
    r.move(790, 250)


def c19(r):
    r.wide()
    r.click(788, 480, settle=8)


def c19b(r):
    r.click(743, 465, settle=15)


def c20(r):
    r.wide()
    r.click(615, 545, settle=30)
    r.click(323, 247, settle=15)


def c21(r):
    r.wide()
    r.click(615, 545, settle=45)


def c20a(r):
    r.click(360, 545, settle=30)
    r.pause(8)
    time.sleep(20)
    r.look()


def c20b(r):
    r.click(295, 247, settle=20)


def c20c(r):
    r.click(615, 545, settle=30)
    time.sleep(15)
    r.look()
    r.click(615, 545, settle=30)
    time.sleep(30)
    r.look()


def c20d(r):
    r.click(323, 247, settle=20, via=(323, 165))
    time.sleep(25)
    r.look()


def c21b(r):
    r.click(615, 545, settle=30, via=(560, 500))
    time.sleep(45)
    r.look()


def c20e(r):
    r.click(346, 543, settle=20, via=(300, 500))
    time.sleep(40)
    r.look()


def c22(r):
    r.zoom(210, 172, 540)
    r.move(446, 214)
    r.pause(1.2)
    r.move(500, 460)


def c23(r):
    r.zoom(390, 172, 250)
    r.move(570, 290)
    r.pause(1.6)
    r.move(556, 292)


def c24(r):
    r.wide()
    r.click(365, 73, settle=25)
    r.zoom(176, 165, 620)


def c25(r):
    r.zoom(0, 20, 800)
    r.click(365, 73, settle=20)
    r.click(573, 101, settle=25)
    r.zoom(176, 160, 620)


def c26(r):
    r.wide()
    r.click(573, 101, settle=25)
    r.zoom(176, 160, 620)


def c27(r):
    r.wide()
    r.click(573, 101, settle=25)
    r.zoom(176, 160, 620)


def p01(r):                       # after a restart: start again, up to the saved measurements
    r.point(35, 478)
    for _ in range(2):
        r.m.send('mouse_button 1'); time.sleep(.08); r.m.send('mouse_button 0'); time.sleep(.12)
    time.sleep(35)
    r.keys('alt-spc', 'x', settle=8)
    r.click(258, 477, settle=20)
    r.click(607, 538, settle=8, via=(607, 490))
    r.press_key('ret', settle=20)
    time.sleep(10)
    r.look()


def p02(r):
    r.click(616, 545, settle=10, via=(560, 500))
    r.click(636, 95)
    r.click(520, 319, settle=8)
    for x, y in ((234, 264), (636, 245), (436, 384), (637, 403), (435, 244)):
        r.click(x, y)
    r.click(486, 120, settle=8)
    r.click(339, 245)
    r.keys('end', 'shift-home')
    r.type('2')
    r.press_key('tab')
    r.click(586, 120, settle=8)
    r.click(407, 257)
    r.click(222, 293)
    r.click(568, 257)
    r.keys('end', 'shift-home')
    r.type('6.5')
    r.press_key('tab')
    r.type('5.5')
    r.press_key('tab', settle=5)


def p03(r):
    r.click(615, 545, settle=20, via=(560, 500))
    r.click(323, 247, settle=15, via=(323, 165))
    r.click(615, 545, settle=25, via=(560, 500))
    for _ in range(3):
        r.click(573, 101, settle=10)


def c28(r):
    r.wide()
    r.click(427, 101, settle=20)


def c29(r):
    r.zoom(0, 80, 640)
    r.move(150, 390)
    r.pause(1)
    r.move(96, 440)
    r.pause(1.5)


def c30(r):
    r.wide()
    r.click(297, 101, settle=20)
    r.zoom(176, 160, 620)


CUES = {k: v for k, v in globals().items() if k[0] in 'cp' and k[1:3].isdigit()}
