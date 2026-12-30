"""Drive FelixCAD on hidden display :314 and log stills, pointer positions and timings."""
import ctypes as C, ctypes.util, json, math, os, subprocess, time
from PIL import Image, ImageChops

W = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
os.environ['DISPLAY'] = ':314'
FPS = 30
REHEARSE = bool(os.environ.get('REHEARSE'))
OUT = os.environ.get('OUT', W + '/take2')
os.makedirs(OUT + '/f', exist_ok=True)

x11 = C.CDLL(ctypes.util.find_library('X11') or 'libX11.so.6')
class XImage(C.Structure):
    _fields_ = [('width', C.c_int), ('height', C.c_int), ('xoffset', C.c_int), ('format', C.c_int),
                ('data', C.c_void_p), ('byte_order', C.c_int), ('bitmap_unit', C.c_int),
                ('bitmap_bit_order', C.c_int), ('bitmap_pad', C.c_int), ('depth', C.c_int),
                ('bytes_per_line', C.c_int), ('bits_per_pixel', C.c_int)]
x11.XOpenDisplay.restype = C.c_void_p
x11.XDefaultRootWindow.restype = C.c_ulong
x11.XDefaultRootWindow.argtypes = [C.c_void_p]
x11.XGetImage.restype = C.POINTER(XImage)
x11.XGetImage.argtypes = [C.c_void_p, C.c_ulong, C.c_int, C.c_int, C.c_uint, C.c_uint, C.c_ulong, C.c_int]
x11.XFree.argtypes = [C.c_void_p]
dpy = x11.XOpenDisplay(b':314')
root = x11.XDefaultRootWindow(dpy)

def grab():
    p = x11.XGetImage(dpy, root, 0, 0, 1280, 720, 0xFFFFFFFF, 2)
    im = p.contents
    raw = C.string_at(im.data, im.bytes_per_line * im.height)
    x11.XFree(im.data); x11.XFree(p)
    return Image.frombuffer('RGB', (1280, 720), raw, 'raw', 'BGRX', im.bytes_per_line, 1).copy()

def xdo(*a):
    subprocess.run(['xdotool', *map(str, a)], check=True, timeout=30)

events, beats, saved = [], [], {}
pos = [640, 500]
cam = [0, 0, 1280, 720]
beat = None

def add(im, n=1, ring=0, hold=False):
    if REHEARSE:
        return
    key = hash(im.tobytes())
    if key not in saved:
        saved[key] = len(saved)
        im.save('%s/f/%05d.png' % (OUT, saved[key]), compress_level=1)
    events.append({'f': saved[key], 'n': n, 'p': list(pos), 'ring': ring, 'hold': hold, 'cam': list(cam)})

def same(a, b):
    box = ImageChops.difference(a, b).getbbox()
    return box is None or (box[2] - box[0] <= 3 and box[3] - box[1] <= 18)

def settle(minwait=0.6, quiet=0.9, limit=40):
    t0 = time.time(); time.sleep(minwait)
    last = grab(); since = time.time()
    while time.time() - t0 < limit:
        time.sleep(0.15)
        now = grab()
        if not same(now, last):
            since = time.time()
        last = now
        if time.time() - since >= quiet:
            break
    return last

def names(pattern):
    r = subprocess.run(['xdotool', 'search', '--onlyvisible', '--name', pattern], capture_output=True, text=True, timeout=30)
    return r.stdout.split()

def waitwin(title, gone=False, limit=40):
    t0 = time.time()
    while time.time() - t0 < limit:
        if bool(names('^' + title)) != gone:
            im = settle(0.8, 1.2)
            add(im, 8, hold=True)
            return
        time.sleep(0.3)
    grab().save(W + '/sh/fail.png')
    raise SystemExit('window %s %s: not in time' % (title, 'gone' if gone else 'shown'))

def ease(t):
    return t * t * (3 - 2 * t)

def move(x, y, speed=1.0):
    x0, y0 = pos
    d = math.hypot(x - x0, y - y0)
    if d < 2:
        return
    dur = min(1.15, max(0.3, 0.28 + d / 1100)) * speed
    n = 1 if REHEARSE else max(5, int(dur * FPS))
    for k in range(1, n + 1):
        t = ease(k / n)
        pos[0] = round(x0 + (x - x0) * t); pos[1] = round(y0 + (y - y0) * t)
        xdo('mousemove', pos[0], pos[1])
        if not REHEARSE:
            time.sleep(0.07)
            add(grab(), 1)

def click(x, y, button=1, after=0.7, hold=True):
    move(x, y)
    time.sleep(0.15)
    add(grab(), 4)
    xdo('mousedown', button); time.sleep(0.12); xdo('mouseup', button)
    im = settle(after)
    add(im, 10, ring=1, hold=hold)

def dclick(x, y):
    move(x, y)
    add(grab(), 4)
    xdo('click', '--repeat', 2, '--delay', 120, 1)
    add(settle(1.0, 1.2), 12, ring=1, hold=True)

def drag(x, y, x2, y2):
    move(x, y); time.sleep(0.3); xdo('mousedown', 1); time.sleep(0.4)
    add(grab(), 5, ring=1)
    n = 6 if REHEARSE else 18
    for k in range(1, n + 1):
        t = ease(k / n)
        pos[0] = round(x + (x2 - x) * t); pos[1] = round(y + (y2 - y) * t)
        xdo('mousemove', pos[0], pos[1]); time.sleep(0.12)
        add(grab(), 2)
    time.sleep(0.3); xdo('mouseup', 1)
    add(settle(1.5, 1.5), 8, hold=True)

def typ(s, enter=True, after=0.6, per=3):
    for ch in s:
        xdo('type', '--delay', 10, '--', ch)
        if not REHEARSE:
            time.sleep(0.09)
            add(grab(), per)
    add(settle(0.3, 0.5), 5)
    if enter:
        key('Return', after=after)

def key(k, after=0.6, n=8):
    xdo('key', k)
    add(settle(after), n, hold=True)

def keys(k):
    xdo('key', k); time.sleep(0.4); add(grab(), 5)

def camera(x, y, w, h=None):
    h = h or w * 9 / 16
    cam[:] = [max(0, min(x, 1280 - w)), max(0, min(y, 720 - h)), w, h]
    if events:
        events.append(dict(events[-1], n=1, cam=list(cam), ring=0, hold=False))

def full():
    camera(0, 0, 1280)

def wait(sec):
    add(settle(0.3, 0.6), int(sec * FPS), hold=True)

lines = dict(l.rstrip('\n').split('|', 1) for l in open(W + '/tools/script.txt') if '|' in l)

def say(bid, fn, tail=0.35):
    """One narration line and what the mouse does while it is spoken."""
    global beat
    beat = bid
    start = len(events)
    t0 = time.time()
    fn()
    if REHEARSE:
        time.sleep(0.5)
        grab().save('%s/sh/r_%s.png' % (W, bid))
    else:
        beats.append({'id': bid, 'start': start, 'end': len(events)})
        json.dump({'events': events, 'beats': beats}, open(OUT + '/events.json', 'w'))
    print(bid, 'done %.0fs' % (time.time() - t0), flush=True)

def clean(name):
    """A still without crosshair, for opening and closing; not part of the recording."""
    xdo('type', '--delay', 30, '--', 'REDRAW'); xdo('key', 'Return')
    settle(1.5, 1.5).save('%s/%s.png' % (OUT, name))
