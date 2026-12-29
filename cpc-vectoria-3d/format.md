# Vectoria 3D object files (NAME.DT1 + NAME.DT2)

Worked out from our RECT1, BOX1 and ELL1 (reader: tools/read_vectoria.py). The program is Turbo Pascal.
Both files start with u16 LE item count, u16 item size; size on disk is padded to a multiple of 128.

## DT2: points
Item size 6 = Turbo Pascal real (exponent byte, bias 129; 39-bit mantissa LE, top bit = sign).
Count = 3 x points; each point is x, y, z in the program's units.

## DT1: integers
Item size 2. Count seen = 244 + 2 x edges (also true of the supplied VASE.DT1: 684 for 220 edges).
- integers 0..163: 41 records of 4: points, edges, angle, angle. The angles are 45, 45 by default (the supplied VASE has 45, 75 in
  record 1): probably the view angles (menu obser). Record 0 and record 1 are alike in files of one object 1; records 1..40 look like one per object
  number. A file saved just after a refused `copie` had points and edges in record 0 and nothing in records 1..40: it opened with empty views
  (so the program draws from the object records, not record 0).
- integers 164..: edges as pairs of point numbers, counted from 0.
- 80 further integers, zero in our files; meaning unknown.

## Seen
- Points stay in DT2 when `annul` has removed their edges: RECT1 has 8 points and 4 edges (0-3 are left over).
- A box made with `eleva` has 8 points, 12 edges. An ellipse has 25 points, 25 edges.
- Not examined: files with several objects, scenes.
- angle1, angle2 = the observer's horizontal and vertical angle: the `obser` boxes start at these values (45, 45).
- `trans` adds to the stored coordinates; `rotat` turns and `elast` scales them about the origin (BOXMV, BOXRT, BOXEL against BOX1).
- `revol`: the profile is repeated steps+1 times over the whole angle about Z; a 2-point profile, 4 steps, 20 degrees: 10 points, 13 edges.
- `optim` left the 4 edge-less points of RECT1 in the file.
