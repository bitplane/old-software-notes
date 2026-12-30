# pick entry n (0 = "Main Menu") of the pop-up that opened at the pointer
ORG = [None]
def opened(): ORG[0] = s.pos()
def pick(n, wait=0.8, sec=0.45, dx=50):
    x, y = s.pos()
    s.wait(0.25); s.move(min(x + dx, 635), y + 15 + 16 * n, sec); s.wait(0.2); s.click(); s.wait(wait)
def P(x, y): return (320 + x, 200 - y)
def at(x, y, sec=None, wait=0.35): s.c(*P(x, y), sec=sec); s.wait(wait)
def park(x, y): s.move(*P(x, y), sec=0.5)
OUT = [(-90,20),(-70,20),(-70,40),(-50,40),(-50,20),(220,20),(220,-20),(200,-20),(200,-90),(180,-90),(180,-60),(160,-60),(160,-90),(130,-90),(130,-20),(-50,-20),(-50,-40),(-70,-40),(-70,-20),(-90,-20),(-90,20)]
import numpy as np, subprocess
from PIL import Image
def find():
    f = str(W / 'shots/now.png')
    subprocess.run(['import', '-window', 'root', f], env=s.env, check=True)
    a = (np.array(Image.open(f).convert('L')) > 128).astype(np.int8)
    t = (np.array(Image.open(W / 'shots/tpl.png').convert('L')) > 128).astype(np.int8)
    v = np.lib.stride_tricks.sliding_window_view(a, t.shape)
    m = (v != t).mean(axis=(2, 3)); m = np.minimum(m, 1 - m)
    y, x = np.unravel_index(m.argmin(), m.shape); return int(x), int(y), float(m[y, x])
def pick(n, wait=0.8, sec=0.4):
    s.wait(0.3); x, y, sc = find()
    if sc > 0.1: raise RuntimeError(f'no pop-up {sc} (entry {n})')
    s.move(min(x + 25, 637), y + 7 + 16 * n, sec); s.wait(0.2); s.click(); s.wait(wait)

# ---- the drawing, step by step ----
def tool(n, m='tools', x=145, wait=0.9): s.menu(m, x, n); s.wait(wait)
def extras(n, wait=1.0): tool(n, 'extras', 340, wait)
def redraw(): extras(127, 1.0)
def fil(a, b, r, sec=None): at(*a, sec=sec, wait=0.2); at(*b, sec=sec, wait=0.25); s.enter(r); s.wait(0.6)
FIL = [  # (first line, second line, radius): the arc runs counter-clockwise from the first to the second
  ((220,0),(140,20),'12'), ((210,-20),(220,0),'12'), ((190,-90),(200,-50),'10'), ((130,-50),(150,-90),'10'),
  ((-60,40),(-70,30),'8'), ((-50,30),(-60,40),'8'), ((-70,-30),(-60,-40),'8'), ((-60,-40),(-50,-30),'8')]
def d_setup():
    tool(79, 'display', 400, 0.6)
    tool(47, 'setup', 260); pick(1); pick(2); pick(0)
def d_thick():
    tool(31, 'setup', 260); pick(7); s.enter('3'); s.wait(0.6)
def d_circles():
    tool(95); pick(2); at(-160,0); s.enter('72.8', 14); s.wait(0.8)
    pick(2); at(-160,0); s.enter('40', 14); s.wait(0.8); pick(0)
def d_outline():
    tool(31); pick(2)
    for p in OUT: at(*p, sec=0.45, wait=0.2)
    s.click(3); s.wait(0.9); pick(0)
def d_fillets(k=0, j=8):
    tool(143)
    for a, b, r in FIL[k:j]: fil(a, b, r)
    s.click(3); s.wait(0.8)
def window(a, b): at(*a, wait=0.5); s.move(*P(*b), sec=1.0); s.wait(0.3); s.click(); s.wait(1.0)
def d_hatchset():
    tool(203); pick(3); s.enter('8'); s.wait(0.8)
def capwin(sec=0.4):
    s.wait(0.5); x, y = s.pos(); s.move(x + 30, y + 10, sec); s.wait(0.2); s.click(); s.wait(0.8)
def hatch(a, b):
    pick(1); capwin(); window(a, b)
def dimmenu(y, wait=0.8):
    s.move(195, 40); s.move(195, 8, 0.22); s.wait(0.5); s.move(195, y, 0.4); s.wait(0.2); s.click(); s.wait(wait)
def hdim(a, b, place, y=47, sec=0.6):
    dimmenu(y); at(*a, sec=sec, wait=0.5); at(*b, sec=sec, wait=0.5); at(*place, sec=sec, wait=1.5)
def vdim(a, b, place): hdim(a, b, place, 79)
def diam(on, line, num):
    dimmenu(127); at(*on, wait=0.6); at(*line, wait=0.6); at(*num, wait=1.5)
def dimexit():
    s.move(362, 40); s.move(362, 8, 0.22); s.wait(0.5); s.move(362, 31, 0.3); s.wait(0.2); s.click(); s.wait(1.2)
def layer(n): tool(63, 'setup', 260, 1.0); pick(n, 1.0)
def wait_popup(limit=90):
    end = s.now() + limit
    while s.now() < end:
        x, y, sc = find()
        if sc < 0.1: return
        s.wait(0.5)
    raise RuntimeError('no pop-up came back')
def park(x, y, sec=0.7): s.move(*P(x, y), sec=sec)
