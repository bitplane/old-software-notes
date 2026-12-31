# Vectoria 3D drawing files (NAME.DT1 + NAME.DT2)

Checked against 64 drawings with typed values (../testdata/fine, `tools/check_set.py`, no differences) and the supplied VASE, SCEPTRE, SIGLE.
Reader: `tools/read_vectoria.py`. All numbers little-endian. Both files start with u16 item count and u16 item size, and are padded to a
multiple of 128 bytes (CP/M records). The program is Turbo Pascal. No magic number: recognise a pair by item sizes 2 and 6 and count = 244 + 2E.

## DT2: points
| offset | what |
|---|---|
| 0 | u16 = 3 x number of points |
| 2 | u16 = 6 |
| 4 + 18 i | point i: x, y, z, each a Turbo Pascal real (exponent byte, bias 129, 0 = zero; 39-bit mantissa LE; top bit of last byte = sign) |

Points are in order of object number (all of object 1, then object 2 ...), whatever order they were drawn in.

## DT1: signed 16-bit integers
| offset | what |
|---|---|
| 0 | u16 = 244 + 2E (E = total edges) |
| 2 | u16 = 2 |
| 4 | record 0: total points, total edges, 45, 45 (the last two stayed 45 in every file) |
| 4 + 8 k | record k = object k (1..40): points, edges, horizontal view angle, vertical view angle. Unused: 0, 0, 45, 45 |
| 332 | E edges, two point numbers each, grouped by object. **Numbers count from the object's own first point**, from 0 |
| 332 + 4 E | 40 pairs x, y: place of object 1..40 in the scene, in CPC graphics units (640 x 400, origin bottom left); 0,0 = not placed |

## What the program does to the numbers
- Object with nothing in it: record 0,0. A drawing with no points at all is not saved.
- `point`: one point and an edge from it to itself.
- `annul` removes a shape's edges and keeps its points. `destr` and `objet effac` remove both. `optim` merges points with equal coordinates
  (edges may then join a point to itself); it keeps points no edge uses.
- `trans`, `rotat`, `elast`, `zoom`, `flip` rewrite the coordinates of the current object. `fl.XY` etc. exchange two coordinates.
- `ellip`: 25 points at t = 0, 0.25 ... 6.0 radians, starting on the first radius, 25 edges (the last closes the gap).
  Drawn in the top view, the centre is stored with Y negated.
- `revol`: the profile steps+1 times, turning from +X towards -Y; for 360 degrees the last copy repeats the first.
- `eleva`: the points, then the same points moved; edges = old edges, one upright per point, old edges again.
- Not saved: the current object number, perspective or parallel view, the pointer.

## Printout (`impri`)
Epson ESC/P: `ESC 3 20`, then for each band `ESC L lo hi`, 587 columns, CR LF; `ESC 2` at the end. 28 bands; only 7 pins are used (the CPC
printer port has 7 bits). It is a screen copy of the four views or the scene, without menu and status line. `tools/escp.py` draws it.
