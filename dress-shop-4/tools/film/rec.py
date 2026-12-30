#!/usr/bin/env python3
"""rec.py CUE... : play cues in the running guest and save a still for every change of the screen.
Each cue writes log/CUE.json (what the pointer and the camera do) and stills/CUE-nn.png.  cues.py holds the cues."""
import json, os, sys, time
from PIL import Image, ImageChops, ImageDraw
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import ds4
import pointer
from cues import CUES

W = ds4.WORK
ST, LOG = W + '/stills' + os.environ.get('DS4REC', ''), W + '/log' + os.environ.get('DS4REC', '')
PARK = (640, 578)


class Rec:
    def __init__(s, cue, m):
        s.cue, s.m, s.n, s.ev = cue, m, 0, []

    def dump(s, path):
        if os.path.exists(path):
            os.remove(path)
        s.m.send('screendump %s -f png' % path)
        for _ in range(200):
            try:
                im = Image.open(path).convert('RGB')
                im.load()
                return im
            except Exception:
                time.sleep(.1)
        raise SystemExit('no screendump')

    def grab(s):
        cmp = s.dump(W + '/stills/.probe.png').crop((0, 0, 800, 562))
        ImageDraw.Draw(cmp).rectangle((690, 20, 775, 135), fill=0)    # the bobbing question mark
        return cmp

    def settled(s, minimum):
        time.sleep(minimum)
        prev, same, end = None, 0, time.time() + 120
        while time.time() < end:
            cmp = s.grab()
            if prev is not None and ImageChops.difference(prev, cmp).getbbox() is None:
                same += 1
                if same >= 2:
                    return
            else:
                same = 0
            prev = cmp
            time.sleep(1.2)
        print('never settled')

    def state(s):
        name = '%s-%02d.png' % (s.cue, s.n)
        s.n += 1
        s.dump(ST + '/' + name)
        s.ev.append(['state', name])

    def rel(s, dx, dy):
        while dx or dy:
            a, b = max(-60, min(60, dx)), max(-60, min(60, dy))
            s.m.send('mouse_move %d %d' % (a, b))
            time.sleep(.5)
            dx, dy = dx - a, dy - b
        time.sleep(1.5)

    def where(s):
        """the arrow's place, once two looks agree; None if no arrow shows"""
        last = 'none yet'
        for _ in range(12):
            found = pointer.find(s.dump(W + '/stills/.probe.png'))
            p = found[0] if len(found) == 1 else None
            if p == last:
                return p
            last = p
            time.sleep(1.5)
        return last

    def goto(s, x, y):
        sent = False
        for _ in range(14):
            p = s.where()
            if p == (x, y):
                return True
            if p is None:
                if sent:        # most likely a hand or a text cursor over the target
                    return False
                for _ in range(8):
                    s.m.send('mouse_move -127 -127')
                    time.sleep(.5)
                time.sleep(2)
                s.rel(x, y)
                sent = True
                continue
            s.rel(x - p[0], y - p[1])
            sent = True
        print('not there', (x, y), p)
        return False

    def park(s):
        if not s.goto(*PARK):
            s.goto(*PARK)

    def point(s, x, y):
        s.park()
        s.goto(x, y)

    # actions
    def look(s, settle=1):          # the screen as it is now
        s.park()
        s.settled(settle)
        s.state()

    def zoom(s, x=0, y=0, w=800):   # camera: a 16:9-ish window is made from the width in edit
        s.ev.append(['zoom', [x, y, w]])

    def wide(s):
        s.ev.append(['zoom', None])

    def move(s, x, y):              # only the drawn pointer goes there
        s.ev.append(['move', [x, y]])

    def pause(s, t):
        s.ev.append(['pause', t])

    def click(s, x, y, settle=2, shot=True, via=None):
        s.ev.append(['move', [x, y]])
        s.ev.append(['press'])
        before = s.grab()
        for attempt in range(3):
            if via:
                s.point(*via)
                s.rel(x - via[0], y - via[1])
                time.sleep(4)
            else:
                s.point(x, y)
            ds4.button(s.m, 1)
            time.sleep(1.0)
            s.park()
            s.settled(max(settle, 4))
            if ImageChops.difference(before, s.grab()).getbbox():
                break
            print('no change after click', (x, y), attempt)
            time.sleep(5)
        if shot:
            s.state()

    def keys(s, *k, settle=1, shot=True):
        ds4.run(['keys ' + ' '.join(k)], s.m) if False else None
        for one in k:
            s.m.send('sendkey %s 60' % one)
            time.sleep(.5)
        if shot:
            s.settled(settle)
            s.state()

    def press_key(s, k, settle=2):  # a key the viewer should see the effect of
        s.ev.append(['pause', .4])
        s.keys(k, settle=settle)

    def type(s, text):
        for c in text:
            s.m.send('sendkey %s 40' % ds4.key_of(c))
            time.sleep(1.0)
            s.settled(0)
            s.ev.append(['pause', .16])
            s.state()


def main():
    os.makedirs(ST, exist_ok=True)
    os.makedirs(LOG, exist_ok=True)
    m = ds4.Monitor()
    for cue in sys.argv[1:]:
        r = Rec(cue, m)
        CUES[cue](r)
        with open('%s/%s.json' % (LOG, cue), 'w') as f:
            json.dump(r.ev, f)
        print(cue, 'done', r.n, 'stills', flush=True)


main()
