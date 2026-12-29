#!/usr/bin/env python3
"""zicon3d.py FILE.3d [...]    read AMX 3D Zicon objects and print them
zicon3d.py --zsc FILE.zsc OUT.png    render a Zicon screen dump (needs Pillow)"""
import sys

def load(path):
    d = open(path, 'rb').read()
    t = d.split(b'\x1a')[0].split()
    n = int(t[0]) + 1
    pts = [tuple(map(float, t[1+3*i:4+3*i])) for i in range(n)]
    i = 1 + 3*n
    m = int(t[i]) + 1
    lines = [(int(t[i+1+2*k]), int(t[i+2+2*k])) for k in range(m)]
    dist, move, zoom, rot, pers = map(float, t[i+1+2*m:i+6+2*m])
    return dict(points=pts, lines=lines, dist=dist, move=move, zoom_step=zoom, rot_radians=rot, pers=pers)

def zsc(path, out):
    from PIL import Image
    d = open(path, 'rb').read()[128:128+0x4000]          # after the AMSDOS header: &C000-&FFFF, MODE 2
    im = Image.new('1', (640, 200), 0)
    for y in range(200):
        a = (y % 8) * 0x800 + (y // 8) * 80
        for x in range(640):
            im.putpixel((x, y), 1 if d[a + x//8] & (0x80 >> x % 8) else 0)
    im.resize((640, 400)).save(out)                       # set bits = ink 1 (white), clear = paper

if __name__ == '__main__':
    if sys.argv[1] == '--zsc':
        zsc(sys.argv[2], sys.argv[3]); sys.exit()
    for f in sys.argv[1:]:
        o = load(f)
        bad = [l for l in o['lines'] if max(l) >= len(o['points'])]
        print(f, len(o['points']), 'points', len(o['lines']), 'lines', {k: o[k] for k in ('dist', 'move', 'zoom_step', 'rot_radians', 'pers')},
              'BAD LINES %s' % bad if bad else '')
        for i, p in enumerate(o['points']): print('  p%d' % i, ' '.join('%.4g' % v for v in p))
        print('  lines', ' '.join('%d-%d' % l for l in o['lines']))
