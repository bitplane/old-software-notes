"""Check every .ptn against the numbers aimed at, and write fine/README.md.  python3 -B -I readme.py FINE_DIR TOOLS_DIR"""
import sys, os, math, hashlib
here = os.path.dirname(os.path.abspath(__file__))
fine, tools = sys.argv[1], sys.argv[2]
sys.path[:0] = [here, tools]
from ptnread import read_ptn
from ppread import *  # noqa: F401,F403  (import only checks that it loads)
from meta import H, P
read = {}
for f in sorted(os.listdir(fine)):
    if f.endswith('.ptn'):
        read[f[:-4]] = read_ptn(open(os.path.join(fine, f), 'rb').read())
bad = []
missing = sorted(set(H) | set(P) | {'sloper-front-basic-front-plus1in'}) 
missing = [n for n in missing if n not in read]
checked = 0
for n, (text, pair, want) in H.items():
    if want is None or n not in read: continue
    got = read[n][1]
    checked += 1
    if len(got) != len(want) or any(len(a) != len(b) for a, b in zip(got, want)):
        bad.append((n, got, want)); continue
    off = max([abs(p - q) for a, b in zip(got, want) for x, y in zip(a, b) for p, q in zip(x, y)], default=0)
    if off > 0.11: bad.append((n, off, got, want))
# shapes given as strokes: size and centre
def box(n):
    pts = [p for l in read[n][1] for p in l]
    return tuple(round(v, 2) for v in (min(p[0] for p in pts), max(p[0] for p in pts), min(p[1] for p in pts), max(p[1] for p in pts))), len(pts), len(read[n][1])
for n in ('rectangle-one-stroke', 'circle-freehand', 'arc-upper', 'ellipse-freehand', 'lines-210', 'spiral', 'bit-of-everything', 'tiny-100', 'far-plus', 'far-minus'):
    print(n, box(n))
r = read['circle-freehand'][1][0]
print('circle radius', round(min(math.hypot(*p) for p in r), 3), round(max(math.hypot(*p) for p in r), 3))
same = {}
for n in read:
    same.setdefault(hashlib.md5(open(os.path.join(fine, n + '.ptn'), 'rb').read()).hexdigest(), []).append(n)
print('identical:', [v for v in same.values() if len(v) > 1])
print('checked', checked, 'missing', missing, 'not in table', sorted(set(read) - set(H) - set(P) - {'sloper-front-basic-front-plus1in'}))
print('mismatches', bad)

P['sloper-front-basic-front-plus1in'] = ('front Basic Bodice drafted from plain-a-front-plus1.mes (a size change: all eleven front measurements +1 in)', 'sloper-front-basic: size')
def row(n, text, pair):
    side, pl, empty = read[n]
    pts = sum(len(l) for l in pl)
    stats = f'{side}, {len(pl)} / {pts}' + (f', {empty} empty' if empty else '')
    return f'| `{n}.ptn` | {text} | {pair} | {stats} | `pictures/{n}.png` | no |'
head = ['| File | What is in it | Pair of: what differs | Line 2, polylines / nodes | Picture | Opened again |', '|---|---|---|---|---|---|']
out = [f"""# Personal Patterns 4 Deluxe: one of each

Made in the **Personal Patterns 4 Deluxe demo** (R3 112599, Water Fountain Software, Inc.,
New York) under Wine 11.0. This adds to the first set one folder up; nothing here needs it,
but the formats and the base measurements (`plain-a.mes`) are described there and in
`../../notes/format.md`. Scripts: `../../notes/tools/fine/`.

{len(read)} drawings (`.ptn`) and two measurement files (`.mes`).

**No `.ptn` could be opened again:** the demo greys the drawing window's File menu, so it
writes patterns and cannot read them. Each picture is the program's own Drawing window just
before saving, after which the file was read by `../../notes/tools/ptnread.py`. The squares
in the pictures are nodes. The grid, zoom and pan are not stored in the files.

## Drawn by hand in an empty Design/Draw window

Coordinates in inches as stored; line 2 is `Back`, y counts **down**. Positions were set by
the mouse at whole screen dots (15 to the inch at the starting zoom), so the typed numbers
below are what the file holds, to within 0.07 in for turned shapes.
Files that are byte-identical, and should be: `line-base` = `line-grid-on` (the grid is not
stored) = `middle-node-deleted`; `line-reversed` = `line-rotated-180`.
""", *head]
out += [row(n, t, p) for n, (t, p, _) in H.items() if n in read]
out += ["""
## Pattern pieces drafted by the program, sent to the Drawing window with its Draw button

From `plain-a.mes` (table in `../README.md`) unless said; seam allowance 0.625 unless said;
every other choice as the window opens. Slopers have no seam allowance. To make the program
offer to save a piece, a node was added on a line and deleted again; where the first set or
this one can be compared, that leaves the bytes unchanged. `blouse-semi-front-metric` is byte-identical to
`blouse-semi-front-waist-dart`: the unit setting does not reach the file. Line 2 `Front` means y counts
**up** in the file, `Back` down.
""", *head]
out += [row(n, t, p) for n, (t, p) in P.items() if n in read]
out += ["""
## Measurements

Each was loaded again after a restart; the picture shows the main window and the box.

| File | What is in it | Pair of: what differs | Picture | Opened again |
|---|---|---|---|---|
| `plain-a-front-plus1.mes` | `plain-a` with each of the eleven front values 1 in larger (full length 19.125 ... front waist 17.125) | `../plain-a.mes`: size | `pictures/plain-a-front-plus1.png` | yes |
| `plain-a-backarmhole.mes` | `plain-a` with Back Armhole Level 7.5; loads with "Using your back armhole level." | `../plain-a.mes`: one value | `pictures/plain-a-backarmhole.png` | yes |

## What the program has that is not here

- No text, layers, colours, line styles, circles, true arcs, ellipses, splines, hatches,
  fills, symbols, groups or dimensions exist in the drawing window. "Circle", "arc" and
  "ellipse" here are freehand strokes, stored as straight segments.
- Measure shows lengths on screen only. There is no mirror, scale or copy command.
- DXF export needs `PP3DXF.exe`, which the demo does not ship; drawing Print is greyed.
  PostScript print-outs of the three patterns the demo prints are in `../print/`.
- Most of the sloper, blouse, shirt and pants choices (there are many more styles than the
  ones above), and their back and sleeve pieces.
- `.std` (read only), `.cfg` and the Jackets and Children files: see `../README.md`.
"""]
open(os.path.join(fine, 'README.md'), 'w').write('\n'.join(out))
print('README written')
