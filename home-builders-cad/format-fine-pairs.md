# Home Builders CAD 2.0 project format: additions from fine pairs

This adds to `file-format.md`. Drawings: `../testdata/fine/`.

## Gaps listed before drawing (29 Dec 2026)

The five earlier projects had one frame wall, one casement, one label, one
free-form pad and a farm stand. There is no `features.md`. Without a drawing:

- Open questions of `file-format.md`: what column 8 is; what column 7 is;
  why wall coordinates are one unit off a multiple of 60; custom shape types
  other than the pad; the `392` row; whether `.TYPES` is ever not `0`;
  non-ASCII label text.
- Objects: 6" wall (30), angle walls (20, 40), vertical walls, other
  windows, all doors, floors, ceilings, roofs alone, rectangular pad,
  foundation walls, pavement, trees, bushes, survey, fixtures, kitchen,
  electrical, sinks, deck, stairs, lumber, coverings, insulation, lines,
  dimensions.
- Settings: current height, ceiling height, roof pitch, joist sizes, pad
  thickness, scale, Rotate. The program has no colour, layer or line type.

## Findings

Columns are numbered from 1, as in `file-format.md`. 720 units = 1 ft.

### Codes 10/15, 30/35: a straight wall's code tells its direction

| Wall | Code | Column 6 |
| --- | --- | --- |
| 3 1/2" horizontal | 10 | 210 |
| 3 1/2" vertical | 15 | 210 |
| 6" horizontal | 30 | 315 |
| 6" vertical | 35 | 315 |
| 3 1/2" angle | 20 | 210 |
| 6" angle | 40 | 315 |

The vertical walls come from the same menu entry as the horizontal ones.
Column 6 is the thickness in units (315 = 5 1/4", so the "6 inch" wall is
stored as 5 1/4").

A horizontal wall picked from right to left is stored with X1 < X2, byte for
byte the same row as left to right (`w35` and `w35rev`).

A vertical wall with picks at Y = 10 ft and 20 ft is stored from 7380 to
14340, not 7200 to 14400: Y1 moved 180 in and Y2 moved 60 back, for both
thicknesses (`w35vert`, `w6vert`). Angle walls are not moved.

### Column 8 is an angle in whole degrees

It is counterclockwise as seen on the screen (Y points down in the file),
0 to 359, cut toward zero before wrapping.

| Drawing | Direction on screen | Column 8 |
| --- | --- | --- |
| `a35` | down right, 44.8 degrees | 316 |
| `a35b` | down right, 26.6 degrees | 334 |
| `a35c` | up right, 44.8 degrees | 44 |
| `winup` casement symbol | opens up | 0 |
| `windown` casement symbol | opens down | 180 |

Straight walls have 0.

### Windows: the side is in the symbol row

`winup` and `windown` have the same wall and the same `30000` cut row. The
symbol row differs: opening upward it sits at the start of the cut
(`8641,7201`, angle 0); opening downward it sits at the far end of the cut,
moved down by the wall thickness (`10081,7411`, angle 180). The width of the
cut is X2 - X1 of the `30000` row: 1440 for the 24" casement, 1200 for the
20" one. Columns 9-10 are 2730 and 5130 for both 40" high casements.

### The one-unit offset

The same screen points gave X = 7200 and 14400 in a drawing made after
drawing and saving in a running session, and 7201 and 14401 in a freshly
started program. So the odd unit is the view's origin, not part of the wall.
Readers should keep the integers and not round.

### Column 7 is the record ID of the host

Cut and symbol rows carry the ID (column 11) of their wall. Walls and floors
have -1.

### `.TYPES`

Every new drawing here has the single line `0` as well.

### Doors (30000 cut, 30003 leaf)

`doorway` is one `30000` row: X 8641 to 10801 (3 ft), columns 9-10 = 0, 4800 (6 ft 8 in).
`doorend` adds one `30003` row: X1,Y1 is the tip of the open leaf, X2,Y2 the hinge
(`9273,5673,10801,7201`), column 6 = 105, column 8 = 315. With the hinge at the other end
(second door in `doors2`) it is `8641,7201,10168,5673`, column 8 = 45: there X1,Y1 is the hinge.
So take the hinge end from column 8, not from the column order. Each door has its own `30000` row.

### Other records seen once

| Code | Drawing | Columns 2-11 |
| --- | --- | --- |
| 200 floor | `floor` | 1,1,14401,14341,600,-1,0,-600,0,0 |
| 310 8" foundation wall | `found8` | 7201,7201,14401,7201,480,-1,0,0,5850,0 |
| 320 its footer | `found8` | 7201,7081,14401,7081,720,-1,0,-360,0,1 |
| 16000 bath tub | `tubs2` | point twice, 0,-1,0,2,12,id |
| 50000 tree | `tree` | point twice, 0,-1,0,2,12,id |
| 1 line | `line` | point twice (zero length), 100,-1,0,0,0,0 |
| 2 and 10001 dimension | `dim` | at the text position; 2: 100,-1,0,0,0,0; 10001: 120,0 (host),60,0,0,1 |

Column 6 of the footer (720) and foundation wall (480) is the width in units (12 in and 8 in).
The text of a dimension is not in any of the four files.

### Second round: lines, floors, text, heights, roof, ceiling, pavement, pad, toilet

All columns as saved by 2.0; view home, 50 ft scale, defaults except where stated.

| Drawing | Row(s) |
| --- | --- |
| `line2`, line 10,10 to 20,15 | `1,7201,7201,14401,10801,100,-1,0,0,0,0` |
| `text`, "PLAN 1" at 12,12 | `10003,8641,8581,8641,8581,100,-1,60,2,12,0` and `.TEXT` `0,7,PLAN 1` |
| `high`, wall, current height 120 in | `10,7201,7201,14401,7201,210,-1,0,7200,13050,0` |
| `ceilh`, wall, ceiling height 107 in | `10,7201,7201,14401,7201,210,-1,0,0,6420,0` |
| `roof`, gabled, picks 10,10 20,20 15,10 | `400,7201,7201,14401,14341,-5100,-1,316,0,2125,0` and the same with `5100`, ID 1 |
| `toilet` at 15,15 | `18000,10801,10801,10801,10801,0,-1,0,2,12,0` |

- A line (code 1) is two end points, column 6 = 100. The earlier zero-length `line` was a missed second pick.
- Text: column 1 is 10003; the position is in columns 2-5; `.TEXT` is `ID,length,text`, the length one more
  than the number of characters (also so for `SAMPLE`).
- Columns 9-10 are bottom and top in units. Current height 120 in adds 7200 to both. The ceiling requester
  showed 97 by default and the wall top is 5850 (97.5 in); after UP 10 it showed 107 and the top is 6420 (107 in).
- A gabled roof is two rows, one per slope, over the same rectangle; column 6 is -5100 and 5100, column 8
  is 316 in both (see the third round).
- Floor, ceiling, pavement and pad are one row each: corner, opposite corner. Pavement and pad have
  column 6 = 240 (4 in) and columns 9-10 = -240,0; the ceiling 22 and 5850,5872; the floor 600 and -600,0.
- A rectangular pick's Y at 20 ft is 14341, not 14401: a screen-pixel step, not an offset of the format.

### Third round (31 Dec): 78 projects, all opened again

Drawings: `../testdata/fine/README.md`. Reader: `../tools/read_hbc.py --describe`.

**Roof (400).** Column 6 is the horizontal run from the ridge to the eave in units, signed by side
(-5100 and +5100 are the two slopes). Columns 9-10 are 0 and the rise at the ridge:
`col10 = |col6| * pitch / 12`. Pitch 5 (the default) gives 2125 (`roof`), pitch 65 gives 27625
(`pitch`). So the pitch is `12 * (col10 - col9) / |col6|`. Columns 2-5 are the two corner picks,
column 8 the ridge's angle. A half gabled roof (menu part 410) is saved as **one** 400 row with
negative column 6 (`roofhalf`); no 410 row appears.

**Free-form surfaces** are a pair of rows, anchor then child: floor 201/202, ceiling 204/205,
pavement 601/602 (pad 391/392). The anchor's columns 2-5 are all the first vertex and column 8 is 1.
The child's column 7 is the anchor's ID. The outline is in `.CUSTOM`, offsets from the anchor:
for the triangle 10,10 20,10 15,18: `1,0,0,7200,0,...,z0,z1,4` (first edge), then
`1,7200,0,0,0,...,5` and `1,3600,5760,0,0,...,5`, the same as in `../testdata/triangle-pad`.
Columns 9-10 of the custom rows repeat the surface's. The child's columns 2-5 (15,10 to 20,18 here)
are not used by the outline.

**Text.** `.TEXT` is `ID,length,label` + newline, length = characters + 1. On open, 2.0 takes the
newline into the label, so the next save has length + 1 and two newlines (`text` / `text-resaved`);
each open and save adds one more to the length. The box seen after a label on screen is that
character. Read `length - 1` characters rather than lines. The entry field takes 20 characters.
Project > Clear does not empty the label list: a project saved after Clear can carry the earlier
drawing's labels in `.TEXT` with no 10003 row for them (seen in a session, not kept as a file).

**Alterations** change rows in place. Move: columns 2-5. Delete: the row is left out, other IDs stay
(`walldeleted` has only ID 1). Copy: a new row with the next ID. Raise: the same amount is added to
columns 9 and 10. Rotate: column 8 (90 in `toiletrot`).

**Coverings and insulation** are rows of their own with column 7 = the host's ID. The code is the
menu's part number: 176 brick (same columns 2-6 as the wall), 220 carpet (same as the floor),
190 insulation (columns 3 and 5 moved by 105, half the wall's thickness).

**Column 7 on openings is not always the host.** The cut (30000) and symbol rows of `garage` have 1
and `windh` has 1 while their wall is ID 0; the double-hung window in `everything` has 0 while its
wall is ID 2; the insulation and covering rows have 0 for wall 0. Find the wall of an opening by
position, not by column 7. What the 0/1 means is open.

**Garage door.** The first save of `garage` has columns 9-10 = 0,0 on the cut row; after open and
save they are 0,4800 (`garage-resaved`). The door row has 0,4800 both times.

**Lines, survey, lumber, wiring.** Survey (500) is one row per segment between picked points, column
6 = 1, columns 9-10 both the altitude (30 ft = 21600). Lumber (820) is one row per post, column 6 the
thickness (90), X2 = X1 + 210, column 10 the height asked for (600 = 10 in). Wiring (3) is a
two-point row with column 6 = 100.

**Heights and sizes seen** (columns 6; 9-10):

| Code | Col 6 | Cols 9-10 |
| --- | --- | --- |
| 10 / 30 walls | 210 / 315 | 0, 5850 |
| 70 deck | 600 | -600, 0 |
| 80 rail | 210 | 0, 2160 |
| 11000 counter | 1440 | 0, 2160 |
| 310 / 320 | 480 / 720 | 0, 5850 / -360, 0 |
| 330 / 340 | 720 / 960 | 0, 5850 / -360, 0 |
| 40000 plug | 0 | 810, 1080 |
| 40001 switch | 0 | 2610, 2880 |
| 45002 light | 0 | 6618, 6628 |
| point fixtures, trees, stairs, skylight | 0 | 2, 12 |

Point fixtures, trees, bushes, stairs and skylights are one row with the position twice.
Plug and switch must be picked on a wall; column 8 is the side they face (180).

**View.** Scale and pan are not stored; units stay 720 to the foot at the 90 x 60 ft scale
(`scale90`), and panning gives negative coordinates (`panned`). An empty project is three empty
files and `.TYPES` = `0`.

### Still open

The meaning of 0/1 in column 7 of openings, the free-form child's columns 2-5, `.TYPES` other than
`0`, non-ASCII text, Define Foundation's block and brick, the other lumber and covering codes.

## Driving notes (`../tools/fine/`)

Third round: `lib2.py SPEC.py NAME...` (display 403, set in the file) with `b10.py`, `b11.py`, `b13.py`, `b14.py` as specs,
`reopen.py` (opens each project, photographs it, saves it again under another name and compares the
bytes) and `stop2.sh`. Copy them beside the older scripts. About 45 s for a drawing and 55 s for a
reopen. After a click on the View panel, click in the plan before using a menu. Make Four Walls and
the two-point Kitchen items do not all repeat; symbol commands do.

`lib.py DISPLAY SPEC.py ARG...` with `drive.py`, `start.sh`, `stop.sh`, run in the box from the workshop
folder (the folder layout is that of the job's `amiga/`: `sys/` = Workbench plus the disk in
`sys/HBC/`, with `Startup-Sequence` in `sys/S/`). `n.py NAME...` draws and saves the second-round kinds,
`r.py NAME...` opens each in a fresh session and photographs it, `sheet.sh` puts them side by side.

- **Points follow mouse-move messages.** Move in about ten steps of 0.3 s, then wait 1-2 s before the button
  goes down, and hold it 0.5 s. A jump and click records the old position (zero-length walls and lines,
  a floor from the view origin, "walls that don't appear"). This explains the first round's failures.
- Display > Cross Hairs On, after every start and Clear. Point: screen x = 295 + 16*(ft-10),
  y = 286 + 14*(ft-10). STOP at 112,122.
- If Open says FILE NOT FOUND the box stays up and spoils every later step: close it (CANCEL).
  Open each project in a fresh session and check the files exist first.
- Save As sometimes does not come up (seen once); check that the file appeared. The OK click in the
  file box is sometimes missed: check that the box has gone.
