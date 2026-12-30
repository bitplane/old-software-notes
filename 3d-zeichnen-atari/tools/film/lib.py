def boot(): s.move(263, 214, 0.8); s.click(); s.wait(1); s.key("Return"); s.wait(6)
def shot(n): s.shot(n)
def load(name):
    s.menu("files", 80, 31); s.wait(1.5); s.enter(name, 4); s.wait(3)
# ---- the drawing ----
F = [(100,110,2),(100,110,20),(88,110,20),(100,110,34),(112,110,20),(100,110,20)]
R = [(100,20,2),(100,20,44),(82,20,62),(118,20,62),(100,20,44)]
SHORE = [(5,130,2),(195,130,2)]
DOCK = [(130,130,2),(152,130,2),(152,180,2),(130,180,2),(130,130,2)]
HOUSE = [(20,60,2),(55,60,2),(55,100,2),(20,100,2),(20,60,2)]
ROOF = [[(20,100,24),(37,100,36),(55,100,24)],[(20,60,24),(37,60,36),(55,60,24)],[(37,60,36),(37,100,36)]]
LEDGE = [(40,165,2),(46,155,7),(53,160,2),(60,150,8),(68,158,3),(72,168,6),(62,176,2),(52,170,9),(40,165,2)]
cur = [None, None, None]
def shift(k): s.xdo("keydown", "Shift_L"); s.waitv(3); s.key(k); s.xdo("keyup", "Shift_L"); s.waitv(3)
def plus(): shift("equal")
def star(): shift("8")
def point(p, look=0.25, after=0.55, sec=None):
    x, y, z = p
    if x != cur[0] or y != cur[1]:
        s.move(x, y + 19, sec); s.waitv(4)
        if x != cur[0]: s.click(1, 10)
        if y != cur[1]: s.click(3, 10)
    if z != cur[2]:
        s.move(320 + z, y + 19, sec); s.waitv(4); s.click(1, 10)
    cur[:] = p; s.wait(look); plus(); s.wait(after)
def line(pts, end=True, **kw):
    for p in pts: point(p, **kw)
    if end: s.wait(0.2); star(); s.wait(0.6)
def raise_(n, dz, slow=0.0):
    s.key("h"); s.wait(1.2 + slow); s.type(str(n), 12); s.wait(0.5); s.key("Return"); s.wait(1.0 + slow); s.type(str(dz), 14); s.wait(0.6); s.key("Return"); s.wait(2.0); star(); s.wait(0.8)
def files(y, name, look=1.0, gap=8):
    s.menu("files", 80, y); s.wait(look); s.enter(name, gap); s.wait(3)
def opt(y, wait=2.0): s.menu("options", 190, y); s.wait(wait)
def k(c, wait=0.9, n=1):
    for i in range(n):
        if c.isupper(): shift(c.lower())
        else: s.key(c)
        s.wait(wait)
