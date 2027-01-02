"""Drive Dress Shop 2 in DOSBox-X on :562 (run in the box). CLI: drv.py ITEM... ; ITEM: k:KEYSYM t:TEXT c:KEYCODE s:SECONDS p (print screen) snap:NAME"""
import os, sys, subprocess, time, io
from PIL import Image
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import ocr
W = os.path.expanduser('~/work/dress-shop-2'); SHOP = os.environ.get('SHOP', os.path.expanduser('~/oldcad-data')); J = 'oc-data-dress-shop-2'
os.environ['DISPLAY'] = ':562'
def sh(*a): return subprocess.run(a, capture_output=True).stdout
def resume(): sh(SHOP + '/tools/pause', '-r', J)
def pause(): sh(SHOP + '/tools/pause', J)
_win = None
def win():
    global _win
    if _win is None:
        _win = sh('xdotool', 'search', '--name', 'DOSBox').decode().split()[-1]
        sh('xdotool', 'windowfocus', _win)
    return _win
def grab():
    return Image.open(io.BytesIO(sh('import', '-window', win(), 'png:-'))).convert('RGB')
def key(k, wait=0.25):
    sh('xdotool', 'keydown', k); time.sleep(0.08); sh('xdotool', 'keyup', k); time.sleep(wait)
def typ(s):
    sh('xdotool', 'type', '--delay', '90', '--', s); time.sleep(0.3)
def screen():
    """-> (kind, text, image): kind 'text' (rows joined by newline) or 'gfx'"""
    im = grab()
    if im.size in ((720, 400), (640, 400)):
        return 'text', '\n'.join(ocr.text(im)), im
    return 'gfx', '', im
def settle(limit=40, quiet=0.7):
    """wait until the screen stops changing (a blinking cursor does not count)"""
    from PIL import ImageChops
    last = None; t0 = time.time(); since = time.time()
    while time.time() - t0 < limit:
        im = grab()
        d = last is None or last.size != im.size or sum(ImageChops.difference(last, im).convert('L').point(lambda v: v > 0 and 1).histogram()[1:]) > 300
        if d: last, since = im, time.time()
        elif time.time() - since >= quiet: break
        time.sleep(0.23)
def show():
    k, t, im = screen()
    print('---', k, im.size)
    if k == 'text': print('\n'.join(l for l in t.split('\n') if l.strip()))
    im.save(W + '/shots/now.png')
def run(items):
    for it in items:
        a, _, v = it.partition(':')
        if a == 'k': key(v)
        elif a == 'c': key(v)
        elif a == 't': typ(v)
        elif a == 's': time.sleep(float(v))
        elif a == 'p': settle(); show()
        elif a == 'snap': grab().save(W + '/shots/%s.png' % v)
if __name__ == '__main__':
    resume()
    try: run(sys.argv[1:]); settle(); show()
    finally: pause()
