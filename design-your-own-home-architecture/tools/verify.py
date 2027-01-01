#!/usr/bin/env python3
"""verify.py DIR : compare what arch.py reads from each drawing with the numbers that were typed to make it."""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); import arch
D = sys.argv[1]
bad = []; n = 0
def get(name, suf='C5C000'): return arch.load(f'{D}/{name}#{suf}')
def check(name, cond, what=''):
    global n; n += 1
    if not cond: bad.append(name + ' ' + what)
def one(name, t, box, fill=None, pen=0, pw=1, filled=None, **kw):
    k, h, rs, ok = get(name); o = rs[0]
    got = (o['type'], o['box'], o['pw'], arch.pat(o['pen']))
    check(name, ok and len(rs) == 1 and got == (t, box, pw, 'colour %X' % pen), str((len(rs), got)))
    if fill is not None: check(name, arch.pat(o['fill']) == (fill if isinstance(fill, str) else 'colour %X' % fill), 'fill ' + arch.pat(o['fill']))
    if filled is not None: check(name, o['filled'] == filled, 'filled %d' % o['filled'])
    for key, v in kw.items(): check(name, o.get(key) == v, '%s %r' % (key, o.get(key)))
L = (30, 20, 30, 100); R = (30, 20, 71, 101)
one('LINE', 1, L, 0); one('LINE.MOVED', 1, (50, 20, 50, 100)); one('LINE.DIAG', 1, (30, 20, 70, 100))
one('LINE.W3', 1, L, pw=3); one('LINE.W5', 1, L, pw=5); one('LINE.RED', 1, L, 7, pen=7)
one('WALL', 2, L, 15, pw=3); one('WALL.W5', 2, L, 15, pw=5)
k, h, rs, ok = get('WALL.CORNER'); check('WALL.CORNER', [o['box'] for o in rs] == [(30, 100, 80, 100), L], str([o['box'] for o in rs]))
one('RECT', 3, R, 15, filled=1); one('RECT.RED', 3, R, 7); one('RECT.BRICK', 3, R, 'ff0fff0fff0fff0f'); one('RECT.PAT4', 3, R, 'fff0fff00fff0fff')
one('RECT.TRN', 3, R, 15, filled=0); one('RECT.W5', 3, (30, 20, 75, 105), 15, pw=5); one('RECT.EDITPAT', 3, R, 'ff0fff0ff44fff0f')
one('RRECT', 4, R, 15); one('OVAL', 5, R, 15); one('CIRCLE', 5, (30, 20, 65, 61), 15)
for name, st, sw in (('ARC', 0, 90), ('ARC.REV', 180, 90), ('ARC.UP', 180, -90), ('ARC.DOWN', 0, -90)):
    one(name, 6, (30, 20, 70, 100), start=st, sweep=sw)
one('POLY', 7, (20, 20, 81, 111), 15, points=[(40, 20), (20, 60), (35, 110), (80, 90), (75, 30)])
k, h, rs, ok = get('FREE'); p = rs[0]['points']
check('FREE', rs[0]['type'] == 8 and p[0] == (40, 30) and all(x in p for x in [(25, 50), (30, 80), (55, 100), (80, 75)]), str(p[:5]))
for name, fill in (('STUD', 15), ('STUD.BLACK', 0), ('STUD.16', 15)):
    one(name, 9, (40, 20, 42, 101), fill, spacing=16 if name == 'STUD.16' else 12, side=2, top=4, length=8.0)
for name, box, label in (('DIM', (50, 20, 50, 100), "8'1'' "), ('DIM.LONG', (50, 20, 50, 140), "12'1'' "), ('DIM.V', (20, 50, 90, 50), None), ('DIM.CM', (50, 15, 50, 95), '253.1 cm')):
    k, h, rs, ok = get(name); o = rs[0]
    check(name, o['type'] == 10 and (label is None or o['label'] == label), str((o['box'], o.get('label'))))
    if name != 'DIM.CM': check(name, o['box'] == box, str(o['box']))
def text(name, s, style=0, size=8, font=0xFFFE, colour=0):
    k, h, rs, ok = get(name); o = rs[0]
    check(name, len(rs) == 1 and (o['text'], o['style'], o['size'], o['font'], arch.pat(o['fill'])) == (s, style, size, font, 'colour %X' % colour) and o['box'][:2] == (40, 25), str((o['text'], o['style'], o['size'], o['font'], o['box'])))
text('TEXT', 'room a'); text('TEXT.B', 'room b'); text('TEXT.RED', 'room a', colour=7); text('TEXT.BOLD', 'room a', 1)
text('TEXT.ITAL', 'room a', 2); text('TEXT.UNDER', 'room a', 4); text('TEXT.16', 'room a', size=16); text('TEXT.TIMES', 'room a', font=0x14)
k, h, rs, ok = get('TEXT.TWO'); check('TEXT.TWO', [o['text'] for o in rs] == ['line two', 'line one'])
k, h, rs, ok = get('TEXT.LONG'); check('TEXT.LONG', (rs[1]['text'] + rs[0]['text']) == 'the quick brown fox jumps over the lazy dog 0123456789', repr([o['text'] for o in rs]))
A, B = (30, 20, 71, 81), (50, 60, 91, 121)
def two(name, want):
    k, h, rs, ok = get(name); got = [(o['box'], arch.pat(o['fill']), o['lock'], o['group']) for o in rs]
    check(name, got == want, str(got))
a = (A, 'colour 7', 0, 0); b = (B, 'colour 4', 0, 0)
two('TWO', [b, a]); two('TWO.SWAP', [b, a]); two('TWO.BACK', [a, b]); two('TWO.CLEAR', [a]); two('TWO.LOCK', [b, (A, 'colour 7', 1, 0)])
two('TWO.PASTE', [((39, 98, 80, 159), 'colour 4', 0, 0), b, a]); two('TWO.GRP', [(B, 'colour 4', 0, 1), (A, 'colour 7', 0, 1)])
sw = get('TWO.SWAP')[1]['palette']; base = get('TWO')[1]['palette']; check('TWO.SWAP', sw[4] == base[7] and sw[7] == base[4], 'palette')
for name, code, metric, pages, grid, show in (('RECT', 3, 0, (1, 1), 1, 0), ('SCALE18', 2, 0, (1, 1), 1, 0), ('SCALE1', 5, 0, (1, 1), 1/6, 0),
        ('METRIC', 11, 1, (1, 1), 0.5, 0), ('PAGES', 3, 0, (3, 2), 1, 0), ('GRID', 3, 0, (1, 1), 1, 1), ('GRID2', 3, 0, (1, 1), 2, 1), ('DIM.CM', 8, 1, (1, 1), 25, 0), ('FAR', 3, 0, (8, 8), 1, 0)):
    h = get(name)[1]
    got = (h['scale_code'], h['metric'], h['pages'], round(h['grid'], 3), h['show_grid'])
    check(name, got == (code, metric, pages, round(grid, 3), show), 'header ' + str(got))
one('SCALE18.R', 3, (15, 10, 36, 50), 15); check('SCALE18.R', get('SCALE18.R')[1]['scale_code'] == 2)
one('FAR', 3, (2716, 2333, 2757, 2414)); one('ROTR.EDGE', 1, (-20, 32, 28, 32)); one('PAGES', 3, R); one('GRID', 3, R); one('METRIC', 3, R); one('SCALE18', 3, R)
for name in ('DOOR', 'DOOR.FLIPH', 'DOOR.FLIPV', 'DOOR.ROTR', 'DOOR.ROTL', 'DOOR.RED'):
    k, h, rs, ok = get(name); check(name, [o['type'] for o in rs] == [1, 6] or [o['type'] for o in rs] == [6, 1], str([o['type'] for o in rs]))
    arc = [o for o in rs if o['type'] == 6][0]; check(name, all(o['group'] for o in rs), 'group')
    if name == 'DOOR.RED': check(name, arch.pat(arc['fill']) == 'colour 7', 'fill')
angles = {n: [(o['start'], o['sweep']) for o in get(n)[2] if o['type'] == 6][0] for n in ('DOOR', 'DOOR.FLIPH', 'DOOR.FLIPV', 'DOOR.ROTR', 'DOOR.ROTL')}
print('door arcs (start, sweep):', angles)
check('DOOR.UNGRP', [o['group'] for o in get('DOOR.UNGRP')[2]] == [0, 0])
check('DOOR.TWICE', len(get('DOOR.TWICE')[2]) == 4)
k, h, rs, ok = get('MANY'); want = {(5+8*j, 10+15*i, 5+8*j+7, 10+15*i+11) for i in range(16) for j in range(13)}
check('MANY', len(rs) == 208 and {o['box'] for o in rs} == want, str((len(rs), len({o['box'] for o in rs} - want), rs[0]['box'], rs[-1]['box'])))
k, h, rs, ok = get('HOUSE'); walls = {o['box'] for o in rs if o['type'] == 2}
check('HOUSE', walls == {(15, 30, 15, 210), (15, 210, 95, 210), (95, 210, 95, 30), (95, 30, 15, 30), (15, 130, 95, 130)}, str(walls))
check('HOUSE', sorted(o['text'] for o in rs if o['type'] == 11) == ['bath', 'kitchen'])
for name in ('OBJ.SOURCE', 'OBJ.PLACED'): check(name, [(o['type'], o['group']) for o in get(name)[2]] == [(5, 1), (3, 1)])
for name, suf in (('MYOBJS', 'C5C002'), ('ARCH.CLIPBOARD', 'C5C003')):
    k, h, rs, ok = get(name, suf); check(name, ok and rs[0]['type'] in (3, 5), str([o['box'] for o in rs]))
check('MYPATS', get('MYPATS', 'C5C005')[2][0].hex().startswith('ff0fff0ff44fff0f'))
for name in ('KEY.A', 'WINDOW', 'STAIRS', 'BATH', 'ELEC', 'OTHER', 'OTHER.MORE'):
    k, h, rs, ok = get(name); check(name, ok and rs and all(o['group'] for o in rs), str(len(rs)))
print(n, 'checks,', len(bad), 'differ'); print('\n'.join(bad))
