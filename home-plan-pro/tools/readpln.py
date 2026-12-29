"""readpln.py FILE.pln... - the header, records and points of a Home Plan Pro plan (or .clp), as format.md has them.
Places are printed as on the program's rulers: inches (or mm), x right, y down, worked out from the header's zoom.
Run with python3 -I. Standard library only."""
import struct, sys, datetime

KINDS = {0: 'line', 1: 'dimension', 2: 'ellipse', 3: 'rectangle', 4: 'pattern-rect', 5: 'text', 6: 'door', 7: 'arc',
         8: 'polygon', 9: 'filled-polygon', 10: 'wall', 12: 'hide', 13: 'window', 14: 'figure', 34: 'picture',
         35: 'bezier', 36: 'pattern-polygon'}
STYLES = ['solid', 'dashes', 'dots', 'dash-dot', 'dash-dot-dot']
LINE16 = '000000 800000 008000 808000 000080 800080 008080 808080 c0c0c0 ff0000 00ff00 ffff00 0000ff ff00ff 00ffff ffffff'.split()
FILL16 = '000000 800000 008000 808000 000080 800080 008080 808080 ff0000 00ff00 ffff00 0000ff 00ffff ffffff 000000 000000'.split()

def read(path):
    b = open(path, 'rb').read()
    if not b or len(b) % 323:
        raise ValueError('length %d is not a multiple of 323' % len(b))
    return [b[i:i + 323] for i in range(0, len(b), 323)]

def i32(r, o): return struct.unpack_from('<i', r, o)[0]
def pstr(r, o, most): return r[o + 1:o + 1 + min(r[o], most)].decode('cp1252', 'replace')
def colour(r, o, table):
    if r[57]: return '#' + r[o:o + 3].hex()
    n = i32(r, o)
    return 'no.%d(#%s)' % (n, table[n]) if 0 <= n < 16 else 'no.%d' % n

def header(r):
    day = datetime.date(1899, 12, 30) + datetime.timedelta(days=i32(r, 13))
    return {'word': pstr(r, 37, 12), 'metric': r[33], 'zoom': i32(r, 58), 'saved': day.isoformat(), 'at74': i32(r, 74)}

def show(path):
    R = read(path)
    h = header(R[0])
    metric, z = h['metric'], h['zoom']
    scale = 1 if metric else 32                      # file units in a mm or an inch
    off = (10 if metric else 24) * z                 # the ruler's 0
    at = lambda v: '%g' % ((v - off) / scale)
    by = lambda v: '%g' % (v / scale)
    print('%s: %s, %s, zoom %d, saved %s, at74 %d, %d objects' % (path.rsplit('/', 1)[-1], h['word'],
          'metric' if metric else 'inch', z, h['saved'], h['at74'], len(R) - 1))
    for n, r in enumerate(R[1:], 1):
        k = r[0]
        x1, y1, x2, y2 = struct.unpack_from('<4i', r, 1)
        s = ['  %d %s(%d) %s,%s %s,%s' % (n, KINDS.get(k, '?'), k, at(x1), at(y1), at(x2), at(y2))]
        if r[37]: s.append('layer "%s"' % pstr(r, 37, 10))
        s.append('w%d %s line %s' % (i32(r, 17), STYLES[r[21]] if r[21] < 5 else r[21], colour(r, 25, LINE16)))
        if k == 5:
            s.append('"%s" font "%s" %dpt h%d angle %g colour #%s%s' % (pstr(r, 102, 220), pstr(r, 58, 23), i32(r, 90),
                     i32(r, 49), i32(r, 94) / 10, r[82:86].hex(), ''.join(t for t, f in zip((' bold', ' italic', ' underlined'), r[98:101]) if f)))
        else:
            s.append('fill %s pattern %d' % (colour(r, 49, FILL16), i32(r, 53)))
        if k == 2:
            s.append('radii %s,%s angle %d' % (by(i32(r, 58)), by(i32(r, 62)), i32(r, 66)))
        if k == 14:
            s.append('page %d place %d scale %d,%d%% angle %d' % tuple(i32(r, o) for o in (58, 62, 66, 70, 74)))
        if k == 1: s.append('abscissa ends' if r[186] == 1 else 'arrows')
        if k == 10:
            s.append('thickness %d/32 (whole %d) framing %d every %d' % (i32(r, 102), i32(r, 98), i32(r, 94), i32(r, 90)))
        if k in (4, 36):
            o = 90 if k == 4 else 314
            s.append('sizes %d,%d' % (i32(r, o), i32(r, o + 4)))
        if k == 34: s.append('picture file "%s"' % pstr(r, 102, 220))
        if k in (3, 4, 6, 7, 8, 9, 10, 12, 13, 35, 36):
            s.append('points ' + ' '.join('%s,%s' % (at(x1 + i32(r, 58 + 8 * j)), at(y1 + i32(r, 62 + 8 * j))) for j in range(min(r[322], 32))))
        print(' '.join(s))

if __name__ == '__main__':
    for p in sys.argv[1:]:
        try: show(p)
        except (ValueError, OSError, OverflowError) as e: print(p, e)
