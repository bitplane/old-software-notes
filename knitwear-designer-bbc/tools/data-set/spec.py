"""The list of drawings: name -> what is typed. 'pair' = the drawing it differs from, 'diff' = the one difference.
Freehand moves are arrow presses from the previous point: L R = stitches left/right, U d = rows up/down."""
D = {}
B = dict(style=0, unit='c', sts=3, rows=4, chest=60, rib=5, arm=25, neck=40, keys='//////', wrist=40)
def add(name, base, diff='', **k):
    d = dict(D[base] if base else B); d.update(k); d['pair'] = base; d['diff'] = diff; D[name] = d
add('raglan-base', None, 'the base: Raglan Jumper, cm, 3 sts and 4 rows, chest 60, rib 5, underarm 25, neck 40, "/" 6 times, wrist 40')
R = 'raglan-base'
add('raglan-sts4', R, '4 stitches per cm', sts=4)
add('raglan-rows5', R, '5 rows per cm', rows=5)
add('raglan-chest61', R, 'chest 61', chest=61)
add('raglan-chest90', R, 'chest 90', chest=90)
add('raglan-rib0', R, 'rib length 0', rib=0)
add('raglan-rib10', R, 'rib length 10', rib=10)
add('raglan-underarm28', R, 'length to underarm 28', arm=28)
add('raglan-neck44', R, 'length to neck 44', neck=44)
add('raglan-neckline-flat', R, 'no neckline keys (front neck straight)', keys='')
add('raglan-neckline-deep', R, '"/" 12 times', keys='/'*12)
add('raglan-neckline-up', R, '":" 3 times (middle of neck raised)', keys=':::')
add('raglan-wrist45', R, 'wrist to shoulder 45', wrist=45)
add('raglan-fractions', R, 'chest 60.5, rib 5.5, underarm 25.25, neck 40.75, wrist 40.5', chest=60.5, rib=5.5, arm=25.25, neck=40.75, wrist=40.5)
add('raglan-inches', R, 'inches: 7 sts and 9 rows per inch, chest 24, rib 2, underarm 10, neck 16, wrist 16', unit='i', sts=7, rows=9, chest=24, rib=2, arm=10, neck=16, wrist=16)
add('raglan-tension-2', R, 'smallest tension and smallest chest: 2 sts, 2 rows, chest 21, rib 0, underarm 15, neck 30, wrist 20', sts=2, rows=2, chest=21, rib=0, arm=15, neck=30, wrist=20)
add('raglan-tension-15', R, 'finest tension: 15 sts, 15 rows, chest 21, rib 2, underarm 10, neck 16, wrist 15', sts=15, rows=15, chest=21, rib=2, arm=10, neck=16, wrist=15)
add('raglan-chest108', R, 'largest chest at 3 sts: chest 108, rib 8, underarm 50, neck 75, wrist 70 (taller than the screen)', chest=108, rib=8, arm=50, neck=75, wrist=70)
add('square-base', R, 'Square Jumper instead of Raglan', style=1)
add('square-neckline-flat', 'square-base', 'no neckline keys', keys='')
add('square-chest90', 'square-base', 'chest 90', chest=90)
add('drop-base', R, 'Drop Shoulder instead of Raglan', style=2)
add('drop-neckline-up', 'drop-base', '":" 3 times', keys=':::')
add('drop-chest90', 'drop-base', 'chest 90', chest=90)
add('raglan-abandoned', R, 'left with CTRL+BREAK at the neckline question, before the file was closed', abandon=1, partial=1)

BACK = dict(base='L20', rib='U8', side=['U32'], arm=['R4 U20'], top=['R16'])
SLEEVE = dict(base='L8', rib='U8', side=['L6 U32'], arm=['R4 U8'], top=['R10'])
def part(p, **k):
    q = dict(p); q.update(k); return q
FB = dict(style=3, unit='c', sts=3, rows=4, back=BACK, sleeve=SLEEVE, front=[[]])
def fadd(name, base, diff, **k):
    d = dict(D[base] if base else FB); d.update(k); d['pair'] = base; d['diff'] = diff; D[name] = d
fadd('free-base', None, 'the base: Freehand, cm, 3 sts and 4 rows, mirrored; back = base L20, rib U8, side U32, armhole R4 U20, top R16; front unedited; sleeve = L8, U8, L6 U32, R4 U8, R10')
F = 'free-base'
fadd('free-tension', F, '5 stitches and 7 rows per cm, the same key presses', sts=5, rows=7)
fadd('free-inches', F, 'inches, 6 sts and 8 rows per inch, the same key presses', unit='i', sts=6, rows=8)
fadd('free-side-slant', F, 'back side point R4 U32 in place of U32 (waist taken in), armhole R0 U20', back=part(BACK, side=['R4 U32'], arm=['U20']))
fadd('free-front-vneck', F, 'front edit: N 5 times, then down 12 (the centre neck point)', front=[['nx']*5 + ['d12']])
fadd('free-front-move', F, 'front edit: N twice, then right 4 (point 3)', front=[['nx', 'nx', 'R4']])
fadd('free-front-insert', F, 'front edit: N 4 times, I, down 8', front=[['nx']*4 + ['ins', 'd8']])
fadd('free-front-delete', F, 'front edit: N twice (point 3), D, RETURN', front=[['nx', 'nx', 'del']])
fadd('free-front-twice', F, 'front edit twice (Finished? N): first as free-front-vneck, then N and left 2 on point 1', front=[['nx']*5 + ['d12'], ['L2']])
fadd('free-back-edit', F, 'back edit before Mirror: N twice, then right 4 (point 3)', back=part(BACK, edit=[['nx', 'nx', 'R4']]))
fadd('free-curve', F, 'armhole of 6 points: R2 U2, R1 U2, R1 U3, U4, U5, L1 U4; top R17', back=part(BACK, arm=['R2 U2', 'R1 U2', 'R1 U3', 'U4', 'U5', 'L1 U4'], top=['R17']))
fadd('free-same-point', F, 'RETURN pressed again without moving after the side point (two equal points)', back=part(BACK, side=['U32', '']))
fadd('free-past-centre', F, 'top point R24, 8 stitches past the centre line', back=part(BACK, top=['R24']))
fadd('free-nomirror', F, 'back not mirrored: after the top, R12, R8 d20, d32, d8 typed by hand (asymmetric)', back=part(BACK, mirror=False, more=['R12', 'R8 d20', 'd32', 'd8']))
fadd('free-most-points', F, 'back not mirrored with 21 points, the most that gets past Edit for front (one more gives Subscript at line 100)', back=part(BACK, mirror=False,
     more=['R4 d1', 'R4 U1', 'R4 d1', 'R4 U1', 'R4 d8', 'R2 d8', 'd8', 'L2 d8', 'd8', 'R2 d8', 'd4', 'L2 d2', 'd2', 'L2', 'L2 d1']))
fadd('free-large', F, 'large piece: back L75, U24, U120, R10 U60, R65', back=dict(base='L75', rib='U24', side=['U120'], arm=['R10 U60'], top=['R65'], edit=[['view', 'shot', 'view']]))
fadd('free-small', F, 'smallest tried: back and sleeve L4, U4, U8, R1 U4, R3', back=dict(base='L4', rib='U4', side=['U8'], arm=['R1 U4'], top=['R3']), sleeve=dict(base='L4', rib='U4', side=['U8'], arm=['R1 U4'], top=['R3']))
fadd('free-sleeve-bell', F, 'sleeve side point R4 U32 in place of L6 U32 (narrowing), armhole L2 U8, top R14', sleeve=part(SLEEVE, side=['R4 U32'], arm=['L2 U8'], top=['R6']))
