#!/usr/bin/env python3
"""Stage 3 helper: choose combo items in the front drawing and make contact sheets.
usage: import sweep; sweep.run('name', [(comboid,'Item'), ...], ...)"""
import subprocess, re, time, os
from PIL import Image, ImageDraw
W = os.path.expanduser('~/work/garment-designer'); T = W + '/tools'; S = W + '/s3'
ENV = dict(os.environ, DISPLAY=':2500')
def sh(*a): return subprocess.run(a, capture_output=True, text=True, env=ENV).stdout
def cb(*a): return sh(T + '/cb', *a)
def x(*a): return sh(T + '/x', *a)
def lists():
    a = _lists()
    for i in range(8):
        time.sleep(0.25); b = _lists()
        if a == b: break
        a = b
    return a
def _lists():
    """combos keyed by control id. The ids stay with the kind of box; the positions reflow"""
    d = {}; cur = None
    for l in cb('list').splitlines():
        m = re.match(r"id=(\d+) x=(\d+) y=(\d+) w=\d+ (\S+) sel=(-?\d+) '(.*)' n=(\d+)", l)
        if m:
            cur = int(m[1]); d[cur] = dict(id=cur, x=int(m[2]), y=int(m[3]), on=m[4] == 'on', sel=int(m[5]), text=m[6], items=[])
        elif cur is not None and l.startswith('   '):
            p = l.split(None, 1); d[cur]['items'].append(p[1] if len(p) > 1 else '')
    return d
def grab(box):
    p = S + '/_g.png'
    sh('import', '-window', 'root', '-crop', '%dx%d+%d+%d' % box, '+repage', p)
    return Image.open(p).convert('RGB')
def dialogs():
    return cb('dlg').strip()
def choose(slot, name, L=None):
    L = L or lists()
    if slot not in L: raise KeyError('no combo at %s' % (slot,))
    i = L[slot]['items'].index(name)
    if L[slot]['sel'] == i: return ''
    cb('set', str(L[slot]['id']), str(i)); time.sleep(1.2)
    d = dialogs()
    if d:
        nm = 'dlg-%s' % re.sub(r'\W+', '_', name)
        sh(T + '/shot', nm); x('k Return', 'w 0.6')
        d = d + '\n   (picture %s.png)' % nm
    return d
def settle():
    x('c 300 722', 'w 0.6')
def drawing():
    top = max(v['y'] for v in lists().values()) + 27
    im = grab((1000, 747 - top, 3, top))
    c = Image.new('RGB', (1000, 618), 'white'); c.paste(im, (0, 0)); return c
def status(pt):
    x('c %d %d' % pt, 'w 0.5')
    return grab((250, 16, 35, 749))
def tile(label, pts):
    settle(); img = drawing().resize((500, 309), Image.LANCZOS)
    st = [status(p) for p in pts]; settle()
    t = Image.new('RGB', (600, 309 + 34), 'white'); t.paste(img, (50, 17))
    d = ImageDraw.Draw(t); d.text((4, 3), label, fill='black'); d.rectangle((0, 0, 599, 342), outline='red')
    for k, s in enumerate(st): t.paste(s.crop((0, 0, 200, 16)), (k * 200, 326))
    return t
def sheet(name, tiles, cols=2):
    w, h = tiles[0].size
    rows = (len(tiles) + cols - 1) // cols
    s = Image.new('RGB', (w * cols, h * rows), 'white')
    for i, t in enumerate(tiles): s.paste(t, ((i % cols) * w, (i // cols) * h))
    s.save(S + '/' + name + '.png'); print('sheet', S + '/' + name + '.png')
def sweep(name, cid, pts, items=None):
    """go through every item of combo cid; report changes to other combos"""
    base = lists(); items = items or base[cid]['items']; tiles = []; before = base
    for it in items:
        d = choose(cid, it)
        if d: print('DIALOG on', it, ':', d)
        now = lists()
        for k in sorted(set(now) | set(before)):
            a = before.get(k); b = now.get(k)
            if k == cid: continue
            if not a: print(' %s: combo %s appears: %s %r' % (it, k, b['text'], b['items']))
            elif not b: print(' %s: combo %s (%s) gone' % (it, k, a['text']))
            elif (a['on'], a['text'], a['items']) != (b['on'], b['text'], b['items']):
                print(' %s: combo %s now %s %r %r' % (it, k, 'on' if b['on'] else 'OFF', b['text'], b['items'] if a['items'] != b['items'] else ''))
        before = now
        tiles.append(tile('%s = %s' % (name, it), pts))
    sheet(name, tiles)

TOP = [(130, 500), (450, 450), (850, 500)]
BOT = [(230, 600), (770, 600)]
def show(tag):
    L = lists()
    print(tag, ' | '.join('%d=%s%s' % (k, v['text'], '' if v['on'] else ' (OFF)') for k, v in sorted(L.items())))
    return L
def info(tag):
    L = show(tag)
    for k, v in sorted(L.items()):
        if k > 4: print('    %d %r %s' % (k, v['text'], v['items']))
    return L
