# one function per spoken line; positions are pixels of the 640x400 Atari screen.
# cam(x, y, width[, seconds]) notes where the film's camera looks from this moment on (used by cut.py).
TOOL = {'atlas': 88, 'scissors': 123, 'full': 158, 'centre': 193, 'grid': 228, 'calc': 333}
FULL = (320, 200, 711)
def cam(x, y, w, sec=1.4): marks.append((s.q(), x, y, w, sec))
def w(t): s.wait(t)
def icon(n): s.c(38, TOOL[n]); w(.3)
def info():
    return subprocess.run(["import", "-window", "root", "-crop", "100x14+18+53", "+repage", "-depth", "8", "gray:-"], env=s.env, capture_output=True, check=True).stdout
def wait_ok(show=1.5):
    """the line under the title says o.k. when the map is done; the long middle is marked so the edit can run it fast"""
    w(show); a = s.q(); ok = (W / "scripts/ok.raw").read_bytes(); n = 0
    while n < 2:
        w(.5); n = n + 1 if info() == ok else 0
        if (s.v - a) / HZ > 400: raise RuntimeError("map never finished")
    b = s.q() - int(1.0 * HZ)
    if b > a: fast.append((a, b))
    print("  computed in %.0f s" % ((s.v - a) / HZ + show), flush=True)
def calc(show=1.5): icon('calc'); s.move(600, 345, .5); wait_ok(show)
def cut(a, b):
    s.held(*a, .9); s.move(*b, 1.2); w(.3); s.click(1, 40); w(.4)
def c03():
    cam(200, 128, 480, .1); w(.4); s.move(120, 160, 1.0); w(.8); s.move(250, 182, 1.6); w(2.0); cam(320, 200, 690, 2.0); s.move(400, 250, 1.4); w(2.5); s.move(300, 120, 1.2)
def c04():
    cam(200, 130, 500, 1.0); s.move(175, 148, 1.0); w(1.6); s.move(195, 203, .8); w(.6)
    cam(320, 150, 560); s.menu('parameter', 262, 219, .9); cam(320, 198, 420); w(.8); s.c(268, 217); w(.3); s.key("Escape"); s.type("540", 14); s.key("Tab"); s.key("Escape"); s.type("310", 14); w(1.0); s.c(343, 247); w(.5)
def c05():
    cam(250, 140, 560, 1.0); s.menu('datei', 120, 43, .9); w(.6); cam(320, 212, 670, 1.5); w(1.0); s.move(320, 225, 1.0)
def c06():
    cam(300, 140, 540, 1.0); s.menu('parameter', 275, 171, .7); cam(320, 196, 670); w(1.2); s.move(130, 180, .9); w(.8); s.c(220, 314); w(.6)
    for y in (199, 215, 231): s.c(43, y); w(.6)
    s.c(487, 349); w(.6)
def c07():
    cam(320, 150, 600, 1.0); s.menu('parameter', 278, 91, .7); cam(322, 202, 470, 1.0); w(1.0); s.c(275, 248); w(.8); s.c(195, 173); w(.8); s.c(352, 291); w(.4)
def c08():
    cam(320, 215, 690, 1.0); w(.6); s.move(130, 300, 1.0); cam(230, 250, 520, 1.2); s.move(40, 333, 1.0); w(.6); calc(2.0)
def c09():
    cam(320, 215, 660, 1.0); w(.4); s.move(380, 170, 1.0); w(2.0); cam(322, 162, 330, 2.2); s.move(347, 150, .9); w(1.2); s.move(322, 170, .9); w(1.6)
def c10():
    cam(230, 170, 560, 1.0); icon('scissors'); w(1.0); cam(270, 150, 400, 1.6); cut((296, 122), (356, 162)); cam(320, 215, 680, 1.5); calc(); cam(330, 222, 560, 2.0); w(.4)
def c11():
    w(.5); s.move(330, 190, .8); s.move(440, 250, 1.2); w(1.5); cam(230, 190, 520); icon('scissors'); cam(250, 215, 380, 1.4); cut((206, 185), (266, 256)); cam(320, 215, 660, 1.5); calc(); cam(326, 228, 540, 2.0); w(.4)
def c12():
    cam(326, 200, 470, 2.0); w(.6); s.move(352, 130, 1.0); w(.8); s.move(318, 122, .7); s.move(362, 142, 1.0); w(.8); s.move(285, 250, 1.1); w(1.2); s.move(362, 112, 1.2); w(.8)
def c13():
    cam(320, 140, 560, 1.0); s.menu('parameter', 270, 107, .8); cam(321, 198, 560); w(1.6); s.move(150, 122, .9); w(1.2); s.c(100, 169); w(.6); s.c(252, 169); w(.3); cam(260, 165, 420, 1.2); s.key("Escape"); s.type("55", 22); w(.3); s.key("Tab"); s.key("Escape"); s.type("20", 22); w(2.8)
    cam(321, 198, 560, 1.2); s.c(330, 129); w(1.2); s.c(397, 324); w(.6); cam(320, 215, 660, 1.2); calc()
def c14():
    cam(327, 140, 340, 1.8); w(.6); s.move(245, 92, 1.0); w(.2); s.move(415, 92, 1.8); w(.4); s.move(344, 82, .9); w(.6)
def c15():
    cam(230, 150, 520, 1.0); icon('scissors'); w(.4); s.move(328, 87, 1.4); cam(195, 108, 390, 1.6); w(5.0); s.shot("read_malin")
def c16():
    w(.3); s.move(363, 97, 1.5); w(2.4); s.shot("read_antrim"); s.move(373, 93, 1.0); w(3.0); s.shot("read_rathlin")
def c17():
    cam(330, 130, 460, 1.0); cut((280, 78), (408, 142)); cam(320, 215, 660, 1.2); calc(); cam(325, 222, 540, 1.6)
def c18():
    w(.4); s.shot("north"); cam(325, 205, 500, 2.0); s.move(105, 154, 1.0); w(.4); s.move(550, 154, 2.6); w(.5); s.move(437, 170, .9); cam(350, 180, 390, 2.5); w(1.6); s.move(268, 145, 1.4); cam(290, 172, 340, 2.0); w(2.5); s.move(200, 250, 1.2); cam(325, 215, 540, 2.0); w(1.0)
def c19():
    cam(300, 180, 640, 1.2); w(.5); s.menu('datei', 140, 107, .8); cam(320, 195, 660, 1.0); w(1.6); cam(320, 140, 440, 1.2); s.key("Escape"); s.type("NORD.MAP", 18); w(1.6); s.key("Return"); w(1.0); cam(320, 205, 650, 1.6); w(.6); s.move(320, 38, 1.0); cam(320, 120, 500, 2.0); w(3.0)
def c20():
    cam(320, 215, 690, 1.0); w(.5); icon('centre'); w(1.2); cam(290, 185, 480, 1.4); s.held(272, 150, 1.2); w(1.0); cam(320, 195, 690, 1.0); icon('atlas'); w(.6); cam(320, 198, 650); w(1.0); s.c(148, 297); w(1.6); s.c(383, 343); w(.6)
    icon('full'); w(1.8); icon('calc'); s.move(600, 345, .5)
def c21():
    cam(325, 222, 620, 3.0); wait_ok(2.0); s.shot("globe2")
def c22():
    cam(325, 223, 430, 2.0); w(.4); s.move(326, 157, 1.0); w(1.0); cam(322, 190, 340, 2.0); s.move(322, 231, 1.0); w(1.2); s.move(262, 192, 1.0); w(.5); s.move(266, 160, .8); w(1.0); s.move(235, 215, 1.2); cam(325, 223, 430, 2.0); w(1.5)
def c23():
    cam(320, 200, 690, 1.0); w(.4); s.c(27, 38); w(1.0); cam(260, 150, 560, 1.0); s.menu('datei', 120, 59, .8); cam(320, 200, 650); w(2.2); s.move(345, 270, 1.0); w(1.2); s.shot("sel_load"); s.key("Escape"); s.type("NORD.MAP", 14); w(1.0); s.key("Return"); w(1.0); cam(320, 215, 660, 1.5); w(1.0); calc()
def c24():
    cam(325, 222, 540, 2.0); w(.4); s.move(268, 145, 1.0); cam(315, 200, 440, 2.0); w(1.8); s.move(600, 330, 1.2); cam(325, 225, 520, 2.5); w(2.0); s.shot("end")
