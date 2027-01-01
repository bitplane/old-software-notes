"""Helpers to drive the Deluxe demo on display :483 (run in the box)."""
import os, subprocess, time
W = os.path.expanduser('~/work/personal-patterns')
ENV = dict(os.environ, DISPLAY=':483')
def xdo(*a):
    return subprocess.run(['xdotool', *map(str, a)], env=ENV, capture_output=True, text=True).stdout
def shot(name, crop=None):
    out = f'{W}/shots/{name}.png' if '/' not in name else name
    cmd = ['import', '-window', 'root']
    if crop: cmd += ['-crop', crop, '+repage']
    subprocess.run(cmd + [out], env=ENV, check=True)
    return out
def click(x, y, button=1, wait=0.6):
    xdo('mousemove', x, y); time.sleep(0.15)
    xdo('mousedown', button); time.sleep(0.08); xdo('mouseup', button); time.sleep(wait)
def key(*ks):
    for k in ks:
        xdo('key', k); time.sleep(0.25)
def type_(t):
    xdo('type', '--delay', 40, t); time.sleep(0.4)
def titles():
    out = []
    for i in xdo('search', '--onlyvisible', '--name', '.').split():
        out.append(xdo('getwindowname', i).strip())
    return out
def has(name):
    return any(name == t for t in titles())
def waitfor(name, t=15):
    end = time.time() + t
    while time.time() < end:
        if has(name): return True
        time.sleep(0.4)
    raise SystemExit(f'no window {name!r}: {titles()}')
def drag(points, button=1, step=4, pause=0.02):
    """press at points[0], move through the others in steps, release."""
    x, y = points[0]
    xdo('mousemove', x, y); time.sleep(0.2); xdo('mousedown', button); time.sleep(0.1)
    for nx, ny in points[1:]:
        n = max(1, int(max(abs(nx - x), abs(ny - y)) // step))
        for i in range(1, n + 1):
            xdo('mousemove', round(x + (nx - x) * i / n), round(y + (ny - y) * i / n)); time.sleep(pause)
        x, y = nx, ny
    time.sleep(0.15); xdo('mouseup', button); time.sleep(0.5)

# ---- the Drawing window (positions at 1024x768, checked 1 January 2027)
TOOL = dict(select=178, draw=201, line=224, delete=246, pan=269, addnode=292, separate=315, rotate=337, measure=360, undo=404)
def tool(n):
    click(306, TOOL[n], wait=0.5)
def P(x, y, s=15, o=(574, 396)):
    """screen point for drawing inches (x, y) in an empty drawing, y down, 15 % zoom"""
    return (round(o[0] + s * x), round(o[1] + s * y))
def line(a, b):
    drag([P(*a), P(*b)], step=20)
def stroke(pts):
    drag([P(*p) for p in pts], step=6, pause=0.015)
def open_empty():
    click(675, 278); waitfor('Drawing instructions'); click(464, 440); waitfor('Drawing'); time.sleep(0.6)
def picture(name):
    xdo('mousemove', 306, 620); time.sleep(0.5)
    shot(f'{W}/out/{name}.png', crop='410x442+339+167')
def save(name, sub='fine'):
    """Close, answer Yes, type the name.  The file must appear."""
    f = f'{W}/wine/drive_c/PP/{sub}/{name}.ptn'
    click(306, 570)
    waitfor('Pattern changed'); key('Return'); waitfor('Select a file.'); time.sleep(0.7)
    type_(f'C:\\PP\\{sub}\\{name}.ptn'); key('Return')
    for _ in range(30):
        time.sleep(0.4)
        if os.path.exists(f) and not has('Select a file.') and not has('Drawing'): return
    raise SystemExit(f'{name} not saved: {titles()}')
