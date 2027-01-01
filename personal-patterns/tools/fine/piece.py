"""Pattern pieces: the piece shown in a pattern window goes to the Drawing window by its Draw button."""
import sys, time
from drive import *
from PIL import Image

def load(mes):
    click(367, 400); time.sleep(1.2); type_(f'C:\\PP\\{mes}'); key('Return'); time.sleep(1.5)

def find_run():
    """a point in the middle of a long straight upright or level line on the canvas, away from any node square"""
    shot(f'{W}/canvas.png', crop='395x425+354+183')
    im = Image.open(f'{W}/canvas.png').convert('L')
    w, h = im.size
    px = im.load()
    def dark(x, y): return 0 <= x < w and 0 <= y < h and px[x, y] < 100
    best = []
    for vert in (True, False):
        for a in range(3, (w if vert else h) - 3):
            run = 0
            for b in range(0, (h if vert else w)):
                at = lambda o, b=b: dark(a + o, b) if vert else dark(b, a + o)
                if at(0) and not (at(-1) or at(-2) or at(-3) or at(1) or at(2) or at(3)): run += 1
                else:
                    if run >= 24:
                        m = b - run // 2
                        best.append((run, (354 + a, 183 + m) if vert else (354 + m, 183 + a)))
                    run = 0
    best.sort(reverse=True)
    thin = [(354 + x, 183 + y) for y in range(6, h - 6, 2) for x in range(6, w - 6) if dark(x, y)
            and sum(dark(x + i, y + j) for i in range(-5, 6) for j in range(-5, 6)) <= 13]
    return [p for _, p in best][:8] + thin[len(thin) // 2:][:6]

def canvas():
    xdo('mousemove', 306, 620); time.sleep(0.4)
    shot(f'{W}/canvas.png', crop='395x425+354+183')
    return Image.open(f'{W}/canvas.png').convert('L').tobytes()

def touch(pts, name):
    """add a node on a line and delete it again, so that the program offers to save the unchanged piece"""
    tool('addnode'); before = canvas()
    for px, py in pts:
        for dx, dy in ((0, 0), (1, 0), (0, 1), (-1, 0), (0, -1), (2, 0), (0, 2), (-2, 0), (0, -2)):
            tool('addnode'); click(px + dx, py + dy, wait=0.3)
            if canvas() != before:
                tool('delete'); click(px + dx, py + dy)
                return (px + dx, py + dy)
    raise SystemExit(f'{name}: Add Node hit nothing')

def to_drawing(name, draw_at, zoom_y=412, extra=None, add_zoom=None):
    click(*draw_at); time.sleep(1.0)
    if has('Drawing instructions'):
        for i in xdo('search', '--name', '^Drawing instructions$').split(): xdo('windowraise', i); xdo('windowactivate', i)
        time.sleep(0.5); click(464, 440); time.sleep(0.8)
    waitfor('Drawing'); time.sleep(0.5)
    click(500, 400, button=3); click(552, zoom_y); time.sleep(0.8)
    tool('pan'); xdo('mousemove', 551, 396); time.sleep(0.2); xdo('click', '--repeat', 2, '--delay', 90, 1); time.sleep(1.0)
    picture(name)
    if add_zoom:
        click(500, 400, button=3); click(552, add_zoom); time.sleep(0.8)
        tool('pan'); xdo('mousemove', 551, 396); time.sleep(0.2); xdo('click', '--repeat', 2, '--delay', 90, 1); time.sleep(1.0)
    pts = find_run()
    if not pts: raise SystemExit(f'{name}: no straight run to add a node on')
    x, y = touch(pts, name)
    save(name)
    print('ok', name, (x, y), flush=True)

SL = dict(fx=280, front=dict(basic=222, collar=241, vneck=259, round=279, asym=297, neckdart=315, armholedart=334, shoulderdart=353,
          underarmdart=371, waistunderarm=390, waistneck=408, waistshoulder=427, waistarmhole=446, shell=466, shirtwaist=484,
          kimono=503, princess=521, hiplength=540),
          back=dict(basic=219, collar=238, vneck=256, round=276, asym=293, shell=313, shirtwaist=331, kimono=349, hiplength=368, princess=388),
          sleeve=dict(basic=441, gathered=460, gatheredshort=479, bishop=498),
          skirt={'straight-front': 423, 'straight-back': 442, 'aline-front': 462, 'aline-back': 481, 'highwaist-front': 501, 'highwaist-back': 523})

def sloper(name, group, item, **kw):
    x = dict(front=280, back=430, sleeve=430, skirt=612)[group]
    click(x, SL[group][item]); time.sleep(1.0)
    to_drawing(name, (674, 384), **kw)
